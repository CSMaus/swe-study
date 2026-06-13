from pathlib import Path

from app.schemas.open_question import OpenQuestion
from app.schemas.question import Question
from app.services.llm.provider import Complete
from scripts.generation import prompt, writers
from scripts.generation.batch import GenMcq, GenOpen, McqBatch, OpenBatch


def _topic(path: str) -> int:
    return int(path.split(".")[0])


def _mcq(item: GenMcq, n: int) -> Question:
    topic = _topic(item.path)
    return Question(id=f"{topic}-mcq-{n}", topic=topic, **item.model_dump())


def _open(item: GenOpen, n: int) -> OpenQuestion:
    topic = _topic(item.path)
    return OpenQuestion(id=f"{topic}-open-{n}", topic=topic, **item.model_dump())


def build_mcq(doc: str, complete: Complete) -> list[Question]:
    batch = complete(prompt.mcq_prompt(doc), McqBatch)
    return [_mcq(item, i) for i, item in enumerate(batch.items)]


def build_open(doc: str, complete: Complete) -> list[OpenQuestion]:
    batch = complete(prompt.open_prompt(doc), OpenBatch)
    return [_open(item, i) for i, item in enumerate(batch.items)]


def generate_mcq(topic_md: Path, out_dir: Path, complete: Complete) -> Path:
    items = build_mcq(topic_md.read_text(encoding="utf-8"), complete)
    out = out_dir / f"{topic_md.stem}.jsonl"
    writers.write_mcq(out, items)
    return out


def generate_open(topic_md: Path, out_dir: Path, complete: Complete) -> Path:
    items = build_open(topic_md.read_text(encoding="utf-8"), complete)
    out = out_dir / f"{topic_md.stem}.json"
    writers.write_open(out, items)
    return out
