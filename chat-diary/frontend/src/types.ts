export type ChatType = "regular" | "temporary"
export type MessageType = "regular" | "disappearing"
export type MessageRole = "user" | "assistant"
export type Category = "ideas" | "game" | "fantasy"
export type ContextMode = "all" | "ai_only"

export interface Chat {
  id: number
  title: string
  type: ChatType
  aiEnabled: boolean
  aiContextMode: ContextMode
  createdAt: string
  updatedAt: string
}

export interface Message {
  id: number
  chatId: number
  role: MessageRole
  content: string
  type: MessageType
  category: Category | null
  wasEdited: boolean
  createdAt: string
  updatedAt: string
}
