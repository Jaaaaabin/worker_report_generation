"""Tiny standalone test: get one embedding through the configured provider.

Uses LLM_PROVIDER from backend/.env (see llm_client.py): OpenAI by default,
or OpenRouter. Run with:
    python openai_embedding.py
"""
from dotenv import load_dotenv

import llm_client


def get_embedding(text: str, model: str = "text-embedding-3-large") -> list[float]:
    client = llm_client.make_client()
    resp = client.embeddings.create(input=text, model=model)
    return resp.data[0].embedding


if __name__ == "__main__":
    import time

    load_dotenv()
    start = time.time()
    vec = get_embedding("which model are you?")
    print(f"provider={llm_client.provider()}  dim={len(vec)}  time={time.time() - start:.2f}s")
    print(vec[:8], "...")
