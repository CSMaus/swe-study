import { useEffect } from "react"
import { createFileRoute } from "@tanstack/react-router"

import { ChatPanel } from "@/components/chat/chat-panel"
import { ChatList } from "@/components/sidebar/chat-list"
import { useChats } from "@/store/chats"
import { useSettings } from "@/store/settings"

export const Route = createFileRoute("/")({
  component: Home,
})

function Home() {
  const loadChats = useChats((s) => s.load)
  const loadSettings = useSettings((s) => s.load)

  useEffect(() => {
    loadChats()
    loadSettings()
  }, [loadChats, loadSettings])

  return (
    <div className="bg-background flex h-screen">
      <ChatList />
      <ChatPanel />
    </div>
  )
}
