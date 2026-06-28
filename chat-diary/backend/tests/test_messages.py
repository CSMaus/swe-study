from datetime import datetime, timedelta, timezone

from app.schemas.enums import MessageType
from app.services import chats as chat_svc
from app.services import messages as svc


def test_regular_type(session):
    chat = chat_svc.create_chat(session, "d")
    msg = svc.add_message(session, chat.id, "hi")
    assert msg.type == MessageType.regular.value


def test_temporary_type(session):
    chat = chat_svc.create_chat(session, "t", temporary=True)
    msg = svc.add_message(session, chat.id, "hi")
    assert msg.type == MessageType.disappearing.value


def test_delete(session):
    chat = chat_svc.create_chat(session, "d")
    msg = svc.add_message(session, chat.id, "bye")
    svc.delete_message(session, msg.id)
    visible = svc.list_messages(session, chat.id)
    assert msg.id not in [m.id for m in visible]


def test_edit(session):
    chat = chat_svc.create_chat(session, "d")
    msg = svc.add_message(session, chat.id, "old")
    svc.edit_message(session, msg.id, "new")
    assert msg.content == "new"
    assert msg.was_edited is True


def test_convert_keeps_expired(session):
    chat = chat_svc.create_chat(session, "t", temporary=True)
    msg = svc.add_message(session, chat.id, "bye")
    msg.created_at = datetime.now(timezone.utc) - timedelta(days=1)
    session.flush()
    chat_svc.change_type(session, chat.id, temporary=False, apply_to_existing=True)
    assert msg.type == MessageType.disappearing.value
    visible = svc.list_messages(session, chat.id)
    assert msg.id not in [m.id for m in visible]


def test_convert_keeps_alive_disappearing(session):
    chat = chat_svc.create_chat(session, "t", temporary=True)
    msg = svc.add_message(session, chat.id, "hi")
    chat_svc.change_type(session, chat.id, temporary=False, apply_to_existing=True)
    assert msg.type == MessageType.disappearing.value
    visible = svc.list_messages(session, chat.id)
    assert msg.id in [m.id for m in visible]


def test_to_disappearing_new_only(session):
    chat = chat_svc.create_chat(session, "d")
    old = svc.add_message(session, chat.id, "stay")
    chat_svc.change_type(session, chat.id, temporary=True, apply_to_existing=True)
    new = svc.add_message(session, chat.id, "fade")
    assert old.type == MessageType.regular.value
    assert new.type == MessageType.disappearing.value


def test_expired_hidden(session):
    chat = chat_svc.create_chat(session, "t", temporary=True)
    msg = svc.add_message(session, chat.id, "bye")
    msg.created_at = datetime.now(timezone.utc) - timedelta(days=1)
    session.flush()
    visible = svc.list_messages(session, chat.id)
    assert msg.id not in [m.id for m in visible]
    full = svc.list_messages(session, chat.id, include_expired=True)
    assert msg.id in [m.id for m in full]
