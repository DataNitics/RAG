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
│   └── processed/
│       └── chunks.jsonl            # Searchable JSONL chunks with metadata
├── docs/                           # Initial starter notes for RAG basics
│   ├── 01_rag_overview.txt
│   ├── 02_chunking_basics.txt
│   └── 03_retrieval_and_citations.txt
├── scripts/
│   ├── extract_text.py             # Extract & clean PDF/TXT/MD into data/processed_text
│   └── chunk_documents.py          # Split cleaned text into data/processed/chunks.jsonl
├── questions.md
└── README.md
```

> **Privacy note:** Do not commit private college notices, Aadhaar numbers, phone numbers, or internal company documents. All files in `data/raw/` are fictional sample documents safe for public sharing.

## Run Extraction & Chunking

```powershell
# Optional, only needed if you add .pdf files to data/raw:
# pip install pypdf

python document-qa-app/scripts/extract_text.py
python document-qa-app/scripts/chunk_documents.py
```

## Chunk Format (JSONL)

Each line in `data/processed/chunks.jsonl` stores one topic-focused chunk with citation metadata:

```json
{"chunk_id": "placement_rules_sample__p01__c01", "source": "placement_rules_sample.md", "page": 1, "section": "Eligibility", "text": "..."}
```

## Progress Checklist

### Folder Layout & Extraction
- [x] Create `data/raw` for original PDF, TXT, and Markdown files.
- [x] Create `data/processed_text` for cleaned extracted text and `data/processed` for JSONL chunks.
- [x] Use short file names without spaces (`placement_rules_sample.md`, `hostel_faq_sample.txt`, `club_handbook_sample.txt`).
- [x] Run extraction script and verify headings, lists, and `₹` values survived.
- [x] Create 9 section-based JSONL chunks (`source`, `page`, `section`, `text`) in `data/processed/chunks.jsonl`.

### Basic RAG Flow
- [x] Collect a few documents the app should answer from.
- [x] Split each document into small text chunks.
- [ ] Search for chunks related to the user question.
- [ ] Put the best chunks into the model prompt as evidence.
- [ ] Return an answer with citations to the chunks used.
