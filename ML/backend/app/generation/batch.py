from pydantic import BaseModel


class GenMcq(BaseModel):
    path: str
    stem: str
    options: list[str]
    correct: int
    explanation: str
    theme: str


class GenOpen(BaseModel):
    path: str
    stem: str
    reference: str
    rubric: list[str]
    theme: str


class McqBatch(BaseModel):
    items: list[GenMcq]


class OpenBatch(BaseModel):
    items: list[GenOpen]
