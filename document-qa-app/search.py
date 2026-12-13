"""Search the local Chroma vector index and build citation-ready grounded prompts."""

import argparse
from pathlib import Path
import chromadb
from chromadb.utils import embedding_functions

from citations import verify_citations

ROOT = Path(__file__).resolve().parent
DB_DIR = ROOT / "chroma_db"
COLLECTION = "doc_chunks"
MODEL_NAME = "all-MiniLM-L6-v2"


def retrieve_chunks(question: str, n_results: int = 4) -> list[dict]:
    """Query the local Chroma index and return structured chunk records."""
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

    retrieved: list[dict] = []
    for doc_id, doc, meta, dist in zip(
        results["ids"][0],
        results["documents"][0],
        results["metadatas"][0],
        results["distances"][0],
    ):
        chunk_id = meta.get("chunk_id") or doc_id
        retrieved.append(
            {
                "id": chunk_id,
                "text": doc,
                "metadata": {
                    "source": meta.get("source", "unknown file"),
                    "page": meta.get("page", "unknown page"),
                    "section": meta.get("section", ""),
                    "chunk_id": chunk_id,
                },
                "distance": dist,
            }
        )
    return retrieved


def build_prompt(question: str, retrieved_chunks: list[dict]) -> str:
    """Format retrieved chunks into a grounded prompt requiring inline citations."""
    evidence_blocks: list[str] = []

    for i, chunk in enumerate(retrieved_chunks, start=1):
        meta = chunk.get("metadata", {})
        chunk_id = chunk.get("id") or meta.get("chunk_id", f"S{i}")
        file_name = meta.get("source") or meta.get("file") or "unknown file"
        page = meta.get("page", "unknown page")
        section = meta.get("section", "")
        text = chunk["text"].strip()

        header = f"{i}. id: {chunk_id}, source: {file_name}, page: {page}"
        if section:
            header += f", section: {section}"

        evidence_blocks.append(f"{header}\nText: {text}")

    evidence = "\n\n".join(evidence_blocks) if evidence_blocks else "(No evidence retrieved.)"

    return f"""You are a document question-answering assistant.
Answer the user's question using only the evidence below.
If the evidence does not contain the answer, say: "I could not find this in the provided documents."
Do not use outside knowledge or invent citations.
For every factual claim, add a citation using ONLY the exact ids from the evidence in this format: [source: id, page N].
Keep the answer short and specific.

Evidence:
{evidence}

Question:
{question}

Answer:""".strip()


def print_results(question: str, retrieved_chunks: list[dict]) -> None:
    print(f"Question: {question}")
    for rank, chunk in enumerate(retrieved_chunks, start=1):
        meta = chunk["metadata"]
        print(f"\nResult {rank} | distance={chunk['distance']:.4f}")
        print(
            f"ID: {chunk['id']} | Source: {meta['source']} | page {meta['page']} "
            f"| section: {meta['section']}"
        )
        print(chunk["text"][:700])


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Search Chroma index and optionally print a grounded prompt."
    )
    parser.add_argument("question", nargs="*", help="Question to search for.")
    parser.add_argument(
        "--top-k",
        type=int,
        default=4,
        help="Number of chunks to retrieve (default: 4).",
    )
    parser.add_argument(
        "--show-prompt",
        action="store_true",
        help="Print the full grounded prompt with citation rules.",
    )
    parser.add_argument(
        "--verify-answer",
        type=str,
        default=None,
        help="Verify that all [source: id, page N] citations in the answer were retrieved.",
    )
    args = parser.parse_args()

    default_questions = [
        "What is the refund policy for late cancellation?",
        "What are the mess timings and semester advance fee?",
        "Who is eligible for a dream offer in campus placement?",
    ]
    questions = [" ".join(args.question)] if args.question else default_questions

    for idx, q in enumerate(questions):
        if idx > 0:
            print("\n" + "=" * 70 + "\n")
        chunks = retrieve_chunks(q, n_results=args.top_k)
        if args.show_prompt:
            print(build_prompt(q, chunks))
        else:
            print_results(q, chunks)

        if args.verify_answer:
            retrieved_ids = {c["id"] for c in chunks}
            ok, cited, missing = verify_citations(args.verify_answer, retrieved_ids)
            status = "PASS" if ok else f"FAIL (missing: {sorted(missing)})"
            print(f"\nCitation check: {status} | cited={sorted(cited)}")


if __name__ == "__main__":
    main()
