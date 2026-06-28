from datetime import datetime, timezone

from sqlalchemy.orm import Session

from app.core.config import settings
from app.repositories import chats as chat_repo
from app.repositories import messages as repo
from app.repositories.models import Message
from app.schemas.enums import ChatType, MessageRole, MessageType


def type_for_chat(chat_type: str) -> str:
    if chat_type == ChatType.temporary.value:
        return MessageType.disappearing.value
    return MessageType.regular.value


def add_message(
    s: Session,
    chat_id: int,
    content: str,
    role: str = MessageRole.user.value,
    category: str | None = None,
) -> Message:
    chat = chat_repo.get(s, chat_id)
    if chat is None:
        raise LookupError("chat not found")
    return repo.add(s, chat_id, content, role, type_for_chat(chat.type), chat.ai_enabled, category)


def edit_message(s: Session, msg_id: int, content: str) -> Message:
    msg = repo.get(s, msg_id)
    if msg is None:
        raise LookupError("message not found")
    msg.content = content
    msg.was_edited = True
    s.flush()
    return msg


def delete_message(s: Session, msg_id: int) -> Message:
    msg = repo.get(s, msg_id)
    if msg is None:
        raise LookupError("message not found")
    msg.deleted = True
    msg.deleted_at = datetime.now(timezone.utc)
    s.flush()
    return msg


def list_messages(s: Session, chat_id: int, include_expired: bool = False) -> list[Message]:
    return repo.list_for_chat(s, chat_id, include_expired, settings.chat.temp_disappear_seconds)
