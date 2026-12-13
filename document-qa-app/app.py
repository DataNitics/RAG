"""Minimal local QA app wrapper for retrieval, grounded prompt building, and citation checks.

Uses the local Chroma index directly without paid LLM APIs.
When you wire up Gemini/OpenAI later, replace the extractive answer block below
with a call using `prompt = build_prompt(question, retrieved)`.
"""

from citations import verify_citations
from search import build_prompt, retrieve_chunks

FALLBACK_ANSWER = "I could not find this in the provided documents."
MAX_DISTANCE_THRESHOLD = 0.85


def answer_question(question: str, top_k: int = 4) -> dict:
    """Retrieve top chunks, apply a simple relevance gate, and return answer + citations."""
    retrieved = retrieve_chunks(question, n_results=top_k)
    prompt = build_prompt(question, retrieved)

    citations = [
        {
            "id": c["id"],
            "source": c["metadata"]["source"],
            "page": c["metadata"]["page"],
            "section": c["metadata"]["section"],
            "distance": round(c["distance"], 4),
            "text": c["text"],
        }
        for c in retrieved
    ]

    if not retrieved or retrieved[0]["distance"] > MAX_DISTANCE_THRESHOLD:
        return {
            "answer": FALLBACK_ANSWER,
            "citations": [],
            "retrieved_count": len(retrieved),
            "citation_check_ok": True,
            "prompt": prompt,
        }

    top = retrieved[0]
    answer = (
        f"{top['text'].strip()} "
        f"[source: {top['id']}, page {top['metadata']['page']}]"
    )

    retrieved_ids = {c["id"] for c in retrieved}
    ok, _, missing = verify_citations(answer, retrieved_ids)
    if not ok:
        raise ValueError(f"Answer cites sources not retrieved: {missing}")

    return {
        "answer": answer,
        "citations": citations[:1],
        "all_retrieved_top_distance": round(top["distance"], 4),
        "citation_check_ok": ok,
        "prompt": prompt,
    }


def main() -> None:
    import sys

    if len(sys.argv) > 1:
        question = " ".join(sys.argv[1:])
        result = answer_question(question)
        print(f"\nQ: {question}\n")
        print(f"A: {result['answer']}\n")
        if result["citations"]:
            c = result["citations"][0]
            print(f"Source: {c['source']} | Page {c['page']} | Section: {c['section']} | Distance: {c['distance']}")
        return

    print("Document QA RAG App (type 'exit' to quit)\n")
    while True:
        try:
            question = input("Ask a question: ").strip()
        except (EOFError, KeyboardInterrupt):
            break
        if not question or question.lower() in {"exit", "quit"}:
            break
        result = answer_question(question)
        print(f"\nAnswer:\n{result['answer']}\n")
        if result["citations"]:
            c = result["citations"][0]
            print(f"Source: {c['source']} | Page {c['page']} | Section: {c['section']} | Distance: {c['distance']}\n")


if __name__ == "__main__":
    main()
