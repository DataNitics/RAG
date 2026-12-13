# Document QA App

This project will answer only from retrieved document evidence.

## Structure

```text
document-qa-app/
├── data/
│   ├── raw/                        # Original public/sample PDF, TXT, and MD files
│   │   ├── club_handbook_sample.txt
│   │   ├── hostel_faq_sample.txt
│   │   └── placement_rules_sample.md
│   ├── processed_text/             # Cleaned extracted text outputs
│   ├── processed/
│   │   └── chunks.jsonl            # Copy of JSONL chunks
│   └── chunks.jsonl                # 12 searchable JSONL chunks used by index_chunks.py
├── eval/
│   └── retrieval_notes.md          # Sample queries & top-3 retrieved chunks
├── examples/
│   └── cited_answers.txt           # Sample questions with verified inline citations
├── scripts/
│   ├── extract_text.py             # Extract & clean PDF/TXT/MD into data/processed_text
│   └── chunk_documents.py          # Split cleaned text into data/chunks.jsonl
├── docs/                           # Initial starter notes for RAG basics
├── app.py                          # Minimal QA wrapper: retrieve, gate, cite, verify
├── citations.py                    # Extract & verify inline [source: id, page N] citations
├── eval_questions.json             # 7-question eval set (6 answerable + 1 unanswerable)
├── evaluate_grounding.py           # Runs eval_questions.json -> grounding_eval.json
├── grounding_eval.json             # Manual pass/fail grounding review (6 pass, 1 fail)
├── index_chunks.py                 # Build local Chroma vector store (chroma_db/)
├── search.py                       # Query chroma_db/ and build citation-ready prompts
├── requirements.txt                # Locked Python dependencies
├── .gitignore                      # Ignores .venv/, chroma_db/, __pycache__/, .env
├── questions.md
└── README.md
```

> **Privacy note:** Do not commit private college notices, Aadhaar numbers, phone numbers, or internal company documents. All files in `data/raw/` are fictional sample documents safe for public sharing.

## Setup & Run

```powershell
# 1. Create and activate a virtual environment
python -m venv document-qa-app\.venv
document-qa-app\.venv\Scripts\Activate.ps1

# 2. Install dependencies
pip install -r document-qa-app\requirements.txt

# 3. Extract text & build chunks (optional, already generated)
python document-qa-app\scripts\extract_text.py
python document-qa-app\scripts\chunk_documents.py

# 4. Build the local Chroma index (creates chroma_db/, gitignored)
python document-qa-app\index_chunks.py

# 5. Search the index
python document-qa-app\search.py
# Or print a full grounded prompt requiring [source: id, page N] citations:
python document-qa-app\search.py --show-prompt "What is the refund policy for late cancellation?"

# 6. Test the citation verifier
python document-qa-app\citations.py

# 7. Run the grounding evaluation harness
python document-qa-app\evaluate_grounding.py
```

## Chunk Format (JSONL)

Each line in `data/chunks.jsonl` stores one topic-focused chunk with citation metadata:

```json
{"chunk_id": "placement_rules_sample__p01__c01", "source": "placement_rules_sample.md", "page": 1, "section": "Eligibility", "text": "..."}
```

## Progress Checklist

### Folder Layout & Extraction
- [x] Create `data/raw` for original PDF, TXT, and Markdown files.
- [x] Create `data/processed_text` for cleaned extracted text and `data/processed` for JSONL chunks.
- [x] Run extraction script and verify headings, lists, and `₹` values survived.
- [x] Create 12 section-based JSONL chunks (`source`, `page`, `section`, `text`).

### Local Vector Index (Chroma)
- [x] Create Python virtual environment (`.venv`) and install `chromadb` + `sentence-transformers`.
- [x] Save dependencies in `requirements.txt` and ignore `chroma_db/` in `.gitignore`.
- [x] Build `index_chunks.py` and confirm `chroma_db/` is created with 12 chunks.
- [x] Run `search.py` with 3 real questions and record results in `eval/retrieval_notes.md`.

### Grounding Evaluation
- [x] Create `eval_questions.json` with 6 answerable questions + 1 unanswerable question.
- [x] Run `evaluate_grounding.py` to generate `grounding_eval.json`.
- [x] Manually grade each item `pass`/`fail` with notes (6 pass, 1 fail on `q7` showing threshold `0.85` was too loose at distance `0.6093`).
- [x] Commit `eval_questions.json` and `grounding_eval.json` to the repo.

### Basic RAG Flow
- [x] Collect a few documents the app should answer from.
- [x] Split each document into small text chunks.
- [x] Search for chunks related to the user question.
- [x] Put the best chunks into the model prompt as evidence (`build_prompt`).
- [x] Return an answer with citations to the chunks used (`citations.py`, `examples/cited_answers.txt`).
