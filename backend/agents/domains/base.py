
from rag.vector_store import query as rag_query


class BaseDomainAgent:

    def __init__(self, domain: str, model, system_prompt: str):
        self.domain = domain
        self.model = model
        self.system_prompt = system_prompt

    def _build_prompt(self, query: str):
        """Build prompt with relevant RAG context."""

        context = rag_query(self.domain, query)

        ctx_text = (
            "\n".join(context)
            if context
            else "No additional context."
        )

        prompt = (
            f"{self.system_prompt}\n\n"
            f"Context:\n{ctx_text}\n\n"
            f"User: {query}"
        )

        citations = (
            [f"KB:{self.domain}"]
            if context else []
        )

        return prompt, citations

    def respond(self, query: str) -> dict:
        """Generate a complete response."""

        prompt, citations = self._build_prompt(query)

        answer = self.model.invoke(prompt).content

        return {
            "domain": self.domain,
            "answer": answer,
            "citations": citations
        }

    def stream(self, query: str):
        """Generate response progressively."""

        prompt, citations = self._build_prompt(query)

        for chunk in self.model.stream(prompt):

            content = chunk.content

            if isinstance(content, str) and content:
                yield content

            elif isinstance(content, list):
                for item in content:
                    if isinstance(item, dict):
                        text = item.get("text", "")
                        if text:
                            yield text
