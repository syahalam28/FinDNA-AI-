/**
 * Server-Sent Events (SSE) Stream Reader for AI Coach.
 * Parses POST-based SSE streams with event: and data: lines.
 */
import { CoachChatRequest } from "@/types";

const API_BASE_URL = process.env.NEXT_PUBLIC_API_URL || "http://127.0.0.1:8000";

export interface SSECallbacks {
  onStart?: (data: { session_id?: string; archetype?: string }) => void;
  onToken?: (token: string) => void;
  onSuggestion?: (suggestions: string[]) => void;
  onDone?: () => void;
  onError?: (error: Error) => void;
}

export async function streamCoachChat(
  request: CoachChatRequest,
  callbacks: SSECallbacks,
  signal?: AbortSignal
): Promise<void> {
  const url = `${API_BASE_URL}/api/v1/coach/chat`;

  try {
    const response = await fetch(url, {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
        Accept: "text/event-stream",
        "X-Client-Timestamp": new Date().toISOString(),
      },
      body: JSON.stringify(request),
      signal,
    });

    if (!response.ok) {
      const errText = await response.text();
      throw new Error(`Coach stream failed (${response.status}): ${errText}`);
    }

    if (!response.body) {
      throw new Error("No response body available in stream response");
    }

    const reader = response.body.getReader();
    const decoder = new TextDecoder("utf-8");
    let buffer = "";

    while (true) {
      const { done, value } = await reader.read();
      if (done) break;

      buffer += decoder.decode(value, { stream: true });
      const lines = buffer.split("\n");
      // Keep the last incomplete fragment in buffer
      buffer = lines.pop() ?? "";

      let currentEvent = "message";

      for (const line of lines) {
        const trimmed = line.trim();
        if (!trimmed) continue;

        if (trimmed.startsWith("event:")) {
          currentEvent = trimmed.slice(6).trim();
        } else if (trimmed.startsWith("data:")) {
          const rawData = trimmed.slice(5).trim();
          try {
            const dataObj = JSON.parse(rawData);

            if (currentEvent === "start") {
              callbacks.onStart?.(dataObj);
            } else if (currentEvent === "token") {
              const token = dataObj.token ?? dataObj.chunk ?? "";
              if (token) {
                callbacks.onToken?.(token);
              }
            } else if (currentEvent === "suggestion") {
              const suggestions = dataObj.suggestions ?? [];
              callbacks.onSuggestion?.(suggestions);
            } else if (currentEvent === "done") {
              callbacks.onDone?.();
            } else if (currentEvent === "error") {
              callbacks.onError?.(new Error(dataObj.error || "Unknown stream error"));
            } else {
              // Fallback for general data
              if (dataObj.token || dataObj.chunk) {
                callbacks.onToken?.(dataObj.token || dataObj.chunk);
              }
              if (dataObj.suggestions) {
                callbacks.onSuggestion?.(dataObj.suggestions);
              }
            }
          } catch {
            // Raw text fallback if JSON parsing fails
            if (currentEvent === "token" || currentEvent === "message") {
              callbacks.onToken?.(rawData);
            }
          }
        }
      }
    }

    callbacks.onDone?.();
  } catch (err: unknown) {
    if (signal?.aborted) {
      return;
    }
    const error = err instanceof Error ? err : new Error(String(err));
    callbacks.onError?.(error);
  }
}
