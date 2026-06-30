import { motion } from "framer-motion";

const dotTransition = {
  duration: 0.7,
  repeat: Infinity,
  repeatType: "reverse" as const,
  ease: "easeInOut",
};

const dotClassName = "h-2 w-2 rounded-full bg-[#10A37F]";

export function TypingIndicator() {
  return (
    <div className="flex w-full items-start justify-start px-3 py-2 sm:px-6">
      <div className="max-w-[80%] rounded-2xl rounded-bl-md bg-[#2F2F2F] px-4 py-3 shadow-sm ring-1 ring-white/10">
        <div className="mb-1 text-xs font-medium tracking-wide text-zinc-400">Assistant</div>

        <div className="flex items-center gap-1.5" aria-live="polite" aria-label="Assistant is typing">
          <motion.span
            className={dotClassName}
            animate={{ opacity: [0.35, 1], y: [0, -2] }}
            transition={{ ...dotTransition, delay: 0 }}
          />
          <motion.span
            className={dotClassName}
            animate={{ opacity: [0.35, 1], y: [0, -2] }}
            transition={{ ...dotTransition, delay: 0.15 }}
          />
          <motion.span
            className={dotClassName}
            animate={{ opacity: [0.35, 1], y: [0, -2] }}
            transition={{ ...dotTransition, delay: 0.3 }}
          />
        </div>
      </div>
    </div>
  );
}
