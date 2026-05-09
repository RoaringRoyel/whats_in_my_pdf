import { Source } from "@/services/api";
import { FileText } from "lucide-react";

export default function SourceCard({ source }: { source: Source }) {
  return (
    <div className="bg-gray-900 border border-gray-700 rounded-lg px-3 py-2 text-xs text-gray-400 flex gap-2">
      <FileText size={14} className="text-indigo-400 mt-0.5 shrink-0" />
      <div>
        <span className="text-indigo-400 font-medium">{source.document}</span>
        <p className="mt-0.5 text-gray-500 line-clamp-2">{source.chunk}</p>
      </div>
    </div>
  );
}