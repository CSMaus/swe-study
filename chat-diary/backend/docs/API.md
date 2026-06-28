# api

paths are relative to the service root. request and response bodies are json. a missing chat or message returns 404.

## chats

- GET /chats - list chats, excludes deleted
- POST /chats - create a chat; body: title, temporary (bool, default false)
- GET /chats/{id} - fetch one chat
- PATCH /chats/{id} - rename; body: title
- PATCH /chats/{id}/ai - set the ai switch; body: enabled (bool)
- PATCH /chats/{id}/context - set the context mode; body: mode (all or ai_only)
- PATCH /chats/{id}/type - change the chat type; body: temporary (bool), apply_to_existing (bool); when switching to regular, apply_to_existing converts only non-disappearing messages
- DELETE /chats/{id} - soft delete; the row is kept and marked deleted

chat shape: id, title, type, ai_enabled, ai_context_mode, created_at, updated_at

## messages

- GET /chats/{id}/messages - list visible messages for the chat; query: include_expired (bool, default false) also returns disappeared messages
- POST /chats/{id}/messages - add a message; body: content, category (optional); the type follows the chat type
- PATCH /messages/{id} - edit; body: content; sets was_edited
- DELETE /messages/{id} - soft delete

message shape: id, chat_id, role, content, type, category, was_edited, created_at, updated_at

## ai

- POST /chats/{id}/ai/reply - generate and store an assistant reply from the chat history; deleted and already-disappeared messages are excluded from context; returns the stored message

## settings

- GET /settings - read global settings
- PATCH /settings - update; body: disappear_seconds (optional), opacity_pct (optional)

settings shape: disappear_seconds, opacity_pct

## backups

- POST /backups/run - run a manual backup, overwriting the single dump file; returns the dump path
- POST /backups/restore - load the dump back into the tables (recovery; inserts data, does not overwrite existing rows)
