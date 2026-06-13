import json
from pathlib import Path

from app.schemas.open_question import OpenQuestion
from app.schemas.question import Question


def write_mcq(path: Path, items: list[Question]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    lines = [item.model_dump_json() for item in items]
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def write_open(path: Path, items: list[OpenQuestion]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    data = [item.model_dump() for item in items]
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
