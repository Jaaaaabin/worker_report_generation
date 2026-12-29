"""Shared client setup for the app's own model calls (chat, relevance judge, embeddings).

LLM_PROVIDER in backend/.env selects which account is billed:
- "openai" (default): api.openai.com with OPENAI_API_KEY.
- "openrouter": openrouter.ai with OPENROUTER_API_KEY. The same OpenAI models are
  used ("openai/" prefix for chat) and chat is pinned to OpenAI's own endpoint so
  results stay comparable with runs made directly against OpenAI.

The offline evaluator (evaluator.py) always uses OpenRouter and is not affected.
"""

import os

from openai import OpenAI

OPENROUTER_BASE_URL = "https://openrouter.ai/api/v1"

# Key parameter: OpenRouter also serves openai/gpt-4o from Azure. Pin to OpenAI
# without fallback so the routed model matches direct OpenAI runs.
OPENROUTER_CHAT_PROVIDER = {"order": ["openai"], "allow_fallbacks": False}


def provider() -> str:
    value = os.environ.get("LLM_PROVIDER", "openai").strip().lower()
    if value not in ("openai", "openrouter"):
        raise ValueError(f"Unknown LLM_PROVIDER: {value!r} (use 'openai' or 'openrouter')")
    return value


def make_client() -> OpenAI:
    """OpenAI-compatible client for the configured provider."""
    if provider() == "openrouter":
        return OpenAI(base_url=OPENROUTER_BASE_URL, api_key=os.environ.get("OPENROUTER_API_KEY"))
    return OpenAI()


def chat_kwargs(model: str) -> dict:
    """Model name plus provider-specific request fields for chat completions."""
    if provider() == "openrouter":
        name = model if "/" in model else f"openai/{model}"
        return {"model": name, "extra_body": {"provider": OPENROUTER_CHAT_PROVIDER}}
    return {"model": model}


def embedding_kwargs(model: str) -> dict:
    """Arguments for llama-index OpenAIEmbedding. OpenRouter accepts the plain model name."""
    if provider() == "openrouter":
        return {"model": model, "api_base": OPENROUTER_BASE_URL, "api_key": os.environ.get("OPENROUTER_API_KEY")}
    return {"model": model}
