"""Search the local Chroma vector index and print top-K retrieved chunks."""

import sys
from pathlib import Path
import chromadb
from chromadb.utils import embedding_functions

ROOT = Path(__file__).resolve().parent
DB_DIR = ROOT / "chroma_db"
COLLECTION = "doc_chunks"
MODEL_NAME = "all-MiniLM-L6-v2"


def search(question: str, n_results: int = 3) -> None:
    embedding_fn = embedding_functions.SentenceTransformerEmbeddingFunction(
        model_name=MODEL_NAME
    )
    client = chromadb.PersistentClient(path=str(DB_DIR))
    collection = client.get_collection(
        name=COLLECTION,
        embedding_function=embedding_fn,
    )

    results = collection.query(
        query_texts=[question],
        n_results=n_results,
    )

    print(f"Question: {question}")
    for rank, (doc, meta, dist) in enumerate(
        zip(
            results["documents"][0],
            results["metadatas"][0],
            results["distances"][0],
        ),
        start=1,
    ):
        print(f"\nResult {rank} | distance={dist:.4f}")
        print(
            f"Source: {meta['source']} | page {meta.get('page', '')} "
            f"| section: {meta.get('section', '')} | chunk_id: {meta.get('chunk_id', '')}"
        )
        print(doc[:700])


if __name__ == "__main__":
    default_questions = [
        "What is the refund policy for late cancellation?",
        "What are the mess timings and semester advance fee?",
        "Who is eligible for a dream offer in campus placement?",
    ]
    questions = [" ".join(sys.argv[1:])] if len(sys.argv) > 1 else default_questions
    for idx, q in enumerate(questions):
        if idx > 0:
            print("\n" + "=" * 70 + "\n")
        search(q, n_results=3)
