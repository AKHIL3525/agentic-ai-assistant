import { lazy, Suspense, useMemo, useState } from "react";
import { Check, Copy } from "lucide-react";
import { motion } from "framer-motion";

import type { Message } from "../../types/chat";

interface MessageBubbleProps {
  message: Message;
}

const ReactMarkdown = lazy(() => import("react-markdown"));

export function MessageBubble({ message }: MessageBubbleProps) {
  const [copied, setCopied] = useState(false);

  const isUser = message.role === "user";

  const wrapperClass = useMemo(
    () =>
      isUser
        ? "flex w-full justify-end px-3 py-2 sm:px-6"
        : "flex w-full justify-start px-3 py-2 sm:px-6",
    [isUser],
  );

  const bubbleClass = useMemo(
    () =>
      isUser
        ? "max-w-[85%] rounded-2xl rounded-br-md bg-[#10A37F] px-4 py-3 text-[#062118] shadow-sm sm:max-w-[78%]"
        : "max-w-[85%] rounded-2xl rounded-bl-md bg-[#2F2F2F] px-4 py-3 text-zinc-100 shadow-sm ring-1 ring-white/10 sm:max-w-[78%]",
    [isUser],
  );

  async function handleCopy() {
    if (isUser) {
      return;
    }

    try {
      await navigator.clipboard.writeText(message.content);
      setCopied(true);
      window.setTimeout(() => setCopied(false), 1400);
    } catch {
      setCopied(false);
    }
  }

  return (
    <motion.div
      className={wrapperClass}
      initial={{ opacity: 0, y: 10 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ duration: 0.2, ease: "easeOut" }}
    >
      <article className={bubbleClass}>
        <header className="mb-2 flex items-center justify-between gap-2">
          <span className="text-[11px] font-semibold uppercase tracking-wider text-zinc-300/90">
            {isUser ? "You" : "Assistant"}
          </span>

          {!isUser && (
            <button
              type="button"
              onClick={() => void handleCopy()}
              className="inline-flex items-center gap-1 rounded-md px-2 py-1 text-xs text-zinc-300 transition hover:bg-white/10 hover:text-zinc-100"
              aria-label="Copy response"
            >
              {copied ? (
                <>
                  <Check className="h-3.5 w-3.5" />
                  Copied
                </>
              ) : (
                <>
                  <Copy className="h-3.5 w-3.5" />
                  Copy
                </>
              )}
            </button>
          )}
        </header>

        {isUser ? (
          <p className="whitespace-pre-wrap text-sm leading-6">{message.content}</p>
        ) : (
          <div className="prose prose-invert prose-sm max-w-none prose-headings:mb-2 prose-headings:mt-5 prose-p:my-2 prose-a:text-[#10A37F] prose-strong:text-zinc-100 prose-code:rounded prose-code:bg-black/30 prose-code:px-1 prose-code:py-0.5 prose-pre:overflow-x-auto prose-pre:rounded-xl prose-pre:border prose-pre:border-white/10 prose-pre:bg-[#1f1f1f] prose-li:my-1 prose-table:block prose-table:w-full prose-table:overflow-x-auto prose-th:border prose-th:border-white/15 prose-th:bg-black/20 prose-th:px-3 prose-th:py-2 prose-td:border prose-td:border-white/10 prose-td:px-3 prose-td:py-2">
            <Suspense
              fallback={<p className="whitespace-pre-wrap text-sm leading-6">{message.content}</p>}
            >
              <ReactMarkdown>{message.content}</ReactMarkdown>
            </Suspense>
          </div>
        )}
      </article>
    </motion.div>
  );
}
