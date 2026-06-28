import { create } from "zustand"

import { api } from "@/lib/api"

interface SettingsState {
  disappearSeconds: number
  disappearOpacity: number
  backupStatus: string | null
  load: () => Promise<void>
  setDisappear: (seconds: number) => Promise<void>
  setOpacity: (percent: number) => Promise<void>
  runBackup: () => Promise<void>
  runRestore: () => Promise<void>
}

export const useSettings = create<SettingsState>((set) => ({
  disappearSeconds: 60,
  disappearOpacity: 60,
  backupStatus: null,
  load: async () => {
    const s = await api.getSettings()
    set({ disappearSeconds: s.disappear_seconds, disappearOpacity: s.opacity_pct })
  },
  setDisappear: async (seconds) => {
    const s = await api.updateSettings({ disappear_seconds: seconds })
    set({ disappearSeconds: s.disappear_seconds })
  },
  setOpacity: async (percent) => {
    const s = await api.updateSettings({ opacity_pct: percent })
    set({ disappearOpacity: s.opacity_pct })
  },
  runBackup: async () => {
    try {
      await api.runBackup()
      set({ backupStatus: "backed up just now" })
    } catch {
      set({ backupStatus: "backup failed" })
    }
  },
  runRestore: async () => {
    try {
      await api.runRestore()
      set({ backupStatus: "restored from backup" })
    } catch {
      set({ backupStatus: "restore failed" })
    }
  },
}))
