# chat-diary

## idea

a personal diary presented as a chat interface. entries are written as messages in
chat windows. multiple chats can exist side by side. an optional ai assistant can be
turned on or off per chat at any moment. some chats are temporary: their messages fade
out of view after a configurable time, while every message is still stored permanently
in the database.

## chat types

- regular - standard chat, messages stay visible
- temporary - listed separately with a distinct design; messages default to the disappearing type and fade from view after a configurable time (default 60 seconds)

new types may be added later

## message types

- regular - stays visible
- disappearing - fades from view after the configured time, then is hidden from the chat while remaining stored in the database

the fade is a particle-disintegration animation. disappearance is a view-only effect:
no message is ever deleted from storage

new types may be added later

## message roles

- user - written by the diary owner
- assistant - written by the ai when enabled

## categories

manual class assigned to a message. starting set: ideas, game, fantasy. the set is
extensible. automatic classification and clustering are planned and backed by spare
columns (cluster_id, auto_label).

## ai context modes

per chat, controls which messages the model sees as context:

- all - every message in the chat.
- ai_only - only messages created while the ai was active.

## features

- multiple chats with a chat list.
- temporary chats with disappearing messages and a particle-disintegration fade.
- permanent storage of all messages regardless of disappearance.
- ai on/off switch per chat, toggleable at any moment.
- per-chat ai context mode.
- message editing, tracked by was_edited and updated_at.
- durable storage: postgres on a persistent volume plus frequent pg_dump backups.

## planned

- automatic classification and clustering of messages.
- authentication (see todo_ideas.md).
