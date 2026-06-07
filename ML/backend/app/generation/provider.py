import os
from typing import Protocol

from openai import OpenAI
from pydantic import BaseModel

from app.core.config import settings


class Complete(Protocol):
    def __call__[T: BaseModel](self, prompt: str, schema: type[T]) -> T: ...


def _client() -> OpenAI:
    key = os.getenv("OPENAI_API_KEY")
    if not key:
        raise RuntimeError("OPENAI_API_KEY is not set")
    return OpenAI(api_key=key)


def complete[T: BaseModel](prompt: str, schema: type[T]) -> T:
    completion = _client().chat.completions.parse(
        model=settings.gen_model,
        messages=[{"role": "user", "content": prompt}],
        response_format=schema,
    )
    parsed = completion.choices[0].message.parsed
    if parsed is None:
        raise RuntimeError("model returned no structured output")
    return parsed
