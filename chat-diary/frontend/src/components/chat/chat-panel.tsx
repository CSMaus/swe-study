import { useEffect, useState } from "react"

import { ChatTitle } from "@/components/chat/chat-title"
import { Composer } from "@/components/chat/composer"
import { MessageList } from "@/components/chat/message-list"
import { ChatSettings } from "@/components/dialogs/chat-settings"
import { cn } from "@/lib/utils"
import { useChats } from "@/store/chats"
import { useMessages } from "@/store/messages"

export function ChatPanel() {
  const activeId = useChats((s) => s.activeId)
  const chat = useChats((s) => s.chats.find((c) => c.id === s.activeId) ?? null)
  const messages = useMessages((s) => s.messages)
  const add = useMessages((s) => s.add)
  const aiReply = useMessages((s) => s.aiReply)
  const loadMessages = useMessages((s) => s.load)
  const [typing, setTyping] = useState(false)

  useEffect(() => {
    if (activeId != null) {
      loadMessages(activeId)
    }
  }, [activeId, loadMessages])

  if (!chat) {
    return (
      <main className="flex flex-1 items-center justify-center">
        <p className="text-muted-foreground font-display text-xl">select or start a chat</p>
      </main>
    )
  }

  const temp = chat.type === "temporary"

  const send = async (text: string) => {
    await add(chat.id, text)
    if (chat.aiEnabled) {
      setTyping(true)
      try {
        await aiReply(chat.id)
      } finally {
        setTyping(false)
      }
    }
  }

  return (
    <main className="relative flex flex-1 flex-col overflow-hidden">
      <div
        className="pointer-events-none absolute inset-0 opacity-70"
        style={{
          background:
            "radial-gradient(75% 55% at 70% 0%, color-mix(in oklch, var(--accent-warm) 13%, transparent), transparent 70%)",
        }}
      />
      <header className="relative flex items-center gap-3 border-b px-6 py-4">
        <ChatTitle chat={chat} />
        <span
          className={cn(
            "rounded-full px-2 py-0.5 text-[0.7rem] font-medium",
            temp ? "bg-accent-warm/15 text-accent-warm" : "bg-muted text-muted-foreground"
          )}
        >
          {temp ? "temporary" : "chat"}
        </span>
        <div className="ml-auto">
          <ChatSettings chat={chat} />
        </div>
      </header>
      <div className="relative flex flex-1 flex-col overflow-hidden">
        <MessageList messages={messages} dim={temp} typing={typing} />
        <Composer onSend={send} />
      </div>
    </main>
  )
}
