import os

from openai import OpenAI

from app.core.config import settings


def _client() -> OpenAI:
    key = os.getenv("OPENAI_API_KEY")
    if not key:
        raise RuntimeError("OPENAI_API_KEY is not set")
    return OpenAI(api_key=key)


def complete(messages: list[dict[str, str]]) -> str:
    resp = _client().chat.completions.create(
        model=settings.llm.model,
        messages=[{"role": "system", "content": settings.llm.system_prompt}, *messages],
    )
    return resp.choices[0].message.content or ""
