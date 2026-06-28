from collections.abc import Iterator

from sqlalchemy.orm import Session

from app.core.db import Session as SessionLocal


def get_db() -> Iterator[Session]:
    db = SessionLocal()
    try:
        yield db
        db.commit()
    except Exception:
        db.rollback()
        raise
    finally:
        db.close()
