import { useState } from "react"
import { Clock, Trash2 } from "lucide-react"

import { ConfirmDialog } from "@/components/dialogs/confirm"
import { cn } from "@/lib/utils"
import { useChats } from "@/store/chats"
import type { Chat } from "@/types"

export function ChatRow({ chat }: { chat: Chat }) {
  const activeId = useChats((s) => s.activeId)
  const select = useChats((s) => s.select)
  const remove = useChats((s) => s.remove)
  const active = activeId === chat.id
  const temp = chat.type === "temporary"
  const [confirm, setConfirm] = useState(false)

  return (
    <div
      className={cn(
        "group flex items-center rounded-lg pr-1 transition-colors",
        active ? "bg-sidebar-accent" : "hover:bg-sidebar-accent/60",
        temp && "border-accent-warm/40 border-l-2 border-dashed"
      )}
    >
      <button
        onClick={() => select(chat.id)}
        className="flex flex-1 items-center gap-3 px-3 py-2 text-left"
      >
        <span
          className={cn(
            "size-1.5 shrink-0 rounded-full",
            temp ? "bg-accent-warm" : "bg-foreground/40"
          )}
        />
        <span className="font-display flex-1 truncate text-sm">{chat.title}</span>
        {temp && <Clock className="text-muted-foreground size-3.5 shrink-0" />}
      </button>
      <button
        onClick={() => setConfirm(true)}
        aria-label="delete chat"
        className="text-muted-foreground hover:text-destructive shrink-0 rounded p-1 opacity-0 transition group-hover:opacity-100"
      >
        <Trash2 className="size-3.5" />
      </button>
      <ConfirmDialog
        open={confirm}
        onOpenChange={setConfirm}
        title="delete chat?"
        message={`"${chat.title}" will be removed from view. it stays stored.`}
        onConfirm={() => remove(chat.id)}
      />
    </div>
  )
}
