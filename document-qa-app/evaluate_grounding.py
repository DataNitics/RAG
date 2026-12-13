"""Run eval_questions.json through app.answer_question and write grounding_eval.json."""

import json
from pathlib import Path

from app import answer_question

ROOT = Path(__file__).resolve().parent
QUESTIONS_FILE = ROOT / "eval_questions.json"
OUT_FILE = ROOT / "grounding_eval.json"


def main() -> None:
    questions = json.loads(QUESTIONS_FILE.read_text(encoding="utf-8"))
    results = []

    for item in questions:
        output = answer_question(item["question"])
        results.append(
            {
                "id": item["id"],
                "question": item["question"],
                "answer": output["answer"],
                "citations": output["citations"],
                "expected_source": item["expected_source"],
                "expected_chunk_id": item.get("expected_chunk_id"),
                "expected_evidence": item["expected_evidence"],
                "grounded": "TODO: pass/fail",
                "notes": "TODO: explain using cited text",
            }
        )

    OUT_FILE.write_text(json.dumps(results, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Wrote {OUT_FILE.name} with {len(results)} results")


if __name__ == "__main__":
    main()
