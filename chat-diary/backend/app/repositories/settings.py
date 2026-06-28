from sqlalchemy import select
from sqlalchemy.orm import Session

from app.repositories.models import UserSettings


def get(s: Session) -> UserSettings | None:
    return s.scalars(select(UserSettings).order_by(UserSettings.id)).first()


def create(s: Session, disappear_seconds: int, opacity_pct: int) -> UserSettings:
    row = UserSettings(disappear_seconds=disappear_seconds, opacity_pct=opacity_pct)
    s.add(row)
    s.flush()
    return row
