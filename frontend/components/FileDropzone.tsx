"use client";
import { useCallback, useState } from "react";
import { useDropzone } from "react-dropzone";
import { uploadDocument } from "@/services/api";
import { Upload, CheckCircle, XCircle } from "lucide-react";

export default function FileDropzone({ onSuccess }: { onSuccess: () => void }) {
  const [status, setStatus] = useState<"idle" | "uploading" | "success" | "error">("idle");
  const [msg, setMsg] = useState("");

  const onDrop = useCallback(async (accepted: File[]) => {
    const file = accepted[0];
    if (!file) return;
    setStatus("uploading");
    setMsg(`Uploading ${file.name}...`);
    try {
      await uploadDocument(file);
      setStatus("success");
      setMsg(`${file.name} uploaded and indexed!`);
      onSuccess();
    } catch (e: any) {
      setStatus("error");
      setMsg(e?.response?.data?.detail || "Upload failed.");
    }
  }, [onSuccess]);

  const { getRootProps, getInputProps, isDragActive } = useDropzone({
    onDrop,
    accept: { "application/pdf": [".pdf"] },
    maxFiles: 1,
  });

  return (
    <div
      {...getRootProps()}
      className={`border-2 border-dashed rounded-2xl p-12 text-center cursor-pointer transition
        ${isDragActive ? "border-indigo-400 bg-indigo-950" : "border-gray-700 hover:border-indigo-600"}`}
    >
      <input {...getInputProps()} />
      <Upload className="mx-auto mb-4 text-indigo-400" size={40} />
      <p className="text-gray-400 text-sm">
        {isDragActive ? "Drop your PDF here..." : "Drag & drop a PDF, or click to select"}
      </p>
      {msg && (
        <div className={`mt-4 flex items-center justify-center gap-2 text-sm
          ${status === "success" ? "text-green-400" : status === "error" ? "text-red-400" : "text-gray-400"}`}>
          {status === "success" && <CheckCircle size={16} />}
          {status === "error" && <XCircle size={16} />}
          {msg}
        </div>
      )}
    </div>
  );
}