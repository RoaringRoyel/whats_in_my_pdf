from sentence_transformers import SentenceTransformer
from langchain_text_splitters import RecursiveCharacterTextSplitter
import chromadb
import fitz  # PyMuPDF
import os
from app.core.config import settings
from loguru import logger

model = SentenceTransformer("all-MiniLM-L6-v2")
chroma_client = chromadb.PersistentClient(path=settings.CHROMA_DIR)
collection = chroma_client.get_or_create_collection("knowledge_base")

splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=100
)

def extract_text(file_path: str) -> str:
    doc = fitz.open(file_path)
    text = ""

    for page in doc:
        text += page.get_text() + "\n"

    logger.info(f"Extracted {len(text)} chars from {file_path}")
    return text

def embed_and_store(file_path: str, doc_id: int, filename: str):
    text = extract_text(file_path)
    chunks = splitter.split_text(text)
    embeddings = model.encode(chunks).tolist()

    ids = [f"doc{doc_id}_chunk{i}" for i in range(len(chunks))]
    metadatas = [{"document": filename, "doc_id": str(doc_id)} for _ in chunks]

    collection.add(
        documents=chunks,
        embeddings=embeddings,
        ids=ids,
        metadatas=metadatas,
    )
    logger.info(f"Stored {len(chunks)} chunks for doc {doc_id}")

def delete_document_chunks(doc_id: int):
    results = collection.get(where={"doc_id": str(doc_id)})
    if results["ids"]:
        collection.delete(ids=results["ids"])
        logger.info(f"Deleted chunks for doc {doc_id}")