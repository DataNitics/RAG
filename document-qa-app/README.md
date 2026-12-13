# Document QA RAG App

Ask questions from the sample documents and get grounded answers with source citations.

> This project will answer only from retrieved document evidence.

## Features

- Loads safe, public sample documents from `data/raw/` (`.txt`, `.md`, and `.pdf`)
- Extracts text, splits into topic-based JSONL chunks, and stores citation metadata (`chunk_id`, `source`, `page`, `section`)
- Indexes chunks locally with **Chroma** + **Sentence Transformers** (`all-MiniLM-L6-v2`) — no paid API required
- Builds grounded prompts enforcing inline `[source: id, page N]` citations and an abstention fallback
- Verifies that every cited ID exists in the retrieved chunks (`citations.py`)
- Includes a 7-question grounding evaluation with honest pass/fail notes

## Repository Layout

```text
document-qa-app/
├── README.md
├── LICENSE                         # MIT License
├── requirements.txt
├── .env.example                    # Optional LLM API key template
├── .gitignore                      # Ignores .venv/, chroma_db/, .env
├── ingest.py                       # One-step extract -> chunk -> index
├── app.py                          # CLI QA app (retrieve, cite, verify)
├── search.py                       # Vector search + grounded prompt builder
├── citations.py                    # Inline citation extractor & verifier
├── index_chunks.py                 # Build Chroma index from data/chunks.jsonl
├── evaluate_grounding.py           # Runs eval_questions.json -> grounding_eval.json
├── eval_questions.json             # 6 answerable + 1 unanswerable question
├── grounding_eval.json             # Machine-readable graded evaluation results
├── data/
│   ├── raw/                        # Safe fictional sample docs (no private data)
│   │   ├── club_handbook_sample.txt
│   │   ├── hostel_faq_sample.txt
│   │   └── placement_rules_sample.md
│   ├── processed_text/             # Cleaned extracted text
│   ├── processed/chunks.jsonl      # Copy of JSONL chunks
│   └── chunks.jsonl                # 12 searchable chunks with metadata
├── examples/
│   └── cited_answers.txt           # Example questions & verified cited answers
├── eval/
│   ├── retrieval_notes.md          # Top-3 retrieval inspection notes
│   └── grounding_eval.md           # Human-readable eval report & next fixes
├── scripts/
│   ├── extract_text.py
│   └── chunk_documents.py
└── docs/                           # Starter RAG notes
```

## Setup (Fresh Clone)

**Requirements:** Python **3.12+** (tested on Python 3.12.7).

1. Navigate into the app folder:
   ```powershell
   cd document-qa-app
   ```
2. Create and activate a virtual environment:
   ```powershell
   python -m venv .venv
   .venv\Scripts\Activate.ps1
   ```
   *(macOS/Linux: `source .venv/bin/activate`)*
3. Install dependencies:
   ```powershell
   pip install -r requirements.txt
   ```
4. *(Optional)* Copy `.env.example` to `.env` if you connect an external LLM provider:
   ```powershell
   Copy-Item .env.example .env
   ```
   No API key is required for the default local mode.
5. Run ingestion (extract → chunk → index into `chroma_db/`):
   ```powershell
   python ingest.py
   ```
   *Note: First run downloads `all-MiniLM-L6-v2` from Hugging Face. If you hit a `xet` CAS error on Windows, set `$env:HF_HUB_DISABLE_XET='1'` before running.*
6. Ask a question:
   ```powershell
   python app.py "What is the refund policy for late cancellation of a paid club event?"
   ```
   Or run `python app.py` with no arguments for interactive mode.

## Try These Questions

- `What is the refund policy for late cancellation of a paid club event?`
- `What is the semester mess advance fee and daily dinner timing?`
- `When can a student apply for a dream offer after accepting a placement offer?`
- `What is the monthly parking fee for electric scooters on campus?` *(unanswerable — see known limitation below)*

## Additional Commands

```powershell
# Inspect raw retrieval results
python search.py

# Print the full grounded prompt sent to an LLM
python search.py --show-prompt "What is the refund policy for late cancellation?"

# Self-test the citation verifier
python citations.py

# Re-run the grounding evaluation (writes grounding_eval.json)
python evaluate_grounding.py
```

## Grounding Evaluation

See [eval/grounding_eval.md](eval/grounding_eval.md) for the full table, cited text, and failure analysis (**6 pass / 1 fail**).

- **What works:** Direct policy questions (fees, timings, eligibility, rules) retrieved the exact right chunk at Rank 1 (`0.1669`–`0.3336` distance).
- **What fails:** The unanswerable parking-fee question (`q7`) slipped under the loose `MAX_DISTANCE_THRESHOLD = 0.85` at distance `0.6093`, matching an unrelated chunk containing the word `"fee"`.
- **Next fixes:** Tighten the distance threshold to `~0.45–0.50`, wire `build_prompt()` to an LLM for synthesis/refusal, and add multi-chunk evaluation questions.

## Example Cited Answers

See [examples/cited_answers.txt](examples/cited_answers.txt) for verified questions and answers with inline `[source: id, page N]` citations.

## Privacy & License

- All files in `data/raw/` are fictional, public-safe sample documents. Do not commit private notices, Aadhaar numbers, marksheets, phone numbers, or API keys.
- Released under the [MIT License](LICENSE).
