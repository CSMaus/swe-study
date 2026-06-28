from pathlib import Path

from app.services.backup import dump


def test_dump_writes_file():
    path = dump()
    assert Path(path).exists()
    assert Path(path).stat().st_size > 0
