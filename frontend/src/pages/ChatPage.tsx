import { useCallback, useEffect, useMemo, useState } from "react";

import { ChatInput } from "../components/Chat/ChatInput";
import { MessageList } from "../components/Chat/MessageList";
import { Sidebar } from "../components/Sidebar/Sidebar";
import { useChat } from "../hooks/useChat";
import { useSessions } from "../hooks/useSessions";

export function ChatPage() {
  const {
    sessions,
    selectedSessionId,
    isLoading: isLoadingSessions,
    error: sessionsError,
    loadSessions,
    createSession,
    selectSession,
    removeSession,
  } = useSessions();

  const {
    messages,
    isLoadingHistory,
    isSending,
    isTyping,
    error: chatError,
    loadHistory,
    sendChatMessage,
    clearMessages,
  } = useChat();

  const [isMobileSidebarOpen, setIsMobileSidebarOpen] = useState(false);

  useEffect(() => {
    void loadSessions();
  }, [loadSessions]);

  useEffect(() => {
    if (!selectedSessionId) {
      clearMessages();
      return;
    }

    void loadHistory(selectedSessionId);
  }, [selectedSessionId, loadHistory, clearMessages]);

  const handleNewChat = useCallback(async () => {
    const newSessionId = await createSession();
    if (!newSessionId) {
      return;
    }

    clearMessages();
    selectSession(newSessionId);
    setIsMobileSidebarOpen(false);
  }, [clearMessages, createSession, selectSession]);

  const handleSelectSession = useCallback(
    (sessionId: string) => {
      selectSession(sessionId);
      setIsMobileSidebarOpen(false);
    },
    [selectSession],
  );

  const handleDeleteSession = useCallback(
    async (sessionId: string) => {
      await removeSession(sessionId);
    },
    [removeSession],
  );

  const handleSendMessage = useCallback(
    async (message: string) => {
      let targetSessionId = selectedSessionId;

      if (!targetSessionId) {
        targetSessionId = await createSession();
        if (!targetSessionId) {
          return;
        }

        selectSession(targetSessionId);
        clearMessages();
      }

      await sendChatMessage(targetSessionId, message);
      await loadSessions();
    },
    [
      selectedSessionId,
      createSession,
      selectSession,
      clearMessages,
      sendChatMessage,
      loadSessions,
    ],
  );

  const isInputDisabled = useMemo(
    () => isSending || isLoadingSessions || isLoadingHistory,
    [isSending, isLoadingSessions, isLoadingHistory],
  );

  return (
    <div className="flex h-dvh w-full bg-[#212121] text-zinc-100">
      <Sidebar
        sessions={sessions}
        selectedSessionId={selectedSessionId}
        isLoading={isLoadingSessions}
        error={sessionsError}
        isMobileOpen={isMobileSidebarOpen}
        onToggleMobile={() => setIsMobileSidebarOpen((prev) => !prev)}
        onCloseMobile={() => setIsMobileSidebarOpen(false)}
        onNewChat={handleNewChat}
        onSelectSession={handleSelectSession}
        onDeleteSession={handleDeleteSession}
      />

      <main className="flex min-w-0 flex-1 flex-col pt-14 md:pt-0">
        <MessageList
          messages={messages}
          isLoadingHistory={isLoadingHistory}
          isTyping={isTyping}
          error={chatError}
        />

        <ChatInput isDisabled={isInputDisabled} onSend={handleSendMessage} />
      </main>
    </div>
  );
}
