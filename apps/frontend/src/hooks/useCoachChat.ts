"use client";

import { useCallback, useRef, useState } from "react";
import { streamCoachChat } from "@/lib/sse";
import { ChatMessage, CoachChatRequest } from "@/types";

interface UseCoachChatOptions {
  sessionId?: string;
  initialSuggestions?: string[];
}

export function useCoachChat({ sessionId, initialSuggestions = [] }: UseCoachChatOptions = {}) {
  const [messages, setMessages] = useState<ChatMessage[]>([
    {
      id: "msg_init",
      role: "assistant",
      content:
        "Hello! I'm your CIMB FinDNA AI Financial Coach. Ask me anything about your psychometric risk profile, behavioral tendencies, or tailored CIMB wealth strategies.",
      timestamp: new Date().toISOString(),
    },
  ]);
  const [isStreaming, setIsStreaming] = useState<boolean>(false);
  const [suggestions, setSuggestions] = useState<string[]>(
    initialSuggestions.length > 0
      ? initialSuggestions
      : [
          "How does my Archetype affect market downturn decisions?",
          "How can I set up automated DCA investing?",
          "Which CIMB funds match my risk profile?",
        ]
  );
  const [error, setError] = useState<string | null>(null);
  const abortControllerRef = useRef<AbortController | null>(null);

  const sendMessage = useCallback(
    async (text: string) => {
      if (!text.trim() || isStreaming) return;

      const userMsgId = `msg_user_${Date.now()}`;
      const assistantMsgId = `msg_asst_${Date.now() + 1}`;

      const newUserMessage: ChatMessage = {
        id: userMsgId,
        role: "user",
        content: text.trim(),
        timestamp: new Date().toISOString(),
      };

      const newAssistantMessage: ChatMessage = {
        id: assistantMsgId,
        role: "assistant",
        content: "",
        timestamp: new Date().toISOString(),
      };

      // Construct history
      const historyToSend = messages
        .filter((m) => m.role === "user" || m.role === "assistant")
        .map((m) => ({ role: m.role, content: m.content }));

      setMessages((prev) => [...prev, newUserMessage, newAssistantMessage]);
      setIsStreaming(true);
      setError(null);

      // Abort any previous pending stream
      if (abortControllerRef.current) {
        abortControllerRef.current.abort();
      }
      abortControllerRef.current = new AbortController();

      const sid = sessionId || "demo_session_" + Math.floor(1000 + Math.random() * 9000);

      const request: CoachChatRequest = {
        session_id: sid,
        message: text.trim(),
        conversation_history: historyToSend,
      };

      await streamCoachChat(
        request,
        {
          onToken: (token) => {
            setMessages((prev) =>
              prev.map((msg) =>
                msg.id === assistantMsgId
                  ? { ...msg, content: msg.content + token }
                  : msg
              )
            );
          },
          onSuggestion: (newSuggestions) => {
            if (newSuggestions && newSuggestions.length > 0) {
              setSuggestions(newSuggestions);
            }
          },
          onDone: () => {
            setIsStreaming(false);
          },
          onError: (err) => {
            setError(err.message);
            setIsStreaming(false);
            setMessages((prev) =>
              prev.map((msg) =>
                msg.id === assistantMsgId && !msg.content
                  ? {
                      ...msg,
                      content:
                        "I'm momentarily recalibrating with your risk profile. As a general rule for your DNA persona, maintaining automated discipline and avoiding panic during drawdowns yields optimal compound returns.",
                    }
                  : msg
              )
            );
          },
        },
        abortControllerRef.current.signal
      );
    },
    [messages, isStreaming, sessionId]
  );

  const abortChat = useCallback(() => {
    if (abortControllerRef.current) {
      abortControllerRef.current.abort();
      setIsStreaming(false);
    }
  }, []);

  const clearChat = useCallback(() => {
    setMessages([
      {
        id: `msg_init_${Date.now()}`,
        role: "assistant",
        content:
          "Hello! I'm your CIMB FinDNA AI Financial Coach. Ask me anything about your psychometric risk profile, behavioral tendencies, or tailored CIMB wealth strategies.",
        timestamp: new Date().toISOString(),
      },
    ]);
  }, []);

  return {
    messages,
    isStreaming,
    suggestions,
    error,
    sendMessage,
    abortChat,
    clearChat,
  };
}
