import { create } from "zustand"
import { createJSONStorage, persist } from "zustand/middleware"

import { api } from "@/lib/api"
import type { Chat, ChatType, ContextMode } from "@/types"

interface ChatsState {
  chats: Chat[]
  activeId: number | null
  load: () => Promise<void>
  select: (id: number) => void
  add: (title: string, type: ChatType) => Promise<void>
  rename: (id: number, title: string) => Promise<void>
  toggleAi: (id: number, enabled: boolean) => Promise<void>
  setContext: (id: number, mode: ContextMode) => Promise<void>
  changeType: (id: number, temporary: boolean, applyToExisting: boolean) => Promise<void>
  remove: (id: number) => Promise<void>
}

function replace(chats: Chat[], chat: Chat): Chat[] {
  return chats.map((c) => (c.id === chat.id ? chat : c))
}

export const useChats = create<ChatsState>()(
  persist(
    (set, get) => ({
      chats: [],
      activeId: null,
      load: async () => {
        const chats = await api.listChats()
        const current = get().activeId
        const activeId =
          current && chats.some((c) => c.id === current) ? current : (chats[0]?.id ?? null)
        set({ chats, activeId })
      },
      select: (id) => set({ activeId: id }),
      add: async (title, type) => {
        const chat = await api.createChat(title, type === "temporary")
        set((s) => ({ chats: [...s.chats, chat], activeId: chat.id }))
      },
      rename: async (id, title) => {
        const chat = await api.renameChat(id, title)
        set((s) => ({ chats: replace(s.chats, chat) }))
      },
      toggleAi: async (id, enabled) => {
        const chat = await api.toggleAi(id, enabled)
        set((s) => ({ chats: replace(s.chats, chat) }))
      },
      setContext: async (id, mode) => {
        const chat = await api.setContext(id, mode)
        set((s) => ({ chats: replace(s.chats, chat) }))
      },
      changeType: async (id, temporary, applyToExisting) => {
        const chat = await api.changeType(id, temporary, applyToExisting)
        set((s) => ({ chats: replace(s.chats, chat) }))
      },
      remove: async (id) => {
        await api.deleteChat(id)
        set((s) => {
          const chats = s.chats.filter((c) => c.id !== id)
          const activeId = s.activeId === id ? (chats[0]?.id ?? null) : s.activeId
          return { chats, activeId }
        })
      },
    }),
    {
      name: "chat-diary-ui",
      storage: createJSONStorage(() => localStorage),
      partialize: (s) => ({ activeId: s.activeId }),
    }
  )
)
