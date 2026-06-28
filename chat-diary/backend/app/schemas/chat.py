from datetime import datetime

from pydantic import BaseModel, ConfigDict

from app.schemas.enums import AIContextMode


class ChatCreate(BaseModel):
    title: str
    temporary: bool = False


class ChatRename(BaseModel):
    title: str


class AiToggle(BaseModel):
    enabled: bool


class ContextUpdate(BaseModel):
    mode: AIContextMode


class TypeChange(BaseModel):
    temporary: bool
    apply_to_existing: bool = False


class ChatOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    type: str
    ai_enabled: bool
    ai_context_mode: str
    created_at: datetime
    updated_at: datetime
