/**
 * Conversational AI Coach Schemas and SSE Types.
 */

export interface ChatMessage {
  id?: string;
  role: "user" | "assistant" | "system";
  content: string;
  timestamp?: string;
}

export interface CoachChatRequest {
  session_id: string;
  message: string;
  conversation_history?: { role: string; content: string }[];
}

export interface CoachStreamChunk {
  event: "start" | "token" | "suggestion" | "done" | "error" | string;
  data: Record<string, unknown>;
}

export interface CoachStartData {
  session_id: string;
  archetype: string;
}

export interface CoachTokenData {
  token?: string;
  chunk?: string;
}

export interface CoachSuggestionData {
  suggestions: string[];
}

export interface CoachDoneData {
  status: string;
}

export interface CoachErrorData {
  error: string;
}
