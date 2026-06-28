from datetime import datetime

from pydantic import BaseModel, ConfigDict


class MessageCreate(BaseModel):
    content: str
    category: str | None = None


class MessageEdit(BaseModel):
    content: str


class MessageOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    chat_id: int
    role: str
    content: str
    type: str
    category: str | None
    was_edited: bool
    created_at: datetime
    updated_at: datetime
