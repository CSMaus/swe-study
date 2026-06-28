from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.api.deps import get_db
from app.schemas.message import MessageCreate, MessageEdit, MessageOut
from app.services import messages as svc

router = APIRouter(tags=["messages"])


@router.get("/chats/{chat_id}/messages", response_model=list[MessageOut])
def list_messages(chat_id: int, include_expired: bool = False, db: Session = Depends(get_db)):
    return svc.list_messages(db, chat_id, include_expired)


@router.post(
    "/chats/{chat_id}/messages",
    response_model=MessageOut,
    status_code=status.HTTP_201_CREATED,
)
def add_message(chat_id: int, body: MessageCreate, db: Session = Depends(get_db)):
    return svc.add_message(db, chat_id, body.content, category=body.category)


@router.patch("/messages/{msg_id}", response_model=MessageOut)
def edit_message(msg_id: int, body: MessageEdit, db: Session = Depends(get_db)):
    return svc.edit_message(db, msg_id, body.content)


@router.delete("/messages/{msg_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_message(msg_id: int, db: Session = Depends(get_db)):
    svc.delete_message(db, msg_id)
