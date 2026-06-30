import { Trash2 } from "lucide-react";

import type { Session } from "../../types/chat";

interface SessionItemProps {
  session: Session;
  isSelected: boolean;
  onSelect: (sessionId: string) => void;
  onDelete: (sessionId: string) => Promise<void> | void;
}

function formatUpdatedAt(input: string): string {
  const date = new Date(input);
  if (Number.isNaN(date.getTime())) {
    return "Unknown";
  }

  return new Intl.DateTimeFormat(undefined, {
    month: "short",
    day: "numeric",
    hour: "2-digit",
    minute: "2-digit",
  }).format(date);
}

export function SessionItem({
  session,
  isSelected,
  onSelect,
  onDelete,
}: SessionItemProps) {
  return (
    <li>
      <button
        type="button"
        onClick={() => onSelect(session.session_id)}
        className={`group w-full rounded-xl border px-3 py-2 text-left transition ${
          isSelected
            ? "border-[#10A37F]/60 bg-[#10A37F]/10"
            : "border-transparent bg-[#202020] hover:border-white/10 hover:bg-[#262626]"
        }`}
      >
        <div className="flex items-start justify-between gap-2">
          <div className="min-w-0">
            <p className="truncate text-sm font-medium text-zinc-100">{session.title || "New Chat"}</p>
            <p className="mt-1 text-xs text-zinc-400">{formatUpdatedAt(session.updated_at)}</p>
          </div>

          <span
            role="button"
            tabIndex={0}
            onClick={(event) => {
              event.stopPropagation();
              void onDelete(session.session_id);
            }}
            onKeyDown={(event) => {
              if (event.key === "Enter" || event.key === " ") {
                event.preventDefault();
                event.stopPropagation();
                void onDelete(session.session_id);
              }
            }}
            className="inline-flex h-7 w-7 flex-shrink-0 items-center justify-center rounded-md text-zinc-500 opacity-0 transition hover:bg-red-500/20 hover:text-red-300 group-hover:opacity-100"
            aria-label={`Delete ${session.title || "chat"}`}
          >
            <Trash2 className="h-3.5 w-3.5" />
          </span>
        </div>
      </button>
    </li>
  );
}
