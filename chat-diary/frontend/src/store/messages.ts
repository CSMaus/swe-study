import { create } from "zustand"

import { api } from "@/lib/api"
import type { Message } from "@/types"

interface MessagesState {
  messages: Message[]
  load: (chatId: number) => Promise<void>
  add: (chatId: number, content: string) => Promise<void>
  edit: (id: number, content: string) => Promise<void>
  remove: (id: number) => Promise<void>
  purge: (id: number) => void
  aiReply: (chatId: number) => Promise<void>
}

export const useMessages = create<MessagesState>((set) => ({
  messages: [],
  load: async (chatId) => {
    const messages = await api.listMessages(chatId)
    set({ messages })
  },
  add: async (chatId, content) => {
    const msg = await api.addMessage(chatId, content, null)
    set((s) => ({ messages: [...s.messages, msg] }))
  },
  edit: async (id, content) => {
    const msg = await api.editMessage(id, content)
    set((s) => ({ messages: s.messages.map((m) => (m.id === id ? msg : m)) }))
  },
  remove: async (id) => {
    await api.deleteMessage(id)
    set((s) => ({ messages: s.messages.filter((m) => m.id !== id) }))
  },
  purge: (id) => set((s) => ({ messages: s.messages.filter((m) => m.id !== id) })),
  aiReply: async (chatId) => {
    const msg = await api.aiReply(chatId)
    set((s) => ({ messages: [...s.messages, msg] }))
  },
}))
