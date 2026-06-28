# frontend

## stack

- react 19 with vite
- tanstack router with file-based routes and code splitting
- tailwind css 4 with shadcn components (radix primitives, lucide icons)
- zustand for client state
- typescript throughout

## layout

- app shell with a left sidebar and a main panel
- sidebar holds the chat list; main panel holds the active chat window or an empty state
- settings reachable per chat and globally

## chat list (sidebar)

- two groups: regular chats and temporary chats, visually distinct
- each row: title, type badge, last-activity hint, unread or active highlight
- temporary rows carry a different accent and a transient look
- new-chat action opening a dialog with title and a regular/temporary toggle
- selecting a row opens that chat in the main panel
- a chat row reveals a delete control on hover

## chat window

- header: editable chat title, ai on/off switch, link to chat settings
- message area: ordered messages oldest to newest, auto-scroll to newest, day separators
- composer at the bottom: text input, send button, optional category picker, enter to send, shift+enter for a newline
- the composer grows with the message and scrolls vertically once it passes a max height
- empty state when the chat has no messages
- loading and error states for fetches and sends

## message bubbles

- user messages align to one side, assistant messages to the other, with distinct colors
- each bubble shows content, the time it was sent, and when changed an edited marker with the edit time if today or its date otherwise
- newlines and whitespace in a message are preserved exactly as typed
- an optional category tag (ideas, game, fantasy)
- the category tag stays visible when a message is edited; the edited marker does not replace it
- edit affordance on user messages, in place, saving updates the bubble and edited marker
- messages in a temporary chat render at reduced opacity, set globally in settings
- a message or a chat can be deleted; deletion asks for confirmation, then soft-marks it deleted with a timestamp and hides it from view while keeping it stored
- a delete control appears on a message on hover

## message types and roles

- types: regular and disappearing
- roles: user and assistant
- the chat type is chosen at creation and sets the type of new messages in the chat
- in a temporary chat new messages default to the disappearing type
- disappearing is a unique, immutable type: it is only ever set on new messages, is never applied to an existing message, and a disappearing message is never converted to another type and always disappears
- all other message types can be converted between each other
- switching a chat to the regular type prompts a choice: convert all previous non-disappearing messages too, or apply only to new messages; switching to temporary only affects new messages

## ai typing animation

- while the assistant composes, a typing indicator shows in the assistant bubble
- the reply then streams in token by token, replacing the indicator
- the switch can turn ai off mid-chat and the indicator stops

## disappearing animation

- a disappearing message dissolves into small particles that drift and fade, then the space collapses
- triggered when the client timer from created_at plus the disappear time elapses
- the message stays stored on the server but is removed from the client entirely, cache included, so nothing client-side can show it again
- already-expired disappearing messages are never shown again in the user view

## settings

- per chat: ai on/off, ai context mode (all messages or only ones created while ai was on)
- disappearing messages that have not yet disappeared are sent to the assistant; only already-disappeared ones are excluded
- the assistant is given the recent conversation history as context, bounded to a configured number of messages, with deleted messages also excluded
- per chat: change chat type; switching to the regular type offers converting all previous messages or only new ones, switching to temporary applies to new messages only
- global: disappear time and a separate opacity for temporary chat messages, manual backup and restore triggers with result feedback, theme
- changes apply live to the active chat
- per-chat settings persist on the chat record; global settings persist server-side; theme is a local client preference

## state

- chats grouped by type, plus the active chat id
- messages keyed by chat id
- per-chat ai_enabled and ai_context_mode
- global settings and backup action status
- transient ui: composer text, pending edits, in-flight requests, per-message timers

## realtime

- disappearing messages run a client-side timer from created_at plus the disappear time
- ai replies stream token by token over server-sent events, with a non-streaming fallback
- the user view never requests already-expired disappearing messages

## api surface

routes the frontend needs; this drives the backend api chunk:

- GET /chats - list chats, grouped client-side by type
- POST /chats - create a chat, body title and temporary flag
- GET /chats/{id} - fetch one chat
- PATCH /chats/{id} - rename, body title
- PATCH /chats/{id}/ai - set ai_enabled, body enabled flag
- PATCH /chats/{id}/context - set ai_context_mode, body mode
- PATCH /chats/{id}/type - change chat type, body temporary and apply_to_existing
- GET /chats/{id}/messages - list visible messages for the user view
- POST /chats/{id}/messages - add a message, body content and optional category
- PATCH /messages/{id} - edit a message, body content
- DELETE /chats/{id} - soft delete a chat
- DELETE /messages/{id} - soft delete a message
- POST /backups/run - run a manual backup (overwrites the single dump file)
- POST /backups/restore - load the dump back into the tables (recovery)
- GET /settings - read global values such as disappear time and opacity
- PATCH /settings - update global values
- POST /chats/{id}/ai/reply - generate and store an assistant reply; only already-disappeared messages are excluded from context (non-streaming for now, streaming is a later enhancement)
