import type { Chat, ChatType, ContextMode, Message } from "@/types"

const base = (import.meta.env.VITE_API_URL as string) ?? "http://localhost:8000"

async function req(path: string, opts?: RequestInit) {
  const res = await fetch(`${base}${path}`, {
    headers: { "content-type": "application/json" },
    ...opts,
  })
  if (!res.ok) {
    throw new Error(`${res.status} ${path}`)
  }
  if (res.status === 204) {
    return null
  }
  return res.json()
}

interface RawChat {
  id: number
  title: string
  type: ChatType
  ai_enabled: boolean
  ai_context_mode: ContextMode
  created_at: string
  updated_at: string
}

interface RawMessage {
  id: number
  chat_id: number
  role: "user" | "assistant"
  content: string
  type: "regular" | "disappearing"
  category: string | null
  was_edited: boolean
  created_at: string
  updated_at: string
}

function toChat(r: RawChat): Chat {
  return {
    id: r.id,
    title: r.title,
    type: r.type,
    aiEnabled: r.ai_enabled,
    aiContextMode: r.ai_context_mode,
    createdAt: r.created_at,
    updatedAt: r.updated_at,
  }
}

function toMessage(r: RawMessage): Message {
  return {
    id: r.id,
    chatId: r.chat_id,
    role: r.role,
    content: r.content,
    type: r.type,
    category: r.category as Message["category"],
    wasEdited: r.was_edited,
    createdAt: r.created_at,
    updatedAt: r.updated_at,
  }
}

export const api = {
  listChats: async (): Promise<Chat[]> => (await req("/chats")).map(toChat),
  createChat: async (title: string, temporary: boolean): Promise<Chat> =>
    toChat(await req("/chats", { method: "POST", body: JSON.stringify({ title, temporary }) })),
  renameChat: async (id: number, title: string): Promise<Chat> =>
    toChat(await req(`/chats/${id}`, { method: "PATCH", body: JSON.stringify({ title }) })),
  toggleAi: async (id: number, enabled: boolean): Promise<Chat> =>
    toChat(await req(`/chats/${id}/ai`, { method: "PATCH", body: JSON.stringify({ enabled }) })),
  setContext: async (id: number, mode: ContextMode): Promise<Chat> =>
    toChat(await req(`/chats/${id}/context`, { method: "PATCH", body: JSON.stringify({ mode }) })),
  changeType: async (id: number, temporary: boolean, applyToExisting: boolean): Promise<Chat> =>
    toChat(
      await req(`/chats/${id}/type`, {
        method: "PATCH",
        body: JSON.stringify({ temporary, apply_to_existing: applyToExisting }),
      })
    ),
  deleteChat: (id: number) => req(`/chats/${id}`, { method: "DELETE" }),
  listMessages: async (chatId: number): Promise<Message[]> =>
    (await req(`/chats/${chatId}/messages`)).map(toMessage),
  addMessage: async (chatId: number, content: string, category: string | null): Promise<Message> =>
    toMessage(
      await req(`/chats/${chatId}/messages`, {
        method: "POST",
        body: JSON.stringify({ content, category }),
      })
    ),
  editMessage: async (id: number, content: string): Promise<Message> =>
    toMessage(await req(`/messages/${id}`, { method: "PATCH", body: JSON.stringify({ content }) })),
  deleteMessage: (id: number) => req(`/messages/${id}`, { method: "DELETE" }),
  aiReply: async (chatId: number): Promise<Message> =>
    toMessage(await req(`/chats/${chatId}/ai/reply`, { method: "POST" })),
  getSettings: () => req("/settings"),
  updateSettings: (patch: { disappear_seconds?: number; opacity_pct?: number }) =>
    req("/settings", { method: "PATCH", body: JSON.stringify(patch) }),
  runBackup: () => req("/backups/run", { method: "POST" }),
  runRestore: () => req("/backups/restore", { method: "POST" }),
}
