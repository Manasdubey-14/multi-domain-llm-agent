
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from fastapi.responses import StreamingResponse
from fastapi import Request

from agents import route, DOMAIN_FACTORIES
from models.model_manager import ModelManager

router = APIRouter()

model_manager = ModelManager()


class ChatRequest(BaseModel):
    query: str
    model: str = "gpt-4"
    domain: str | None = None


class ChatResponse(BaseModel):
    domain: str
    answer: str
    citations: list
    model: str


@router.post("/chat", response_model=ChatResponse)
def chat(req: ChatRequest):

    if not req.query.strip():
        raise HTTPException(
            status_code=400,
            detail="Query cannot be empty."
        )

    # Auto-route when domain is None or empty.
    if req.domain:
        domain = req.domain.lower()
    else:
        domain = route(req.query)

    if domain not in DOMAIN_FACTORIES:
        raise HTTPException(
            status_code=400,
            detail=f"Unknown domain: {domain}"
        )

    if req.model not in model_manager.list_models():
        raise HTTPException(
            status_code=400,
            detail=f"Unknown model: {req.model}"
        )

    try:
        model = model_manager.get_model(req.model)

        agent = DOMAIN_FACTORIES[domain](domain, model)

        result = agent.respond(req.query)

        return ChatResponse(
            domain=domain,
            answer=result["answer"],
            citations=result.get("citations", []),
            model=req.model
        )

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Agent processing failed: {str(e)}"
        )


@router.post("/chat/stream")
def chat_stream(req: ChatRequest):

    if not req.query.strip():
        raise HTTPException(
            status_code=400,
            detail="Query cannot be empty."
        )

    domain = req.domain or route(req.query)

    if domain not in DOMAIN_FACTORIES:
        raise HTTPException(
            status_code=400,
            detail="Unknown domain"
        )

    if req.model not in model_manager.list_models():
        raise HTTPException(
            status_code=400,
            detail="Unknown model"
        )

    try:
        model = model_manager.get_model(req.model)

        agent = DOMAIN_FACTORIES[domain](domain, model)

        def generate():
            yield from agent.stream(req.query)

        return StreamingResponse(
            generate(),
            media_type="text/plain",
            headers={
                "X-Agent-Domain": domain,
                "X-Agent-Model": req.model,
                "Cache-Control": "no-cache",
                "X-Accel-Buffering": "no"
            }
        )

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )


@router.get("/models")
def models():
    return {"models": model_manager.list_models()}


@router.get("/domains")
def domains():
    return {"domains": list(DOMAIN_FACTORIES.keys())}
