import { useState } from "react"
import { Plus } from "lucide-react"

import { Button, buttonVariants } from "@/components/ui/button"
import { Dialog, DialogContent, DialogTitle, DialogTrigger } from "@/components/ui/dialog"
import { Field } from "@/components/ui/field"
import { Segmented } from "@/components/ui/segmented"
import { cn } from "@/lib/utils"
import { useChats } from "@/store/chats"
import type { ChatType } from "@/types"

export function NewChatDialog() {
  const add = useChats((s) => s.add)
  const [open, setOpen] = useState(false)
  const [title, setTitle] = useState("")
  const [type, setType] = useState<ChatType>("regular")

  const create = () => {
    add(title.trim() || "untitled", type)
    setTitle("")
    setType("regular")
    setOpen(false)
  }

  return (
    <Dialog open={open} onOpenChange={setOpen}>
      <DialogTrigger className={cn(buttonVariants(), "w-full justify-start")}>
        <Plus className="size-4" />
        new chat
      </DialogTrigger>
      <DialogContent>
        <DialogTitle>new chat</DialogTitle>
        <div className="mt-4 flex flex-col gap-4">
          <Field label="title">
            <input
              autoFocus
              value={title}
              onChange={(e) => setTitle(e.target.value)}
              placeholder="untitled"
              className="bg-card focus-visible:ring-ring rounded-lg border px-3 py-2 text-sm focus-visible:ring-2 focus-visible:outline-none"
            />
          </Field>
          <Field label="type">
            <Segmented
              value={type}
              onChange={setType}
              options={[
                { value: "regular", label: "regular" },
                { value: "temporary", label: "temporary" },
              ]}
            />
          </Field>
          <Button onClick={create} className="mt-1">
            create
          </Button>
        </div>
      </DialogContent>
    </Dialog>
  )
}
