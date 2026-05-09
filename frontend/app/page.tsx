import Link from "next/link";

export default function Home() {
  return (
    <main className="flex flex-col items-center justify-center min-h-screen gap-8 p-8">
      <div className="text-center">
        <h1 className="text-5xl font-bold text-indigo-400 mb-4">AI Knowledge Assistant</h1>
        <p className="text-gray-400 text-lg max-w-xl">
          Upload your documents and ask questions. Get grounded answers with source citations.
        </p>
      </div>
      <div className="flex gap-4">
        <Link
          href="/chat"
          className="px-6 py-3 bg-indigo-600 hover:bg-indigo-500 rounded-xl font-semibold transition"
        >
          Start Chatting
        </Link>
        <Link
          href="/upload"
          className="px-6 py-3 bg-gray-700 hover:bg-gray-600 rounded-xl font-semibold transition"
        >
          Upload Documents
        </Link>
      </div>
    </main>
  );
}