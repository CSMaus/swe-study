from pydantic import BaseModel, Field


class OpenQuestion(BaseModel):
    id: str
    topic: int
    path: str
    stem: str
    reference: str
    rubric: list[str] = Field(default_factory=list)
    theme: str
