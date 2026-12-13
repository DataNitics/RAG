# RAG Practice, Learning & Projects

A hands-on workspace for learning, experimenting with, and building **Retrieval-Augmented Generation (RAG)** systems — from foundational pipelines to production-ready architectures.

---

## What is RAG?

**Retrieval-Augmented Generation (RAG)** combines an information retrieval system with a Large Language Model (LLM). Instead of relying solely on the model's parametric memory, a RAG pipeline fetches relevant, up-to-date context from external knowledge sources and grounds the LLM's response in that evidence.

```text
Ingestion (Offline)
  Documents ──► Loader ──► Chunker ──► Embedding Model ──► Vector Store

Query (Online)
  User Query ──► Embed Query ──► Retriever (Top-K) ──► [Optional Reranker]
                                                             │
  Answer ◄── LLM ◄── Prompt (System + Context + Query) ◄─────┘
```

---

## Goals

- Understand the end-to-end mechanics of document ingestion, chunking, embeddings, retrieval, and generation.
- Build and compare progressively more capable RAG architectures.
- Practice evaluating retrieval quality and generation faithfulness.
- Keep experiments modular, reproducible, and easy to extend.

---

## Learning Roadmap

| Stage | Focus | Key Topics |
| --- | --- | --- |
| **1. Foundations** | Core pipeline | Document loading, text splitting, embeddings, cosine similarity, vector databases |
| **2. Naive RAG** | First working app | Basic Q&A over PDFs / Markdown / text files, prompt engineering with retrieved context, citations |
| **3. Advanced Retrieval** | Better recall & precision | Chunking strategies (recursive, semantic, parent-child), hybrid search (BM25 + dense), metadata filtering, reranking |
| **4. Query Optimization** | Better user queries | Query rewriting, multi-query expansion, HyDE (Hypothetical Document Embeddings), step-back prompting |
| **5. Evaluation** | Measuring quality | Recall@K, MRR, NDCG, context precision/recall, faithfulness, answer relevance |
| **6. Agentic & Multimodal RAG** | Production patterns | Corrective RAG (CRAG), Self-RAG, Graph RAG, tool-using agents, table/image ingestion, caching & guardrails |

---

## Recommended Project Structure

```text
RAG/
├── data/                   # Sample documents, PDFs, notes, datasets (gitignored if large)
├── notebooks/              # Exploration, visualization, and quick experiments
├── src/
│   ├── ingestion/          # Document loaders and chunking strategies
│   ├── embeddings/         # Embedding model wrappers
│   ├── retrieval/          # Vector store, BM25, hybrid search, rerankers
│   ├── generation/         # Prompt templates and LLM calls
│   └── evaluation/         # Retrieval & generation metrics and test sets
├── projects/               # Standalone mini-projects and apps
│   ├── 01_basic_rag/
│   ├── 02_hybrid_rerank_rag/
│   └── 03_agentic_rag/
├── tests/                  # Unit tests and evaluation checks
├── .env.example            # Template for API keys and configuration
├── requirements.txt        # Python dependencies
└── README.md
```

---

## Quick Start

### 1. Clone or navigate to the workspace

```bash
cd RAG
```

### 2. Create and activate a virtual environment

**Windows (PowerShell):**
```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

**macOS / Linux:**
```bash
python -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

Add your preferred stack to `requirements.txt` and install:

```bash
pip install -r requirements.txt
```

Common starter choices:
- **Orchestration (optional):** Build from scratch first, then explore LangChain or LlamaIndex.
- **Vector Stores:** Chroma, FAISS, Qdrant, pgvector.
- **Embeddings & LLMs:** Gemini API (`google-genai`), OpenAI, or local models via Ollama / Sentence-Transformers.
- **Hybrid Search & Reranking:** `rank-bm25`, cross-encoders (`sentence-transformers`), Cohere Rerank.
- **Evaluation:** Ragas, DeepEval, TruLens, or custom eval scripts.

### 4. Configure environment variables

Create a `.env` file (do **not** commit it) with the keys your chosen provider needs, for example:

```env
GEMINI_API_KEY=your_api_key_here
# OPENAI_API_KEY=your_api_key_here
# VECTOR_DB_PATH=./data/vectordb
```

---

## Practice Project Ideas

### Beginner
1. **RAG from Scratch (No Frameworks)** — Load a `.txt` or `.md` file, split it into chunks, embed with a model, compute cosine similarity with NumPy, and pass top-K chunks to an LLM.
2. **Chat with Your Notes / PDFs** — Build a CLI or simple UI Q&A app with source citations (filename + page/chunk ID).

### Intermediate
3. **Chunking Strategy Benchmark** — Compare fixed-size, recursive, and semantic chunking on the same set of questions and log retrieval scores.
4. **Hybrid Search + Reranking** — Combine BM25 keyword search with dense vector search (Reciprocal Rank Fusion) and rerank the top candidates with a cross-encoder.
5. **Metadata-Filtered Technical Docs Assistant** — Filter retrieval by document type, version, date, or section.

### Advanced
6. **Evaluation Harness** — Create a golden Q&A dataset and automatically measure Recall@K, faithfulness, and answer relevance after each pipeline change.
7. **Corrective / Self-RAG** — Grade retrieved chunks for relevance; rewrite the query or fall back to another source when confidence is low.
8. **Multimodal or Graph RAG** — Index tables, charts, or entity relationships alongside text chunks.

---

## Evaluation Checklist

Track both **retrieval** and **generation** separately so you know where errors come from:

- **Retrieval metrics:**
  - `Recall@K` — Did the retriever find the right chunk(s)?
  - `Precision@K` — How many retrieved chunks were actually relevant?
  - `MRR` / `NDCG` — How highly ranked were the relevant chunks?
- **Generation metrics:**
  - `Faithfulness / Groundedness` — Is every claim supported by the retrieved context?
  - `Answer Relevance` — Does the answer directly address the user's question?
  - `Citation Accuracy` — Do cited sources match the claims made?
- **System metrics:**
  - End-to-end latency, token usage, cost per query, and failure/abstention behavior when the answer isn't in the corpus.

---

## Experiment Log

| Date | Experiment | Chunking | Retriever | Reranker | Notes / Metrics |
| --- | --- | --- | --- | --- | --- |
| YYYY-MM-DD | Baseline Naive RAG | Fixed (500, overlap 50) | Dense (Top-5) | None | _Add observations here_ |

---

## Best Practices

- **Start without frameworks** once so you truly understand embeddings, similarity, prompting, and failure modes.
- **Inspect retrieved chunks** before blaming the LLM — most RAG bugs are retrieval or chunking bugs.
- **Always handle "I don't know"** cases explicitly in your system prompt and test with out-of-scope questions.
- **Version your data and prompts** so benchmark comparisons stay apples-to-apples.
- **Never commit secrets** (`.env`, API keys) or private documents to version control.

---

## License

Add your preferred license here (e.g., MIT) if you plan to publish this repository.
