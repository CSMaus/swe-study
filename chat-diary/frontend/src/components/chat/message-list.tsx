import { useEffect, useRef } from "react"

import { MessageBubble } from "@/components/chat/message-bubble"
import { TypingIndicator } from "@/components/chat/typing-indicator"
import { fmtDay } from "@/lib/time"
import type { Message } from "@/types"

export function MessageList({
  messages,
  dim,
  typing,
}: {
  messages: Message[]
  dim?: boolean
  typing?: boolean
}) {
  const endRef = useRef<HTMLDivElement>(null)

  useEffect(() => {
    endRef.current?.scrollIntoView()
  }, [messages.length, typing])

  if (messages.length === 0 && !typing) {
    return (
      <div className="text-muted-foreground grid flex-1 place-items-center text-sm">
        nothing here yet, start writing
      </div>
    )
  }

  return (
    <div className="flex-1 overflow-y-auto px-6 py-6">
      <div className="mx-auto flex max-w-2xl flex-col gap-4">
        {messages.map((m, i) => (
          <div key={m.id} className="flex flex-col gap-4">
            {newDay(messages, i) && (
              <div className="text-muted-foreground my-2 text-center text-[0.7rem] tracking-widest uppercase">
                {fmtDay(m.createdAt)}
              </div>
            )}
            <MessageBubble msg={m} dim={dim} />
          </div>
        ))}
        {typing && <TypingIndicator />}
        <div ref={endRef} />
      </div>
    </div>
  )
}

function newDay(messages: Message[], i: number) {
  if (i === 0) {
    return true
  }
  return fmtDay(messages[i].createdAt) !== fmtDay(messages[i - 1].createdAt)
}
