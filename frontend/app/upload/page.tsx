"use client";
import { useState } from "react";
import FileDropzone from "@/components/FileDropzone";
import DocumentList from "@/components/DocumentList";
import Link from "next/link";

export default function UploadPage() {
  const [refresh, setRefresh] = useState(0);

  return (
    <div className="max-w-2xl mx-auto p-6">
      <div className="flex items-center justify-between mb-8">
        <Link href="/" className="text-indigo-400 font-bold text-lg">🧠 KnowledgeAI</Link>
        <Link href="/chat" className="text-sm text-gray-400 hover:text-white transition">
          Go to Chat
        </Link>
      </div>
      <h1 className="text-2xl font-bold mb-6 text-gray-100">Upload Documents</h1>
      <FileDropzone onSuccess={() => setRefresh((r) => r + 1)} />
      <h2 className="text-lg font-semibold mt-8 mb-2 text-gray-300">Indexed Documents</h2>
      <DocumentList refresh={refresh} />
    </div>
  );
}