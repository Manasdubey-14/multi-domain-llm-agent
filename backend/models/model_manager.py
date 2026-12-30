
from langchain_ollama import ChatOllama

from config.settings import (
    OLLAMA_BASE_URL,
    DEFAULT_MODELS
)


class ModelManager:

    def __init__(self):
        self.models = {}

    def get_model(self, name: str):

        if name not in DEFAULT_MODELS:
            raise ValueError(f"Model '{name}' is not configured.")

        if name in self.models:
            return self.models[name]

        cfg = DEFAULT_MODELS[name]

        if cfg["provider"] == "ollama":

            model = ChatOllama(
                model=cfg["model"],
                base_url=OLLAMA_BASE_URL,
                temperature=0.2,
                num_ctx=4096,
                num_predict=512,
                keep_alive="30m",
                streaming=True
            )

        else:
            raise ValueError(
                f"Unsupported provider: {cfg['provider']}"
            )

        self.models[name] = model

        return model

    def list_models(self):
        return list(DEFAULT_MODELS.keys())
