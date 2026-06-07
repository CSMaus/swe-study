from scripts.generation.batch import GenMcq, GenOpen, McqBatch, OpenBatch
from scripts.generation.generate import build_mcq, build_open


def _complete(_prompt: str, schema: type):
    if schema is McqBatch:
        return McqBatch(
            items=[
                GenMcq(
                    path="24.1.1.1",
                    stem="s",
                    options=["a", "b", "c"],
                    correct=1,
                    explanation="e",
                    theme="t",
                )
            ]
        )
    return OpenBatch(
        items=[GenOpen(path="24.1.1.1", stem="q", reference="r", rubric=["p1", "p2"], theme="t")]
    )


def test_build_mcq():
    items = build_mcq("doc", _complete)
    assert len(items) == 1
    assert items[0].id == "24-mcq-0"
    assert items[0].topic == 24
    assert items[0].correct == 1


def test_build_open():
    items = build_open("doc", _complete)
    assert len(items) == 1
    assert items[0].id == "24-open-0"
    assert items[0].reference == "r"
