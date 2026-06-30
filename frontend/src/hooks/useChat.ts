import { useCallback, useMemo, useRef, useState } from "react";

import { getHistory, sendMessage } from "../services/api";
import type { Message } from "../types/chat";

interface UseChatResult {
  messages: Message[];
  isLoadingHistory: boolean;
  isSending: boolean;
  isTyping: boolean;
  error: string | null;
  loadHistory: (sessionId: string) => Promise<void>;
  sendChatMessage: (sessionId: string, input: string) => Promise<void>;
  clearMessages: () => void;
}

function normalizeMessage(input: string): string {
  return input.trim();
}

export function useChat(): UseChatResult {
  const [messages, setMessages] = useState<Message[]>([]);
  const [isLoadingHistory, setIsLoadingHistory] = useState<boolean>(false);
  const [isSending, setIsSending] = useState<boolean>(false);
  const [isTyping, setIsTyping] = useState<boolean>(false);
  const [error, setError] = useState<string | null>(null);

  const historyRequestIdRef = useRef(0);

  const loadHistory = useCallback(async (sessionId: string) => {
    const requestId = ++historyRequestIdRef.current;

    setIsLoadingHistory(true);
    setError(null);

    try {
      const history = await getHistory(sessionId);

      // Ignore stale responses if user switched sessions quickly.
      if (requestId !== historyRequestIdRef.current) {
        return;
      }

      setMessages(history);
    } catch (err) {
      if (requestId !== historyRequestIdRef.current) {
        return;
      }

      const message = err instanceof Error ? err.message : "Failed to load history.";
      setError(message);
      setMessages([]);
    } finally {
      if (requestId === historyRequestIdRef.current) {
        setIsLoadingHistory(false);
      }
    }
  }, []);

  const sendChatMessage = useCallback(async (sessionId: string, input: string) => {
    const content = normalizeMessage(input);
    if (!content) {
      return;
    }

    setError(null);
    setIsSending(true);
    setIsTyping(true);

    setMessages((previous) => [
      ...previous,
      {
        role: "user",
        content,
      },
    ]);

    try {
      const response = await sendMessage({
        session_id: sessionId,
        message: content,
      });

      setMessages((previous) => [
        ...previous,
        {
          role: "assistant",
          content: response.response,
        },
      ]);
    } catch (err) {
      const message = err instanceof Error ? err.message : "Failed to send message.";
      setError(message);

      setMessages((previous) => [
        ...previous,
        {
          role: "assistant",
          content: "Sorry, I ran into an issue while processing that. Please try again.",
        },
      ]);
    } finally {
      setIsTyping(false);
      setIsSending(false);
    }
  }, []);

  const clearMessages = useCallback(() => {
    historyRequestIdRef.current += 1;
    setMessages([]);
    setError(null);
    setIsLoadingHistory(false);
    setIsTyping(false);
    setIsSending(false);
  }, []);

  return useMemo(
    () => ({
      messages,
      isLoadingHistory,
      isSending,
      isTyping,
      error,
      loadHistory,
      sendChatMessage,
      clearMessages,
    }),
    [
      messages,
      isLoadingHistory,
      isSending,
      isTyping,
      error,
      loadHistory,
      sendChatMessage,
      clearMessages,
    ],
  );
}
