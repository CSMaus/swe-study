from datetime import datetime, timedelta, timezone

from app.services import ai as svc
from app.services import chats as chat_svc
from app.services import messages as msg_svc
from app.services.llm import provider


def test_context_excludes_expired(session):
    chat = chat_svc.create_chat(session, "t", temporary=True)
    msg = msg_svc.add_message(session, chat.id, "old")
    msg.created_at = datetime.now(timezone.utc) - timedelta(days=1)
    session.flush()
    assert svc.build_context(session, chat) == []


def test_context_includes_fresh(session):
    chat = chat_svc.create_chat(session, "t", temporary=True)
    msg_svc.add_message(session, chat.id, "fresh")
    ctx = svc.build_context(session, chat)
    assert [c["content"] for c in ctx] == ["fresh"]


def test_context_all_mode(session):
    chat = chat_svc.create_chat(session, "d")
    msg_svc.add_message(session, chat.id, "one")
    msg_svc.add_message(session, chat.id, "two")
    ctx = svc.build_context(session, chat)
    assert [c["content"] for c in ctx] == ["one", "two"]


def test_context_ai_only(session):
    chat = chat_svc.create_chat(session, "d")
    msg_svc.add_message(session, chat.id, "off")
    chat_svc.toggle_ai(session, chat.id, True)
    chat_svc.set_context(session, chat.id, "ai_only")
    msg_svc.add_message(session, chat.id, "on")
    ctx = svc.build_context(session, chat)
    assert [c["content"] for c in ctx] == ["on"]


def test_reply_persists(session, monkeypatch):
    monkeypatch.setattr(provider, "complete", lambda messages: "hello back")
    chat = chat_svc.create_chat(session, "d")
    msg_svc.add_message(session, chat.id, "hi")
    reply = svc.reply(session, chat.id)
    assert reply.role == "assistant"
    assert reply.content == "hello back"
