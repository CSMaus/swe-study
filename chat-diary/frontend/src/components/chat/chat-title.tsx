import { useState } from "react"

import { useChats } from "@/store/chats"
import type { Chat } from "@/types"

export function ChatTitle({ chat }: { chat: Chat }) {
  const rename = useChats((s) => s.rename)
  const [editing, setEditing] = useState(false)
  const [value, setValue] = useState(chat.title)

  if (editing) {
    const commit = () => {
      const next = value.trim()
      if (next) {
        rename(chat.id, next)
      } else {
        setValue(chat.title)
      }
      setEditing(false)
    }
    return (
      <input
        autoFocus
        value={value}
        onChange={(e) => setValue(e.target.value)}
        onBlur={commit}
        onKeyDown={(e) => {
          if (e.key === "Enter") {
            commit()
          }
          if (e.key === "Escape") {
            setValue(chat.title)
            setEditing(false)
          }
        }}
        className="font-display border-b bg-transparent text-xl outline-none"
      />
    )
  }

  return (
    <button
      onClick={() => {
        setValue(chat.title)
        setEditing(true)
      }}
      className="font-display text-xl"
    >
      {chat.title}
    </button>
  )
}
