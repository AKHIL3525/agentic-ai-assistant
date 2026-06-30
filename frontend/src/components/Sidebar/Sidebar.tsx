import { Menu, MessageSquarePlus, X } from "lucide-react";

import type { Session } from "../../types/chat";
import { SessionItem } from "./SessionItem";

interface SidebarProps {
  sessions: Session[];
  selectedSessionId: string | null;
  isLoading: boolean;
  error: string | null;
  isMobileOpen: boolean;
  onToggleMobile: () => void;
  onCloseMobile: () => void;
  onNewChat: () => Promise<void> | void;
  onSelectSession: (sessionId: string) => void;
  onDeleteSession: (sessionId: string) => Promise<void> | void;
}

export function Sidebar({
  sessions,
  selectedSessionId,
  isLoading,
  error,
  isMobileOpen,
  onToggleMobile,
  onCloseMobile,
  onNewChat,
  onSelectSession,
  onDeleteSession,
}: SidebarProps) {
  return (
    <>
      <button
        type="button"
        onClick={onToggleMobile}
        className="fixed left-3 top-3 z-40 inline-flex h-10 w-10 items-center justify-center rounded-xl border border-white/10 bg-[#171717] text-zinc-200 shadow-lg md:hidden"
        aria-label="Toggle sidebar"
      >
        {isMobileOpen ? <X className="h-5 w-5" /> : <Menu className="h-5 w-5" />}
      </button>

      {isMobileOpen && (
        <button
          type="button"
          className="fixed inset-0 z-30 bg-black/50 backdrop-blur-[1px] md:hidden"
          onClick={onCloseMobile}
          aria-label="Close sidebar"
        />
      )}

      <aside
        className={`fixed inset-y-0 left-0 z-40 flex w-[280px] flex-col border-r border-white/10 bg-[#171717] transition-transform duration-200 ease-out md:static md:z-10 md:translate-x-0 ${
          isMobileOpen ? "translate-x-0" : "-translate-x-full"
        }`}
      >
        <div className="flex items-center justify-between border-b border-white/10 px-3 py-3">
          <h1 className="text-sm font-semibold tracking-wide text-zinc-100">Sharp Support</h1>

          <button
            type="button"
            onClick={() => void onNewChat()}
            className="inline-flex items-center gap-1 rounded-lg bg-[#10A37F] px-2.5 py-1.5 text-xs font-semibold text-[#07251d] transition hover:brightness-110"
          >
            <MessageSquarePlus className="h-3.5 w-3.5" />
            New Chat
          </button>
        </div>

        <div className="flex-1 overflow-y-auto px-2 py-3">
          {isLoading ? (
            <div className="rounded-xl border border-white/10 bg-[#202020] px-3 py-3 text-sm text-zinc-400">
              Loading sessions...
            </div>
          ) : sessions.length === 0 ? (
            <div className="rounded-xl border border-dashed border-white/15 bg-[#1f1f1f] px-3 py-4 text-sm text-zinc-400">
              No conversations yet. Start a new chat.
            </div>
          ) : (
            <ul className="space-y-2">
              {sessions.map((session) => (
                <SessionItem
                  key={session.session_id}
                  session={session}
                  isSelected={session.session_id === selectedSessionId}
                  onSelect={(sessionId) => {
                    onSelectSession(sessionId);
                    onCloseMobile();
                  }}
                  onDelete={onDeleteSession}
                />
              ))}
            </ul>
          )}

          {error && (
            <div className="mt-3 rounded-xl border border-red-400/30 bg-red-500/10 px-3 py-2 text-xs text-red-200">
              {error}
            </div>
          )}
        </div>
      </aside>
    </>
  );
}
