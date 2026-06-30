import type { Dispatch, SetStateAction } from "react";
import { useCallback, useMemo, useState } from "react";

import { deleteSession, getSessions, newChat } from "../services/api";
import type { Session } from "../types/chat";

interface UseSessionsResult {
  sessions: Session[];
  selectedSessionId: string | null;
  isLoading: boolean;
  error: string | null;
  loadSessions: () => Promise<void>;
  createSession: () => Promise<string | null>;
  selectSession: (sessionId: string | null) => void;
  removeSession: (sessionId: string) => Promise<boolean>;
  setSessions: Dispatch<SetStateAction<Session[]>>;
}

function sortByUpdatedAtDesc(items: Session[]): Session[] {
  return [...items].sort((a, b) => {
    const aTime = new Date(a.updated_at).getTime();
    const bTime = new Date(b.updated_at).getTime();
    return bTime - aTime;
  });
}

export function useSessions(): UseSessionsResult {
  const [sessions, setSessions] = useState<Session[]>([]);
  const [selectedSessionId, setSelectedSessionId] = useState<string | null>(null);
  const [isLoading, setIsLoading] = useState<boolean>(false);
  const [error, setError] = useState<string | null>(null);

  const loadSessions = useCallback(async () => {
    setIsLoading(true);
    setError(null);

    try {
      const response = await getSessions();
      const ordered = sortByUpdatedAtDesc(response);
      setSessions(ordered);

      if (ordered.length === 0) {
        setSelectedSessionId(null);
        return;
      }

      setSelectedSessionId((previous) => {
        if (previous && ordered.some((item) => item.session_id === previous)) {
          return previous;
        }
        return ordered[0].session_id;
      });
    } catch (err) {
      const message = err instanceof Error ? err.message : "Failed to load sessions.";
      setError(message);
    } finally {
      setIsLoading(false);
    }
  }, []);

  const createSession = useCallback(async (): Promise<string | null> => {
    setIsLoading(true);
    setError(null);

    try {
      const created = await newChat();
      setSelectedSessionId(created.session_id);

      try {
        const refreshed = await getSessions();
        const ordered = sortByUpdatedAtDesc(refreshed);
        setSessions(ordered);
      } catch {
        // Keep chat flow moving even if list refresh fails transiently.
      }

      return created.session_id;
    } catch (err) {
      const message = err instanceof Error ? err.message : "Failed to create session.";
      setError(message);
      return null;
    } finally {
      setIsLoading(false);
    }
  }, []);

  const removeSession = useCallback(
    async (sessionId: string): Promise<boolean> => {
      setError(null);

      try {
        await deleteSession(sessionId);

        setSessions((previous) => {
          const filtered = previous.filter((item) => item.session_id !== sessionId);

          setSelectedSessionId((current) => {
            if (current !== sessionId) {
              return current;
            }
            return filtered.length > 0 ? filtered[0].session_id : null;
          });

          return filtered;
        });

        return true;
      } catch (err) {
        const message = err instanceof Error ? err.message : "Failed to delete session.";
        setError(message);
        return false;
      }
    },
    [],
  );

  const selectSession = useCallback((sessionId: string | null) => {
    setSelectedSessionId(sessionId);
  }, []);

  return useMemo(
    () => ({
      sessions,
      selectedSessionId,
      isLoading,
      error,
      loadSessions,
      createSession,
      selectSession,
      removeSession,
      setSessions,
    }),
    [
      sessions,
      selectedSessionId,
      isLoading,
      error,
      loadSessions,
      createSession,
      selectSession,
      removeSession,
      setSessions,
    ],
  );
}
