
import os
from pathlib import Path

# --------------------------------------------------
# Load .env file (fallback only)
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent.parent
ENV_FILE = BASE_DIR / ".env"

if ENV_FILE.exists():
    with open(ENV_FILE, "r", encoding="utf-8") as file:
        for line in file:
            line = line.strip()

            if not line or line.startswith("#") or "=" not in line:
                continue

            key, value = line.split("=", 1)

            key = key.strip()
            value = value.strip().strip('"').strip("'")

            # Do not override variables already provided
            # by Docker Compose or the system environment.
            os.environ.setdefault(key, value)


# --------------------------------------------------
# API Configuration
# --------------------------------------------------

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY", "")


# --------------------------------------------------
# Ollama Configuration
# --------------------------------------------------

OLLAMA_BASE_URL = os.getenv(
    "OLLAMA_BASE_URL",
    "http://localhost:11434"
).rstrip("/")

OLLAMA_MODEL = os.getenv(
    "OLLAMA_MODEL",
    "qwen2.5:7b"
)


# --------------------------------------------------
# Model Configuration
# All three UI selections currently use local Ollama.
# No paid API key is required.
# --------------------------------------------------

DEFAULT_MODELS = {
    "gpt-4": {
        "provider": "ollama",
        "model": OLLAMA_MODEL
    },
    "claude": {
        "provider": "ollama",
        "model": OLLAMA_MODEL
    },
    "llama": {
        "provider": "ollama",
        "model": OLLAMA_MODEL
    }
}


# --------------------------------------------------
# Supported Domains
# --------------------------------------------------

DOMAINS = [
    "healthcare",
    "finance",
    "business",
    "coding"
]
