# Evaluation Questions & Ground-Truth Evidence

Each question below can be answered directly from the public text files in `docs/`.

1. **What should the app do if no retrieved chunk contains enough evidence?**
   - **File:** `docs/01_rag_overview.txt`
   - **Lines:** `14`
   - **Expected answer:** It should say it does not know rather than guessing.

2. **What are the five stages of a basic RAG pipeline?**
   - **File:** `docs/01_rag_overview.txt`
   - **Lines:** `7-12`
   - **Expected answer:** (1) Collect documents, (2) split into small text chunks, (3) search for relevant chunks, (4) insert the best chunks into the prompt as evidence, and (5) return an answer with citations.

3. **What is a common starting chunk size and overlap?**
   - **File:** `docs/02_chunking_basics.txt`
   - **Lines:** `5`
   - **Expected answer:** 300 to 500 tokens per chunk with 50 tokens of overlap.

4. **Why do neighboring chunks use overlap?**
   - **File:** `docs/02_chunking_basics.txt`
   - **Lines:** `7-8`
   - **Expected answer:** Overlap repeats a short span of text between neighboring chunks to prevent an important sentence or fact from being split across a boundary.

5. **What is the difference between keyword search and embedding search, and what should each citation include?**
   - **File:** `docs/03_retrieval_and_citations.txt`
   - **Lines:** `5` (search types), `10-11` (citations)
   - **Expected answer:** Keyword search matches exact words while embedding search matches similar meaning; each citation should include at least the source filename and the line range or chunk ID used.
