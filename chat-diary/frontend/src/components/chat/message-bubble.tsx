import type { CSSProperties } from "react"
import { useEffect, useState } from "react"
import { Trash2 } from "lucide-react"

import { ConfirmDialog } from "@/components/dialogs/confirm"
import { cn } from "@/lib/utils"
import { fmtEdited, fmtTime } from "@/lib/time"
import { useMessages } from "@/store/messages"
import { useSettings } from "@/store/settings"
import type { Message } from "@/types"

export function MessageBubble({ msg, dim }: { msg: Message; dim?: boolean }) {
  const opacity = useSettings((s) => s.disappearOpacity)
  const seconds = useSettings((s) => s.disappearSeconds)
  const remove = useMessages((s) => s.remove)
  const purge = useMessages((s) => s.purge)
  const mine = msg.role === "user"
  const disappearing = msg.type === "disappearing"
  const [dust, setDust] = useState(false)
  const [confirm, setConfirm] = useState(false)

  useEffect(() => {
    if (!disappearing) {
      return
    }
    const age = (Date.now() - new Date(msg.createdAt).getTime()) / 1000
    const remaining = seconds - age
    if (remaining <= 0) {
      purge(msg.id)
      return
    }
    const timer = setTimeout(() => setDust(true), remaining * 1000)
    return () => clearTimeout(timer)
  }, [disappearing, msg.id, msg.createdAt, seconds, purge])

  return (
    <div
      className={cn("group flex flex-col gap-1", mine ? "items-end" : "items-start")}
      style={dim ? { opacity: opacity / 100 } : undefined}
    >
      <div className="relative max-w-[75%]">
        <div
          className={cn(
            "rounded-2xl px-4 py-2.5 text-sm leading-relaxed break-words whitespace-pre-wrap transition-all duration-500",
            mine
              ? "bg-primary text-primary-foreground rounded-br-md"
              : "bg-card rounded-bl-md border",
            dust && "scale-95 opacity-0 blur-sm"
          )}
        >
          {msg.content}
        </div>
        {dust && <Dust onDone={() => purge(msg.id)} />}
      </div>
      <div className="text-muted-foreground flex items-center gap-2 px-1 text-[0.7rem]">
        {msg.category && (
          <span className="bg-accent-warm/15 text-accent-warm rounded-full px-1.5 py-px">
            {msg.category}
          </span>
        )}
        <span>{fmtTime(msg.createdAt)}</span>
        {msg.wasEdited && <span>edited {fmtEdited(msg.updatedAt)}</span>}
        <button
          onClick={() => setConfirm(true)}
          aria-label="delete message"
          className="hover:text-destructive opacity-0 transition group-hover:opacity-100"
        >
          <Trash2 className="size-3" />
        </button>
      </div>
      <ConfirmDialog
        open={confirm}
        onOpenChange={setConfirm}
        title="delete message?"
        message="it will be removed from view. it stays stored."
        onConfirm={() => remove(msg.id)}
      />
    </div>
  )
}

function rand(seed: number) {
  const x = Math.sin(seed * 12.9898) * 43758.5453
  return x - Math.floor(x)
}

function Dust({ onDone }: { onDone: () => void }) {
  useEffect(() => {
    const timer = setTimeout(onDone, 900)
    return () => clearTimeout(timer)
  }, [onDone])

  const bits = Array.from({ length: 48 }, (_, i) => ({
    left: rand(i + 1) * 100,
    top: rand(i + 2) * 100,
    dx: (rand(i + 3) * 2 - 1) * 40,
    dy: -(rand(i + 4) * 40 + 20),
    delay: rand(i + 5) * 150,
  }))

  return (
    <span className="pointer-events-none absolute inset-0">
      {bits.map((b, i) => (
        <span
          key={i}
          className="bg-foreground absolute size-[3px] rounded-full"
          style={
            {
              left: `${b.left}%`,
              top: `${b.top}%`,
              animation: `diary-dust 700ms ease-out ${b.delay}ms forwards`,
              "--dx": `${b.dx}px`,
              "--dy": `${b.dy}px`,
            } as CSSProperties
          }
        />
      ))}
    </span>
  )
}
