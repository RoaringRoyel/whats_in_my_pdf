from app.rag.embedder import model, collection
from loguru import logger

def retrieve(query: str, n_results: int = 5):
    query_embedding = model.encode([query]).tolist()
    results = collection.query(
        query_embeddings=query_embedding,
        n_results=n_results,
    )
    chunks = results["documents"][0] if results["documents"] else []
    metadatas = results["metadatas"][0] if results["metadatas"] else []
    logger.info(f"Retrieved {len(chunks)} chunks for query: {query[:60]}")
    return chunks, metadatas