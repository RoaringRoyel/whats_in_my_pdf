import ChatWindow from "@/components/ChatWindow";
import Link from "next/link";

export default function ChatPage() {
  return (
    <div className="flex flex-col h-screen">
      <header className="h-16 flex items-center px-6 border-b border-gray-800 justify-between">
        <Link href="/" className="text-indigo-400 font-bold text-lg">🧠 KnowledgeAI</Link>
        <Link href="/upload" className="text-sm text-gray-400 hover:text-white transition">
          Upload Docs
        </Link>
      </header>
      <ChatWindow />
    </div>
  );
}