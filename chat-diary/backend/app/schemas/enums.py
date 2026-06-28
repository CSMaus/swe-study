from enum import StrEnum


class ChatType(StrEnum):
    regular = "regular"
    temporary = "temporary"


class MessageType(StrEnum):
    regular = "regular"
    disappearing = "disappearing"


class MessageRole(StrEnum):
    user = "user"
    assistant = "assistant"


class AIContextMode(StrEnum):
    all = "all"
    ai_only = "ai_only"


class Category(StrEnum):
    ideas = "ideas"
    game = "game"
    fantasy = "fantasy"
