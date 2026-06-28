import { ChatRow } from "@/components/sidebar/chat-row"
import { NewChatDialog } from "@/components/dialogs/new-chat"
import { SettingsDialog } from "@/components/dialogs/settings"
import { useChats } from "@/store/chats"
import type { Chat } from "@/types"

export function ChatList() {
  const chats = useChats((s) => s.chats)
  const regular = chats.filter((c) => c.type === "regular")
  const temporary = chats.filter((c) => c.type === "temporary")

  return (
    <aside className="bg-sidebar text-sidebar-foreground flex h-screen w-80 flex-col border-r">
      <header className="flex items-start justify-between px-5 pt-6 pb-4">
        <div>
          <h1 className="font-display text-2xl leading-none tracking-tight">chat diary</h1>
          <p className="text-muted-foreground mt-1.5 text-xs">a conversation with yourself</p>
        </div>
        <SettingsDialog />
      </header>
      <div className="px-4 pb-2">
        <NewChatDialog />
      </div>
      <nav className="flex-1 overflow-y-auto px-2 py-2">
        <Section label="chats" chats={regular} />
        <Section label="temporary" chats={temporary} />
      </nav>
    </aside>
  )
}

function Section({ label, chats }: { label: string; chats: Chat[] }) {
  if (chats.length === 0) {
    return null
  }

  return (
    <div className="mt-3">
      <p className="text-muted-foreground px-3 pb-1.5 text-[0.7rem] font-medium tracking-widest uppercase">
        {label}
      </p>
      <ul className="space-y-0.5">
        {chats.map((c) => (
          <li key={c.id}>
            <ChatRow chat={c} />
          </li>
        ))}
      </ul>
    </div>
  )
}
