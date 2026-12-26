"""Provider selection: OpenAI (paid) or Ollama (free, local)."""
from __future__ import annotations
import os

def provider(env=None) -> str:
    env = os.environ if env is None else env
    value = env.get("LLM_PROVIDER", "ollama").strip().lower()
    if value not in {"openai", "ollama"}:
        raise ValueError("LLM_PROVIDER must be 'openai' or 'ollama'")
    return value

def model_names(env=None) -> dict:
    env = os.environ if env is None else env
    if provider(env) == "ollama":
        return {"chat": env.get("OLLAMA_MODEL", "llama3.2"),
                "embedding": env.get("OLLAMA_EMBEDDING_MODEL", "nomic-embed-text")}
    return {"chat": env.get("OPENAI_MODEL", "gpt-4o-mini"),
            "embedding": env.get("EMBEDDING_MODEL", "text-embedding-3-small")}
