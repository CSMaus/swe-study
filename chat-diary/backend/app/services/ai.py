from datetime import datetime, timedelta, timezone

from sqlalchemy.orm import Session

from app.core.config import settings
from app.repositories import chats as chat_repo
from app.repositories import messages as msg_repo
from app.repositories.models import Chat, Message
from app.schemas.enums import MessageRole
from app.services import settings as settings_svc
from app.services.llm import provider
from app.services.messages import type_for_chat


def build_context(s: Session, chat: Chat) -> list[dict[str, str]]:
    cutoff = datetime.now(timezone.utc) - timedelta(
        seconds=settings_svc.get_settings(s).disappear_seconds
    )
    msgs = msg_repo.list_for_context(
        s, chat.id, chat.ai_context_mode, settings.llm.context_limit, cutoff
    )
    return [{"role": m.role, "content": m.content} for m in msgs]


def reply(s: Session, chat_id: int) -> Message:
    chat = chat_repo.get(s, chat_id)
    if chat is None:
        raise LookupError("chat not found")
    text = provider.complete(build_context(s, chat))
    return msg_repo.add(
        s, chat_id, text, MessageRole.assistant.value, type_for_chat(chat.type), ai_active=True
    )
