"use client";

import * as React from "react";
import { motion, AnimatePresence } from "framer-motion";
import {
  Bot,
  MessageSquare,
  RotateCcw,
  Send,
  Sparkles,
  StopCircle,
  X,
} from "lucide-react";
import { Button } from "@/components/ui/Button";
import { Input } from "@/components/ui/Input";
import { Badge } from "@/components/ui/Badge";
import { MessageList } from "./MessageList";
import { PromptSuggestions } from "./PromptSuggestions";
import { useCoachChat } from "@/hooks/useCoachChat";

interface CoachDrawerProps {
  isOpen: boolean;
  onClose: () => void;
  sessionId?: string;
  archetype?: string;
}

export function CoachDrawer({ isOpen, onClose, sessionId, archetype }: CoachDrawerProps) {
  const {
    messages,
    isStreaming,
    suggestions,
    error,
    sendMessage,
    abortChat,
    clearChat,
  } = useCoachChat({
    sessionId,
    initialSuggestions: archetype
      ? [
          `How does my ${archetype} profile perform during market drawdowns?`,
          "What is my optimal asset allocation across CIMB funds?",
          "How can I set up automated monthly DCA investments?",
        ]
      : undefined,
  });

  const [inputVal, setInputVal] = React.useState<string>("");

  const handleSend = (e: React.FormEvent) => {
    e.preventDefault();
    if (!inputVal.trim() || isStreaming) return;
    const text = inputVal;
    setInputVal("");
    void sendMessage(text);
  };

  const handleSelectSuggestion = (sug: string) => {
    void sendMessage(sug);
  };

  return (
    <AnimatePresence>
      {isOpen && (
        <div className="fixed inset-0 z-50 overflow-hidden">
          {/* Backdrop */}
          <motion.div
            initial={{ opacity: 0 }}
            animate={{ opacity: 1 }}
            exit={{ opacity: 0 }}
            className="fixed inset-0 bg-black/60 backdrop-blur-xs"
            onClick={onClose}
          />

          {/* Slide-over Drawer Panel */}
          <motion.div
            initial={{ x: "100%" }}
            animate={{ x: 0 }}
            exit={{ x: "100%" }}
            transition={{ type: "spring", stiffness: 320, damping: 30 }}
            className="fixed inset-y-0 right-0 flex max-w-full pl-10"
          >
            <div className="w-screen max-w-md border-l border-white/[0.08] bg-surface-card flex flex-col shadow-2xl">
              {/* Header */}
              <div className="flex items-center justify-between border-b border-white/[0.08] p-4 bg-surface-elevated/80">
                <div className="flex items-center gap-3">
                  <div className="flex h-10 w-10 items-center justify-center rounded-xl bg-cimb-red/20 text-cimb-red border border-cimb-red/30">
                    <Bot className="h-5 w-5" />
                  </div>
                  <div>
                    <div className="flex items-center gap-2">
                      <h3 className="font-display text-sm font-bold text-white">
                        CIMB FinDNA AI Coach
                      </h3>
                      <Badge variant="success" size="sm" className="text-[9px] py-0">
                        24/7 ONLINE
                      </Badge>
                    </div>
                    <p className="text-[11px] text-slate-400">
                      Behavioral Financial Advisory • SSE Stream
                    </p>
                  </div>
                </div>

                <div className="flex items-center gap-1">
                  <button
                    onClick={clearChat}
                    title="Reset Conversation"
                    className="rounded-lg p-2 text-slate-400 hover:bg-white/[0.06] hover:text-slate-200 transition-colors"
                  >
                    <RotateCcw className="h-4 w-4" />
                  </button>
                  <button
                    onClick={onClose}
                    className="rounded-lg p-2 text-slate-400 hover:bg-white/[0.06] hover:text-slate-200 transition-colors"
                  >
                    <X className="h-5 w-5" />
                  </button>
                </div>
              </div>

              {/* Chat Message List */}
              <MessageList messages={messages} isStreaming={isStreaming} />

              {/* Error Alert */}
              {error && (
                <div className="px-4 py-2 bg-red-500/10 border-t border-red-500/30 text-xs text-red-300">
                  {error}
                </div>
              )}

              {/* Suggestions Chips & Input Form */}
              <div className="border-t border-white/[0.08] p-4 space-y-3 bg-surface-elevated/40">
                <PromptSuggestions
                  suggestions={suggestions}
                  onSelect={handleSelectSuggestion}
                  disabled={isStreaming}
                />

                <form onSubmit={handleSend} className="flex items-center gap-2">
                  <Input
                    type="text"
                    value={inputVal}
                    onChange={(e) => setInputVal(e.target.value)}
                    placeholder="Ask your AI Financial Coach..."
                    disabled={isStreaming}
                    className="flex-1"
                  />

                  {isStreaming ? (
                    <Button
                      type="button"
                      variant="danger"
                      size="md"
                      onClick={abortChat}
                      title="Stop Streaming"
                    >
                      <StopCircle className="h-4 w-4" />
                    </Button>
                  ) : (
                    <Button
                      type="submit"
                      variant="primary"
                      size="md"
                      disabled={!inputVal.trim()}
                    >
                      <Send className="h-4 w-4" />
                    </Button>
                  )}
                </form>
              </div>
            </div>
          </motion.div>
        </div>
      )}
    </AnimatePresence>
  );
}
