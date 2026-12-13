# Retrieval Notes (Local Chroma Index)

- **Vector store:** Chroma (`PersistentClient`, saved locally to `chroma_db/` — gitignored)
- **Embedding model:** `all-MiniLM-L6-v2` (via `sentence-transformers`)
- **Collection:** `doc_chunks` (12 chunks from `data/chunks.jsonl`)
- **Metric note:** Lower distance means higher similarity.

---

## Question 1: What is the refund policy for late cancellation?

| Rank | Distance | Chunk ID | Source | Section | Verdict |
| --- | --- | --- | --- | --- | --- |
| 1 | `0.4766` | `club_handbook_sample__p01__c04` | `club_handbook_sample.txt` (p. 1) | Hackathon and Event Refunds | **Relevant** — directly answers the question |
| 2 | `0.6689` | `club_handbook_sample__p01__c03` | `club_handbook_sample.txt` (p. 1) | Equipment Lending | Partial / Noise (mentions refundable deposit, not event cancellation) |
| 3 | `0.7481` | `hostel_faq_sample__p01__c01` | `hostel_faq_sample.txt` (p. 1) | Mess Fees and Timings | Noise (mentions mess rebate, unrelated to cancellation refunds) |

**Top retrieved text (`club_handbook_sample__p01__c04`):**
> Registration fees for paid club events are fully refundable if cancelled at least 48 hours before the event starts.
> Cancellations made less than 48 hours before the event receive a 50% refund or a transfer to the next event.
> No refunds are issued after check-in closes, except in verified medical emergencies approved by the faculty coordinator.

---

## Question 2: What are the mess timings and semester advance fee?

| Rank | Distance | Chunk ID | Source | Section | Verdict |
| --- | --- | --- | --- | --- | --- |
| 1 | `0.2968` | `hostel_faq_sample__p01__c01` | `hostel_faq_sample.txt` (p. 1) | Mess Fees and Timings | **Relevant** — exact timings and ₹18,500 advance |
| 2 | `0.5123` | `placement_rules_sample__p01__c03` | `placement_rules_sample.md` (p. 1) | Registration and Fees | Noise (matched on "fee") |
| 3 | `0.5714` | `placement_rules_sample__p01__c01` | `placement_rules_sample.md` (p. 1) | Eligibility | Noise |

**Top retrieved text (`hostel_faq_sample__p01__c01`):**
> The semester mess advance is ₹18,500 per student and is payable at the start of each term.
> Daily mess timings are:
> - Breakfast: 7:30 AM to 9:30 AM
> - Lunch: 12:30 PM to 2:15 PM
> - Dinner: 7:30 PM to 9:30 PM
> Rebate requests for leaves longer than 4 consecutive days must be submitted at least 2 days in advance.

---

## Question 3: Who is eligible for a dream offer in campus placement?

| Rank | Distance | Chunk ID | Source | Section | Verdict |
| --- | --- | --- | --- | --- | --- |
| 1 | `0.3678` | `placement_rules_sample__p01__c02` | `placement_rules_sample.md` (p. 1) | Offer Rules | **Relevant** — exact dream offer rule (1.5x or > ₹12,00,000/yr) |
| 2 | `0.5052` | `placement_rules_sample__p01__c01` | `placement_rules_sample.md` (p. 1) | Eligibility | **Supporting context** — general CGPA/attendance/backlog rules |
| 3 | `0.5398` | `placement_rules_sample__p01__c03` | `placement_rules_sample.md` (p. 1) | Registration and Fees | Noise |

**Top retrieved text (`placement_rules_sample__p01__c02`):**
> A student who accepts an offer through campus placement cannot sit for lower CTC companies later.
> Students may apply for a dream offer only if the new package is at least 1.5x the current accepted CTC or above ₹12,00,000 per year.
> Offer acceptance or rejection must be confirmed in writing within 48 hours of the result announcement.

---

## Takeaways

- All **3/3** queries retrieved the best answer chunk at **Rank 1**, with a clear distance gap of `0.14`–`0.22` before Rank 2.
- Storing `source`, `page`, `section`, and `chunk_id` alongside the text gives everything needed for citations in the next step.
- A distance threshold (e.g. `<= 0.55`) or a reranker would easily filter out the noisy Rank 2–3 chunks later.
