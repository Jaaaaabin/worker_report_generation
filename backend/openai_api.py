"""Tiny standalone test: send one chat completion through the configured provider.

Uses LLM_PROVIDER from backend/.env (see llm_client.py): OpenAI by default,
or OpenRouter. Run with:
    python openai_api.py
"""
from dotenv import load_dotenv

import llm_client


def get_response(question: str, model: str = "gpt-4o", temperature: float = 0) -> str:
    client = llm_client.make_client()
    resp = client.chat.completions.create(
        messages=[{"role": "user", "content": question}],
        temperature=temperature,
        **llm_client.chat_kwargs(model),
    )
    return resp.choices[0].message.content


if __name__ == "__main__":
    load_dotenv()
    print(f"provider={llm_client.provider()}")
    print(get_response("Hello"))
