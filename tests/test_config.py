import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from src.config import model_names, provider

def test_ollama_models():
    env = {"LLM_PROVIDER": "ollama"}
    assert provider(env) == "ollama"
    assert model_names(env) == {"chat": "llama3.2", "embedding": "nomic-embed-text"}

def test_bad_provider_raises():
    try:
        provider({"LLM_PROVIDER": "nope"})
    except ValueError:
        return
    raise AssertionError("expected ValueError")
