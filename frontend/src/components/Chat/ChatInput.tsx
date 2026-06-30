import { useMemo, useState } from "react";
import { SendHorizontal } from "lucide-react";

interface ChatInputProps {
  isDisabled: boolean;
  onSend: (message: string) => Promise<void> | void;
  maxLength?: number;
}

const DEFAULT_MAX_LENGTH = 2000;

export function ChatInput({
  isDisabled,
  onSend,
  maxLength = DEFAULT_MAX_LENGTH,
}: ChatInputProps) {
  const [value, setValue] = useState("");

  const trimmed = value.trim();
  const canSend = !isDisabled && trimmed.length > 0 && value.length <= maxLength;

  const counterColorClass = useMemo(() => {
    if (value.length > maxLength) {
      return "text-red-400";
    }
    if (value.length > maxLength * 0.8) {
      return "text-amber-400";
    }
    return "text-zinc-500";
  }, [maxLength, value.length]);

  async function submitMessage() {
    if (!canSend) {
      return;
    }

    const message = trimmed;
    setValue("");

    try {
      await onSend(message);
    } catch {
      // Parent hook handles error state; input remains controlled here.
    }
  }

  return (
    <div className="sticky bottom-0 w-full border-t border-white/10 bg-[#212121]/95 px-3 pb-3 pt-2 backdrop-blur sm:px-6 sm:pb-4">
      <div className="mx-auto w-full max-w-4xl">
        <label htmlFor="chat-input" className="sr-only">
          Type your message
        </label>

        <div className="rounded-2xl border border-white/10 bg-[#2F2F2F] p-2 shadow-lg">
          <textarea
            id="chat-input"
            value={value}
            onChange={(event) => setValue(event.target.value)}
            placeholder="Message Sharp Support..."
            disabled={isDisabled}
            rows={1}
            maxLength={maxLength + 100}
            onKeyDown={(event) => {
              if (event.key === "Enter" && !event.shiftKey) {
                event.preventDefault();
                void submitMessage();
              }
            }}
            className="max-h-56 min-h-[44px] w-full resize-y border-0 bg-transparent px-2 py-2 text-sm leading-6 text-zinc-100 outline-none placeholder:text-zinc-500 disabled:cursor-not-allowed disabled:opacity-60"
          />

          <div className="mt-2 flex items-center justify-between px-1">
            <div className="text-xs text-zinc-500">
              Enter to send, Shift+Enter for newline
            </div>

            <div className="flex items-center gap-3">
              <span className={`text-xs ${counterColorClass}`}>
                {value.length}/{maxLength}
              </span>

              <button
                type="button"
                onClick={() => void submitMessage()}
                disabled={!canSend}
                className="inline-flex h-9 w-9 items-center justify-center rounded-xl bg-[#10A37F] text-[#0a241d] transition hover:brightness-110 disabled:cursor-not-allowed disabled:opacity-40"
                aria-label="Send message"
              >
                <SendHorizontal className="h-4 w-4" />
              </button>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}
