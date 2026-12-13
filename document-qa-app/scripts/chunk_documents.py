"""Split extracted text files into meaningful section-based JSONL chunks.

Reads from data/processed_text/*.txt and writes data/processed/chunks.jsonl.
Each JSONL line includes: chunk_id, source, page, section, text.
"""

import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
RAW_DIR = ROOT / "data" / "raw"
TEXT_DIR = ROOT / "data" / "processed_text"
OUT_FILE = ROOT / "data" / "chunks.jsonl"
PROCESSED_OUT_FILE = ROOT / "data" / "processed" / "chunks.jsonl"


def find_original_filename(stem: str) -> str:
    """Map an extracted .txt stem back to its original file name in data/raw."""
    for path in RAW_DIR.iterdir():
        if path.stem == stem:
            return path.name
    return f"{stem}.txt"


def split_by_page_and_section(text: str, stem: str, source: str) -> list[dict]:
    """Split text into chunks by [PAGE N] markers (if present) and ## headings."""
    chunks: list[dict] = []
    current_page = 1
    current_section = "Overview"
    section_lines: list[str] = []
    chunk_idx = 0

    def flush() -> None:
        nonlocal chunk_idx
        body = "\n".join(section_lines).strip()
        if not body:
            return
        chunk_idx += 1
        chunks.append(
            {
                "chunk_id": f"{stem}__p{current_page:02d}__c{chunk_idx:02d}",
                "source": source,
                "page": current_page,
                "section": current_section,
                "text": body,
            }
        )

    for line in text.splitlines():
        page_match = re.match(r"^\[PAGE\s+(\d+)\]$", line.strip())
        if page_match:
            flush()
            section_lines = []
            current_page = int(page_match.group(1))
            continue

        if line.startswith("# ") and not section_lines:
            # Document title; keep as context header only if no section follows
            current_section = line[2:].strip()
            continue

        if line.startswith("## "):
            flush()
            section_lines = []
            current_section = line[3:].strip()
            continue

        section_lines.append(line)

    flush()
    return chunks


def build_chunks() -> None:
    OUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    PROCESSED_OUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    all_chunks: list[dict] = []

    for txt_path in sorted(TEXT_DIR.glob("*.txt")):
        text = txt_path.read_text(encoding="utf-8")
        source = find_original_filename(txt_path.stem)
        all_chunks.extend(split_by_page_and_section(text, txt_path.stem, source))

    for out_path in (OUT_FILE, PROCESSED_OUT_FILE):
        with out_path.open("w", encoding="utf-8") as f:
            for chunk in all_chunks:
                f.write(json.dumps(chunk, ensure_ascii=False) + "\n")

    print(
        f"Wrote {len(all_chunks)} chunks to {OUT_FILE.relative_to(ROOT)} "
        f"and {PROCESSED_OUT_FILE.relative_to(ROOT)}"
    )


if __name__ == "__main__":
    build_chunks()
