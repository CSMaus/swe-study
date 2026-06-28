from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.api.deps import get_db
from app.schemas.chat import (
    AiToggle,
    ChatCreate,
    ChatOut,
    ChatRename,
    ContextUpdate,
    TypeChange,
)
from app.services import chats as svc

router = APIRouter(prefix="/chats", tags=["chats"])


@router.get("", response_model=list[ChatOut])
def list_chats(db: Session = Depends(get_db)):
    return svc.list_chats(db)


@router.post("", response_model=ChatOut, status_code=status.HTTP_201_CREATED)
def create_chat(body: ChatCreate, db: Session = Depends(get_db)):
    return svc.create_chat(db, body.title, body.temporary)


@router.get("/{chat_id}", response_model=ChatOut)
def get_chat(chat_id: int, db: Session = Depends(get_db)):
    return svc.get_chat(db, chat_id)


@router.patch("/{chat_id}", response_model=ChatOut)
def rename_chat(chat_id: int, body: ChatRename, db: Session = Depends(get_db)):
    return svc.rename(db, chat_id, body.title)


@router.patch("/{chat_id}/ai", response_model=ChatOut)
def toggle_ai(chat_id: int, body: AiToggle, db: Session = Depends(get_db)):
    return svc.toggle_ai(db, chat_id, body.enabled)


@router.patch("/{chat_id}/context", response_model=ChatOut)
def set_context(chat_id: int, body: ContextUpdate, db: Session = Depends(get_db)):
    return svc.set_context(db, chat_id, body.mode.value)


@router.patch("/{chat_id}/type", response_model=ChatOut)
def change_type(chat_id: int, body: TypeChange, db: Session = Depends(get_db)):
    return svc.change_type(db, chat_id, body.temporary, body.apply_to_existing)


@router.delete("/{chat_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_chat(chat_id: int, db: Session = Depends(get_db)):
    svc.delete_chat(db, chat_id)
