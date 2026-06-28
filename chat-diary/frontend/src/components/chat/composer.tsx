import { useRef, useState } from "react"
import { SendHorizontal } from "lucide-react"

import { Button } from "@/components/ui/button"

export function Composer({ onSend }: { onSend: (text: string) => void }) {
  const [text, setText] = useState("")
  const ref = useRef<HTMLTextAreaElement>(null)

  const resize = () => {
    const el = ref.current
    if (el) {
      el.style.height = "auto"
      el.style.height = `${el.scrollHeight}px`
    }
  }

  const send = () => {
    const value = text.trim()
    if (!value) {
      return
    }
    onSend(value)
    setText("")
    const el = ref.current
    if (el) {
      el.style.height = "auto"
    }
  }

  return (
    <div className="border-t px-6 py-4">
      <div className="mx-auto flex max-w-2xl items-end gap-2">
        <textarea
          ref={ref}
          value={text}
          onChange={(e) => {
            setText(e.target.value)
            resize()
          }}
          onKeyDown={(e) => {
            if (e.key === "Enter" && !e.shiftKey) {
              e.preventDefault()
              send()
            }
          }}
          rows={1}
          placeholder="write something"
          className="bg-card focus-visible:ring-ring max-h-48 flex-1 resize-none overflow-y-auto rounded-xl border px-4 py-2.5 text-sm focus-visible:ring-2 focus-visible:outline-none"
        />
        <Button size="icon" onClick={send} className="rounded-xl">
          <SendHorizontal className="size-4" />
        </Button>
      </div>
    </div>
  )
}
