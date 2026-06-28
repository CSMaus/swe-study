from datetime import datetime, timezone

from sqlalchemy.orm import Session

from app.repositories import chats as repo
from app.repositories import messages as msg_repo
from app.repositories.models import Chat
from app.schemas.enums import ChatType


def create_chat(s: Session, title: str, temporary: bool = False) -> Chat:
    chat_type = ChatType.temporary.value if temporary else ChatType.regular.value
    return repo.create(s, title, chat_type)


def get_chat(s: Session, chat_id: int) -> Chat:
    chat = repo.get(s, chat_id)
    if chat is None:
        raise LookupError("chat not found")
    return chat


def list_chats(s: Session) -> list[Chat]:
    return repo.list_all(s)


def rename(s: Session, chat_id: int, title: str) -> Chat:
    chat = get_chat(s, chat_id)
    chat.title = title
    s.flush()
    return chat


def toggle_ai(s: Session, chat_id: int, enabled: bool) -> Chat:
    chat = get_chat(s, chat_id)
    chat.ai_enabled = enabled
    s.flush()
    return chat


def set_context(s: Session, chat_id: int, mode: str) -> Chat:
    chat = get_chat(s, chat_id)
    chat.ai_context_mode = mode
    s.flush()
    return chat


def change_type(s: Session, chat_id: int, temporary: bool, apply_to_existing: bool = False) -> Chat:
    chat = get_chat(s, chat_id)
    chat.type = ChatType.temporary.value if temporary else ChatType.regular.value
    if not temporary and apply_to_existing:
        msg_repo.convert_to_regular(s, chat_id)
    s.flush()
    return chat


def delete_chat(s: Session, chat_id: int) -> Chat:
    chat = get_chat(s, chat_id)
    chat.deleted = True
    chat.deleted_at = datetime.now(timezone.utc)
    s.flush()
    return chat
