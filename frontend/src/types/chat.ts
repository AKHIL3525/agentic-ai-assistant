export type MessageRole = "user" | "assistant";

export interface Message {
  role: MessageRole;
  content: string;
}

export interface Session {
  session_id: string;
  title: string;
  updated_at: string;
  created_at?: string;
  user_id?: string | null;
}

export interface ChatRequest {
  session_id: string;
  message: string;
}

export interface ChatResponse {
  response: string;
}

export interface NewChatResponse {
  session_id: string;
}

export interface DeleteSessionResponse {
  ok: boolean;
  session_id: string;
}
