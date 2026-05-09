"use client";
import { useState } from "react";
import { Send } from "lucide-react";

interface Props {
  onSend: (msg: string) => void;
  loading: boolean;
}

export default function ChatInput({ onSend, loading }: Props) {
  const [value, setValue] = useState("");

  const handleSubmit = () => {
    if (!value.trim() || loading) return;
    onSend(value.trim());
    setValue("");
  };

  return (
    <div className="flex gap-2 p-4 border-t border-gray-800 bg-gray-950">
      <input
        className="flex-1 bg-gray-800 text-gray-100 rounded-xl px-4 py-3 text-sm outline-none focus:ring-2 focus:ring-indigo-500 placeholder-gray-500"
        placeholder="Ask a question about your documents..."
        value={value}
        onChange={(e) => setValue(e.target.value)}
        onKeyDown={(e) => e.key === "Enter" && handleSubmit()}
        disabled={loading}
      />
      <button
        onClick={handleSubmit}
        disabled={loading || !value.trim()}
        className="bg-indigo-600 hover:bg-indigo-500 disabled:opacity-40 px-4 rounded-xl transition"
      >
        <Send size={18} />
      </button>
    </div>
  );
}