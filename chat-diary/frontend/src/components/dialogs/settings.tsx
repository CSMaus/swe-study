import { useState } from "react"
import { Settings } from "lucide-react"

import { ConfirmDialog } from "@/components/dialogs/confirm"
import { useTheme } from "@/components/theme-provider"
import { Button, buttonVariants } from "@/components/ui/button"
import { Dialog, DialogContent, DialogTitle, DialogTrigger } from "@/components/ui/dialog"
import { Field } from "@/components/ui/field"
import { Segmented } from "@/components/ui/segmented"
import { cn } from "@/lib/utils"
import { useChats } from "@/store/chats"
import { useSettings } from "@/store/settings"

export function SettingsDialog() {
  const disappearSeconds = useSettings((s) => s.disappearSeconds)
  const setDisappear = useSettings((s) => s.setDisappear)
  const disappearOpacity = useSettings((s) => s.disappearOpacity)
  const setOpacity = useSettings((s) => s.setOpacity)
  const runBackup = useSettings((s) => s.runBackup)
  const runRestore = useSettings((s) => s.runRestore)
  const loadSettings = useSettings((s) => s.load)
  const backupStatus = useSettings((s) => s.backupStatus)
  const loadChats = useChats((s) => s.load)
  const { theme, setTheme } = useTheme()
  const [restoreOpen, setRestoreOpen] = useState(false)

  const restore = async () => {
    await runRestore()
    await loadChats()
    await loadSettings()
  }

  return (
    <Dialog>
      <DialogTrigger className={cn(buttonVariants({ variant: "ghost", size: "icon" }))}>
        <Settings className="size-4" />
      </DialogTrigger>
      <DialogContent>
        <DialogTitle>settings</DialogTitle>
        <div className="mt-4 flex flex-col gap-5">
          <Field label="disappear time, seconds">
            <input
              type="number"
              min={1}
              value={disappearSeconds}
              onChange={(e) => setDisappear(Number(e.target.value))}
              className="bg-card focus-visible:ring-ring w-28 rounded-lg border px-3 py-2 text-sm focus-visible:ring-2 focus-visible:outline-none"
            />
          </Field>
          <Field label="temporary chat opacity, %">
            <input
              type="number"
              min={0}
              max={100}
              value={disappearOpacity}
              onChange={(e) => setOpacity(Number(e.target.value))}
              className="bg-card focus-visible:ring-ring w-28 rounded-lg border px-3 py-2 text-sm focus-visible:ring-2 focus-visible:outline-none"
            />
          </Field>
          <Field label="theme">
            <Segmented
              value={theme}
              onChange={setTheme}
              options={[
                { value: "light", label: "light" },
                { value: "dark", label: "dark" },
                { value: "system", label: "system" },
              ]}
            />
          </Field>
          <Field label="backup">
            <div className="flex flex-wrap items-center gap-3">
              <Button variant="outline" size="sm" onClick={runBackup}>
                back up now
              </Button>
              <Button variant="outline" size="sm" onClick={() => setRestoreOpen(true)}>
                restore from backup
              </Button>
              {backupStatus && (
                <span className="text-muted-foreground text-xs">{backupStatus}</span>
              )}
            </div>
          </Field>
        </div>
      </DialogContent>
      <ConfirmDialog
        open={restoreOpen}
        onOpenChange={setRestoreOpen}
        title="restore from backup?"
        message="loads the latest backup into the database. it does not overwrite existing entries."
        confirmLabel="restore"
        confirmVariant="default"
        onConfirm={restore}
      />
    </Dialog>
  )
}
