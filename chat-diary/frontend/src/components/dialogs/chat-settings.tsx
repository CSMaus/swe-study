import { useState } from "react"
import { Settings2 } from "lucide-react"

import { ChangeTypeDialog } from "@/components/dialogs/change-type"
import { Button, buttonVariants } from "@/components/ui/button"
import { Dialog, DialogContent, DialogTitle, DialogTrigger } from "@/components/ui/dialog"
import { Field } from "@/components/ui/field"
import { Segmented } from "@/components/ui/segmented"
import { Switch } from "@/components/ui/switch"
import { cn } from "@/lib/utils"
import { useChats } from "@/store/chats"
import type { Chat } from "@/types"

export function ChatSettings({ chat }: { chat: Chat }) {
  const toggleAi = useChats((s) => s.toggleAi)
  const setContext = useChats((s) => s.setContext)
  const [changeOpen, setChangeOpen] = useState(false)

  return (
    <>
      <Dialog>
        <DialogTrigger className={cn(buttonVariants({ variant: "ghost", size: "icon" }))}>
          <Settings2 className="size-4" />
        </DialogTrigger>
        <DialogContent>
          <DialogTitle>chat settings</DialogTitle>
          <div className="mt-4 flex flex-col gap-5">
            <div className="flex items-center justify-between">
              <span className="text-sm">ai assistant</span>
              <Switch
                checked={chat.aiEnabled}
                onCheckedChange={(v) => toggleAi(chat.id, v)}
              />
            </div>
            <Field label="ai sees">
              <Segmented
                value={chat.aiContextMode}
                onChange={(v) => setContext(chat.id, v)}
                options={[
                  { value: "all", label: "all messages" },
                  { value: "ai_only", label: "only with ai on" },
                ]}
              />
            </Field>
            <Field label="type">
              <Button variant="outline" size="sm" onClick={() => setChangeOpen(true)}>
                {chat.type === "regular" ? "make temporary" : "make regular"}
              </Button>
            </Field>
          </div>
        </DialogContent>
      </Dialog>
      <ChangeTypeDialog chat={chat} open={changeOpen} onOpenChange={setChangeOpen} />
    </>
  )
}
