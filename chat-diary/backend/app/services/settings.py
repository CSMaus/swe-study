from sqlalchemy.orm import Session

from app.core.config import settings as cfg
from app.repositories import settings as repo
from app.repositories.models import UserSettings


def get_settings(s: Session) -> UserSettings:
    row = repo.get(s)
    if row is None:
        row = repo.create(s, cfg.chat.temp_disappear_seconds, cfg.chat.temp_opacity_pct)
    return row


def update_settings(
    s: Session, disappear_seconds: int | None = None, opacity_pct: int | None = None
) -> UserSettings:
    row = get_settings(s)
    if disappear_seconds is not None:
        row.disappear_seconds = disappear_seconds
    if opacity_pct is not None:
        row.opacity_pct = opacity_pct
    s.flush()
    return row
