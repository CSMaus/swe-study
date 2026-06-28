from datetime import datetime, timedelta, timezone

from sqlalchemy import or_, select, update
from sqlalchemy.orm import Session

from app.repositories.models import Message
from app.schemas.enums import AIContextMode, MessageType


def add(
    s: Session,
    chat_id: int,
    content: str,
    role: str,
    msg_type: str,
    ai_active: bool,
    category: str | None = None,
) -> Message:
    msg = Message(
        chat_id=chat_id,
        content=content,
        role=role,
        type=msg_type,
        ai_active=ai_active,
        category=category,
    )
    s.add(msg)
    s.flush()
    return msg


def get(s: Session, msg_id: int) -> Message | None:
    return s.get(Message, msg_id)


def list_for_context(
    s: Session, chat_id: int, mode: str, limit: int, cutoff: datetime
) -> list[Message]:
    q = select(Message).where(
        Message.chat_id == chat_id,
        Message.deleted.is_(False),
        or_(Message.type != MessageType.disappearing.value, Message.created_at >= cutoff),
    )
    if mode == AIContextMode.ai_only.value:
        q = q.where(Message.ai_active.is_(True))
    rows = list(s.scalars(q.order_by(Message.created_at.desc(), Message.id.desc()).limit(limit)))
    rows.reverse()
    return rows


def convert_to_regular(s: Session, chat_id: int) -> None:
    s.execute(
        update(Message)
        .where(Message.chat_id == chat_id, Message.type != MessageType.disappearing.value)
        .values(type=MessageType.regular.value)
    )


def list_for_chat(
    s: Session, chat_id: int, include_expired: bool, disappear_seconds: int
) -> list[Message]:
    q = (
        select(Message)
        .where(Message.chat_id == chat_id, Message.deleted.is_(False))
        .order_by(Message.created_at, Message.id)
    )
    if not include_expired:
        cutoff = datetime.now(timezone.utc) - timedelta(seconds=disappear_seconds)
        q = q.where(
            or_(Message.type != MessageType.disappearing.value, Message.created_at >= cutoff)
        )
    return list(s.scalars(q))
