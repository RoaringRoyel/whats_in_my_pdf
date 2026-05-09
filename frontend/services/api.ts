import axios from "axios";

const API = axios.create({
  baseURL: process.env.NEXT_PUBLIC_API_URL,
});

export interface Source {
  document: string;
  chunk: string;
}

export interface ChatResponse {
  answer: string;
  sources: Source[];
}

export interface Document {
  id: number;
  filename: string;
  created_at: string;
}

export const sendMessage = async (question: string): Promise<ChatResponse> => {
  const { data } = await API.post("/chat/", { question });
  return data;
};

export const uploadDocument = async (file: File): Promise<Document> => {
  const form = new FormData();
  form.append("file", file);
  const { data } = await API.post("/documents/upload", form, {
    headers: { "Content-Type": "multipart/form-data" },
  });
  return data;
};

export const getDocuments = async (): Promise<Document[]> => {
  const { data } = await API.get("/documents/");
  return data;
};

export const deleteDocument = async (id: number): Promise<void> => {
  await API.delete(`/documents/${id}`);
};