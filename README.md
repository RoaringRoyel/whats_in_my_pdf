# 🗂️ Drill My PDF — RAG AI Chatbot

Drill My PDF is a full-stack AI-powered PDF question-answering application. Upload any PDF and ask questions about its content. The system uses **Retrieval-Augmented Generation (RAG)** to find relevant document chunks and generate accurate, grounded answers with source citations.

---

## ✨ Features

- 📄 PDF upload, extraction, and indexing
- 🔍 Semantic search via vector embeddings
- 🧠 Context-aware answers using an LLM (OpenRouter)
- 📎 Source snippets shown alongside each answer
- 🗃️ ChromaDB vector storage (local, persistent)
- 💬 Conversation memory with Redis (session-based)
- 📝 Automatic conversation summarization
- 🗄️ SQLite chat logging
- 📋 Document listing and deletion
- 🐳 Docker-based Redis setup
- 📊 Loguru structured logging

---

## 🏗️ Architecture

```
User
 ↓
Next.js Frontend
 ↓
FastAPI Backend
 ↓
PDF Text Extraction (PyMuPDF)
 ↓
Text Chunking (LangChain)
 ↓
Embedding Generation (SentenceTransformer)
 ↓
ChromaDB Vector Store
 ↓
Retriever → Top-K Relevant Chunks
 ↓
OpenRouter LLM
 ↓
Answer + Source Snippets
 ↑
Redis (Conversation Memory)
```

---

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| **Frontend** | Next.js, React, TypeScript, Tailwind CSS |
| **Backend** | Python, FastAPI, SQLAlchemy, SQLite |
| **PDF Processing** | PyMuPDF, LangChain Text Splitter |
| **Embeddings** | SentenceTransformer (`all-MiniLM-L6-v2`) |
| **Vector DB** | ChromaDB |
| **LLM** | OpenRouter API |
| **Memory** | Redis |
| **Logging** | Loguru |
| **DevOps** | Docker, Uvicorn |

---

## 📁 Project Structure

```
backend/
├── app/
│   ├── main.py                  # FastAPI app entrypoint
│   ├── api/
│   │   ├── documents.py         # Upload / list / delete documents
│   │   └── chat.py              # Chat endpoint
│   ├── rag/
│   │   ├── embedder.py          # PDF extraction + embedding storage
│   │   ├── retriever.py         # Chunk retrieval from ChromaDB
│   │   └── generator.py         # LLM answer generation
│   ├── memory/
│   │   └── redis_memory.py      # Session memory + summarization
│   └── db/
│       └── database.py          # SQLite models
├── requirements.txt
└── .env

frontend/
├── pages/
│   ├── index.tsx                # Home page
│   ├── upload.tsx               # Upload page
│   └── chat.tsx                 # Chat page
├── components/
│   ├── PdfUpload.tsx            # PDF upload component
│   ├── ChatInterface.tsx        # Chat UI
│   └── SourceDisplay.tsx        # Source snippets
└── .env.local
```

---

## ⚙️ How It Works

1. User uploads a PDF via the frontend.
2. Backend extracts text using **PyMuPDF**.
3. Text is split into chunks using **LangChain**.
4. Each chunk is converted to a vector embedding via **SentenceTransformer**.
5. Chunks and embeddings are stored in **ChromaDB**.
6. User asks a question; it is converted to an embedding.
7. The most relevant chunks are retrieved from ChromaDB.
8. Chunks + conversation summary are sent to the **LLM via OpenRouter**.
9. LLM returns a grounded answer (no hallucination outside context).
10. Frontend displays the answer with source snippets.

---

## 🚀 Setup

### Prerequisites

- Python 3.11
- Node.js
- Docker

---

### Backend

```bash
# Navigate to the backend folder
cd backend

# Create and activate virtual environment
py -3.11 -m venv ragEnv2
.\ragEnv2\Scripts\activate   # Windows

# Install dependencies
pip install -r requirements.txt

# Create .env file
```

`.env` contents:

```env
OPENROUTER_API_KEY=your_openrouter_api_key
OPENROUTER_MODEL=your_model_name
DATABASE_URL=sqlite:///./app.db
CHROMA_DIR=./chroma_db
REDIS_URL=redis://localhost:16379/0
```

```bash
# Start Redis with Docker
docker run -d --name redis-rag -p 16379:6379 redis

# Run the backend
uvicorn app.main:app --reload
```

Backend runs at: `http://127.0.0.1:8000`

---

### Frontend

```bash
# Navigate to the frontend folder
cd frontend

# Install dependencies
npm install

# Create .env.local file
```

`.env.local` contents:

```env
NEXT_PUBLIC_API_URL=http://127.0.0.1:8000
```

```bash
# Run the frontend
npm run dev
```

Frontend runs at: `http://localhost:3000`

---

## 📡 API Reference

### Documents

| Method | Endpoint | Description |
|---|---|---|
| `POST` | `/documents/upload` | Upload a PDF |
| `GET` | `/documents/` | List all documents |
| `DELETE` | `/documents/{document_id}` | Delete a document |

### Chat

| Method | Endpoint | Description |
|---|---|---|
| `POST` | `/chat/` | Ask a question |

**Request:**
```json
{
  "question": "What is BRAC?",
  "session_id": "default"
}
```

**Response:**
```json
{
  "answer": "BRAC is one of the world's largest non-governmental development organizations.",
  "sources": [
    {
      "document": "BRAC_History.pdf",
      "chunk": "BRAC is one of the world's largest..."
    }
  ]
}
```

---

## 🧠 Conversation Memory

Redis stores session-based conversation memory — recent messages and a rolling summary — so the chatbot can remember context across turns.

**Example:**

```
User:       My name is Minhazul Islam Royel.
Assistant:  Noted.

User:       What is my name?
Assistant:  Your name is Minhazul Islam Royel.
```

---

## 📋 LLM Behavior

The LLM is instructed to:

- Answer **only** from the provided PDF context.
- **Never hallucinate** beyond the retrieved chunks.
- Respond with *"Not found in the knowledge base."* if the answer isn't in the documents.

---

## 📊 Logging

Loguru is used for structured backend logging.

```
Uploaded and indexed: document.pdf
Stored 38 chunks for doc 1
Retrieved 5 chunks for query
LLM generation failed
Deleted document: doc_id 3
```

---

## ⚠️ Important Notes

- **Python 3.11** is recommended.
- **NumPy must be pinned to `1.26.4`** for ChromaDB compatibility.
- **Redis must be running** before starting the backend.
- An **OpenRouter API key** is required for answer generation.
- ChromaDB stores embeddings **locally** in the `./chroma_db` directory.

---

## 🔮 Future Improvements

- User authentication and Google login
- User-specific documents and chat history
- Admin dashboard
- Enhanced source citation
- Support for file types beyond PDF
- Full Docker Compose deployment

---

## 👤 Author

Developed by **Minhazul Islam Royel**
