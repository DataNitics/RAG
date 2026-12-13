"""Extract and clean text from PDF, TXT, and Markdown files in data/raw.

Outputs cleaned .txt files into data/processed_text.
Requires pypdf only when .pdf files are present:
    pip install pypdf
"""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
RAW_DIR = ROOT / "data" / "raw"
OUT_DIR = ROOT / "data" / "processed_text"


def clean_text(text: str) -> str:
    """Fix common extraction issues while preserving headings, lists, and ₹ values."""
    # Normalize line endings
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    # Rejoin simple hyphenated line breaks (e.g. "place-\nment" -> "placement")
    text = re.sub(r"([A-Za-z])-\n([a-z])", r"\1\2", text)
    # Collapse repeated spaces/tabs inside a line, keep leading indentation minimal
    lines = [re.sub(r"[ \t]+", " ", line).strip() for line in text.split("\n")]
    cleaned = "\n".join(lines)
    # Collapse 3+ consecutive blank lines down to 1 blank line
    cleaned = re.sub(r"\n{3,}", "\n\n", cleaned)
    return cleaned.strip() + "\n"


def extract_all() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    files = sorted(RAW_DIR.iterdir())
    if not files:
        print("No files found in data/raw.")
        return

    for path in files:
        suffix = path.suffix.lower()
        if suffix == ".pdf":
            from pypdf import PdfReader  # lazy import so .txt/.md work without pypdf

            reader = PdfReader(str(path))
            parts = []
            for i, page in enumerate(reader.pages, start=1):
                page_text = page.extract_text() or ""
                parts.append(f"\n\n[PAGE {i}]\n{page_text}")
            raw_text = "".join(parts)
            cleaned = clean_text(raw_text)
            (OUT_DIR / f"{path.stem}.txt").write_text(cleaned, encoding="utf-8")
            print(f"Extracted PDF: {path.name} -> data/processed_text/{path.stem}.txt")

        elif suffix in {".txt", ".md"}:
            raw_text = path.read_text(encoding="utf-8")
            cleaned = clean_text(raw_text)
            (OUT_DIR / f"{path.stem}.txt").write_text(cleaned, encoding="utf-8")
            print(f"Extracted text: {path.name} -> data/processed_text/{path.stem}.txt")

        else:
            print(f"Skipping unsupported file: {path.name}")

    print("done")


if __name__ == "__main__":
    extract_all()
