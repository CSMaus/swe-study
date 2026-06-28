from app.schemas.enums import AIContextMode, ChatType
from app.services import chats as svc


def test_create_regular(session):
    chat = svc.create_chat(session, "diary")
    assert chat.type == ChatType.regular.value


def test_create_temporary(session):
    chat = svc.create_chat(session, "temp", temporary=True)
    assert chat.type == ChatType.temporary.value


def test_rename(session):
    chat = svc.create_chat(session, "old")
    svc.rename(session, chat.id, "new")
    assert svc.get_chat(session, chat.id).title == "new"


def test_toggle_ai(session):
    chat = svc.create_chat(session, "d")
    svc.toggle_ai(session, chat.id, True)
    assert svc.get_chat(session, chat.id).ai_enabled is True


def test_delete_chat(session):
    chat = svc.create_chat(session, "x")
    svc.delete_chat(session, chat.id)
    assert chat.id not in [c.id for c in svc.list_chats(session)]


def test_set_context(session):
    chat = svc.create_chat(session, "d")
    svc.set_context(session, chat.id, AIContextMode.ai_only.value)
    assert svc.get_chat(session, chat.id).ai_context_mode == AIContextMode.ai_only.value
