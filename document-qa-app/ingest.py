"""End-to-end ingestion: extract raw docs, chunk into JSONL, and index into Chroma."""

from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "scripts"))

from extract_text import extract_all
from chunk_documents import build_chunks
from index_chunks import main as index_main


def main() -> None:
    print("1/3 Extracting text from data/raw/...")
    extract_all()

    print("\n2/3 Chunking cleaned text into data/chunks.jsonl...")
    build_chunks()

    print("\n3/3 Indexing chunks into chroma_db/...")
    index_main()


if __name__ == "__main__":
    main()
