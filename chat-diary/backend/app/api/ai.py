from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.api.deps import get_db
from app.schemas.message import MessageOut
from app.services import ai as svc

router = APIRouter(tags=["ai"])


@router.post("/chats/{chat_id}/ai/reply", response_model=MessageOut)
def reply(chat_id: int, db: Session = Depends(get_db)):
    return svc.reply(db, chat_id)
