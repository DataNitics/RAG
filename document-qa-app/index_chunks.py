"""Index chunks from data/chunks.jsonl into a local persistent Chroma vector store."""

import json
from pathlib import Path
import chromadb
from chromadb.utils import embedding_functions

ROOT = Path(__file__).resolve().parent
CHUNKS_FILE = ROOT / "data" / "chunks.jsonl"
DB_DIR = ROOT / "chroma_db"
COLLECTION = "doc_chunks"
MODEL_NAME = "all-MiniLM-L6-v2"


def main() -> None:
    if not CHUNKS_FILE.exists():
        raise FileNotFoundError(
            f"{CHUNKS_FILE} not found. Run scripts/extract_text.py and scripts/chunk_documents.py first."
        )

    embedding_fn = embedding_functions.SentenceTransformerEmbeddingFunction(
        model_name=MODEL_NAME
    )

    client = chromadb.PersistentClient(path=str(DB_DIR))
    collection = client.get_or_create_collection(
        name=COLLECTION,
        embedding_function=embedding_fn,
    )

    ids: list[str] = []
    documents: list[str] = []
    metadatas: list[dict] = []

    with CHUNKS_FILE.open("r", encoding="utf-8") as f:
        for i, line in enumerate(f):
            line = line.strip()
            if not line:
                continue
            item = json.loads(line)
            chunk_id = item.get("chunk_id") or item.get("id") or f"chunk-{i}"
            ids.append(chunk_id)
            documents.append(item["text"])
            metadatas.append(
                {
                    "source": item.get("source", "unknown"),
                    "page": str(item.get("page", "")),
                    "section": item.get("section", ""),
                    "chunk_id": chunk_id,
                }
            )

    # Use upsert so re-running this script updates existing chunks cleanly
    collection.upsert(ids=ids, documents=documents, metadatas=metadatas)
    print(f"Indexed {len(ids)} chunks into {DB_DIR}")


if __name__ == "__main__":
    main()
