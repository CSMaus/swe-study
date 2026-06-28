import { Button } from "@/components/ui/button"
import { Dialog, DialogContent, DialogTitle } from "@/components/ui/dialog"
import { useChats } from "@/store/chats"
import { useMessages } from "@/store/messages"
import type { Chat } from "@/types"

export function ChangeTypeDialog({
  chat,
  open,
  onOpenChange,
}: {
  chat: Chat
  open: boolean
  onOpenChange: (open: boolean) => void
}) {
  const changeType = useChats((s) => s.changeType)
  const loadMessages = useMessages((s) => s.load)
  const toRegular = chat.type === "temporary"

  const apply = async (applyToExisting: boolean) => {
    await changeType(chat.id, !toRegular, applyToExisting)
    await loadMessages(chat.id)
    onOpenChange(false)
  }

  return (
    <Dialog open={open} onOpenChange={onOpenChange}>
      <DialogContent>
        <DialogTitle>{toRegular ? "make regular" : "make temporary"}</DialogTitle>
        {toRegular ? (
          <>
            <p className="text-muted-foreground mt-2 text-sm">
              apply the regular type to previous messages too, or only to new ones? disappearing
              messages are never converted.
            </p>
            <div className="mt-5 flex justify-end gap-2">
              <Button variant="outline" size="sm" onClick={() => apply(false)}>
                only new
              </Button>
              <Button size="sm" onClick={() => apply(true)}>
                convert all
              </Button>
            </div>
          </>
        ) : (
          <>
            <p className="text-muted-foreground mt-2 text-sm">
              new messages will disappear after the set time. existing messages stay as they are.
            </p>
            <div className="mt-5 flex justify-end gap-2">
              <Button variant="outline" size="sm" onClick={() => onOpenChange(false)}>
                cancel
              </Button>
              <Button size="sm" onClick={() => apply(false)}>
                make temporary
              </Button>
            </div>
          </>
        )}
      </DialogContent>
    </Dialog>
  )
}
