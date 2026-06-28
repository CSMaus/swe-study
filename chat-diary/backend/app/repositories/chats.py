from sqlalchemy import select
from sqlalchemy.orm import Session

from app.repositories.models import Chat


def create(s: Session, title: str, chat_type: str) -> Chat:
    chat = Chat(title=title, type=chat_type)
    s.add(chat)
    s.flush()
    return chat


def get(s: Session, chat_id: int) -> Chat | None:
    return s.get(Chat, chat_id)


def list_all(s: Session) -> list[Chat]:
    return list(s.scalars(select(Chat).where(Chat.deleted.is_(False)).order_by(Chat.created_at)))
