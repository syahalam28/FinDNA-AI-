"use client";

import * as React from "react";
import { Bot, User } from "lucide-react";
import { ChatMessage } from "@/types";
import { formatDate } from "@/lib/utils";

interface MessageListProps {
  messages: ChatMessage[];
  isStreaming?: boolean;
}

export function MessageList({ messages, isStreaming = false }: MessageListProps) {
  const bottomRef = React.useRef<HTMLDivElement | null>(null);

  React.useEffect(() => {
    bottomRef.current?.scrollIntoView({ behavior: "smooth" });
  }, [messages, isStreaming]);

  return (
    <div className="flex-1 overflow-y-auto space-y-4 p-4">
      {messages.map((msg, idx) => {
        const isUser = msg.role === "user";
        const isLast = idx === messages.length - 1;

        return (
          <div
            key={msg.id || idx}
            className={`flex items-start gap-3 ${isUser ? "flex-row-reverse" : "flex-row"}`}
          >
            {/* Avatar */}
            <div
              className={`flex h-8 w-8 shrink-0 items-center justify-center rounded-xl text-xs font-bold ${
                isUser
                  ? "bg-surface-accent text-slate-200 border border-white/[0.1]"
                  : "bg-cimb-red/20 text-cimb-red border border-cimb-red/30"
              }`}
            >
              {isUser ? <User className="h-4 w-4" /> : <Bot className="h-4 w-4" />}
            </div>

            {/* Bubble */}
            <div
              className={`max-w-[82%] rounded-2xl p-4 text-xs sm:text-sm leading-relaxed space-y-1.5 ${
                isUser
                  ? "bg-cimb-red text-white rounded-tr-none shadow-cimb-glow"
                  : "bg-surface-elevated text-slate-200 border border-white/[0.08] rounded-tl-none"
              }`}
            >
              <div className="whitespace-pre-wrap">
                {msg.content}
                {isStreaming && isLast && !isUser && (
                  <span className="inline-block h-3.5 w-1.5 ml-1 bg-cimb-red animate-pulse align-middle" />
                )}
              </div>

              <div
                className={`text-[10px] font-mono text-right ${
                  isUser ? "text-white/70" : "text-slate-500"
                }`}
              >
                {formatDate(msg.timestamp || new Date().toISOString())}
              </div>
            </div>
          </div>
        );
      })}
      <div ref={bottomRef} />
    </div>
  );
}
