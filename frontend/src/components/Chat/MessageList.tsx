import { useEffect, useRef } from "react";

import type { Message } from "../../types/chat";
import { TypingIndicator } from "../Common/TypingIndicator";
import { MessageBubble } from "./MessageBubble";

interface MessageListProps {
  messages: Message[];
  isLoadingHistory: boolean;
  isTyping: boolean;
  error: string | null;
}

export function MessageList({
  messages,
  isLoadingHistory,
  isTyping,
  error,
}: MessageListProps) {
  const scrollContainerRef = useRef<HTMLDivElement | null>(null);
  const bottomAnchorRef = useRef<HTMLDivElement | null>(null);

  useEffect(() => {
    bottomAnchorRef.current?.scrollIntoView({ behavior: "smooth", block: "end" });
  }, [messages, isTyping, isLoadingHistory]);

  return (
    <div
      ref={scrollContainerRef}
      className="flex-1 overflow-y-auto overscroll-contain bg-[#212121] pb-4"
    >
      {isLoadingHistory ? (
        <div className="flex h-full items-center justify-center px-6 py-10 text-sm text-zinc-400">
          Loading conversation...
        </div>
      ) : messages.length === 0 ? (
        <div className="flex h-full flex-col items-center justify-center px-6 py-10 text-center">
          <h2 className="text-lg font-semibold text-zinc-100">Start a new conversation</h2>
          <p className="mt-2 max-w-md text-sm text-zinc-400">
            Ask about warranty, installation, product technology, or spare parts.
          </p>
        </div>
      ) : (
        <>
          {messages.map((message, index) => (
            <MessageBubble
              key={`${message.role}-${index}-${message.content.slice(0, 24)}`}
              message={message}
            />
          ))}
        </>
      )}

      {error && (
        <div className="mx-3 mt-2 rounded-xl border border-red-400/30 bg-red-500/10 px-4 py-3 text-sm text-red-200 sm:mx-6">
          {error}
        </div>
      )}

      {isTyping && <TypingIndicator />}

      <div ref={bottomAnchorRef} className="h-1 w-full" aria-hidden="true" />
    </div>
  );
}
