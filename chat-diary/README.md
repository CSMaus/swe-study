# chat-diary

a personal diary presented as a chat interface. entries are written as messages in chat windows, and multiple chats can run side by side. an optional ai companion can be turned on or off per chat. some chats are temporary: their messages fade from view after a set time while every message stays stored.

## what it does

- multiple chats, regular and temporary
- temporary chats whose messages disappear from view with a particle animation while remaining stored
- an optional ai assistant per chat, toggleable at any time, with a per-chat context mode
- editing and soft deletion of chats and messages, with nothing ever erased
- durable storage with frequent backups

## stack

- backend: fastapi, sqlalchemy, alembic, postgres
- frontend: react, vite, tanstack router, tailwind, shadcn, zustand
- ai: openai

## layout

- backend - the api service, data models, services, and the backup routine
- frontend - the web client
- backend/docs - project overview, api reference, and ideas
- frontend/docs - the frontend spec

## configuration and operation

configuration defaults live in the backend config and are overridable through the environment; the template is .env.example. services and their ports are defined in docker-compose.yaml. tests run inside docker; linting runs directly.
