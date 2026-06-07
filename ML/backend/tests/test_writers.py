from pathlib import Path

from scripts.generation.writers import write_mcq
from app.schemas.question import Question


def test_write_mcq(tmp_path: Path):
    q = Question(
        id="24-mcq-0",
        topic=24,
        path="24.1.1.1",
        stem="s",
        options=["a", "b", "c"],
        correct=0,
        explanation="e",
        theme="t",
    )
    out = tmp_path / "24.jsonl"
    write_mcq(out, [q])
    lines = out.read_text().strip().splitlines()
    assert len(lines) == 1
    assert Question.model_validate_json(lines[0]) == q
