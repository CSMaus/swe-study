from pydantic import BaseModel, ValidationInfo, field_validator

from app.core.config import settings


class Question(BaseModel):
    id: str
    topic: int
    path: str
    stem: str
    options: list[str]
    correct: int
    explanation: str
    theme: str

    @field_validator("options")
    @classmethod
    def valid_options(cls, v: list[str]) -> list[str]:
        if not settings.generation.options_min <= len(v) <= settings.generation.options_max:
            raise ValueError("unexpected option count")
        return v

    @field_validator("correct")
    @classmethod
    def valid_correct(cls, v: int, info: ValidationInfo) -> int:
        opts = info.data.get("options")
        if opts is not None and not 0 <= v < len(opts):
            raise ValueError("correct index out of range")
        return v
