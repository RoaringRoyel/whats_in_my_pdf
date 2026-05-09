"use client";
import { useEffect, useState } from "react";
import { getDocuments, deleteDocument, Document } from "@/services/api";
import { FileText, Trash2 } from "lucide-react";

export default function DocumentList({ refresh }: { refresh: number }) {
  const [docs, setDocs] = useState<Document[]>([]);

  const load = async () => {
    try {
      const data = await getDocuments();
      setDocs(data);
    } catch {}
  };

  useEffect(() => { load(); }, [refresh]);

  const handleDelete = async (id: number) => {
    await deleteDocument(id);
    load();
  };

  if (docs.length === 0) {
    return <p className="text-gray-600 text-sm text-center mt-4">No documents uploaded yet.</p>;
  }

  return (
    <div className="flex flex-col gap-2 mt-4">
      {docs.map((doc) => (
        <div key={doc.id} className="flex items-center justify-between bg-gray-800 rounded-xl px-4 py-3">
          <div className="flex items-center gap-3">
            <FileText size={16} className="text-indigo-400" />
            <div>
              <p className="text-sm text-gray-200">{doc.filename}</p>
              <p className="text-xs text-gray-500">{new Date(doc.created_at).toLocaleDateString()}</p>
            </div>
          </div>
          <button
            onClick={() => handleDelete(doc.id)}
            className="text-gray-500 hover:text-red-400 transition"
          >
            <Trash2 size={16} />
          </button>
        </div>
      ))}
    </div>
  );
}