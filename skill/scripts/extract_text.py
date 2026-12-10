#!/usr/bin/env python3
# /// script
# requires-python = ">=3.9"
# dependencies = ["pypdf>=4.0"]
# ///
"""Print the text of a resume file (PDF, TXT, or MD) to stdout.

Usage: python3 extract_text.py <path-to-resume>
"""
import sys
from pathlib import Path

MAX_BYTES = 10 * 1024 * 1024  # 10 MB, same limit as the original app


def extract_pdf(path: Path) -> str:
    try:
        from pypdf import PdfReader
    except ImportError:
        sys.exit("pypdf is not installed. Run: pip install pypdf")
    reader = PdfReader(str(path))
    return "\n".join((page.extract_text() or "") for page in reader.pages)


def main() -> None:
    if len(sys.argv) != 2:
        sys.exit("Usage: extract_text.py <path-to-resume>")
    path = Path(sys.argv[1])
    if not path.is_file():
        sys.exit(f"File not found: {path}")
    if path.stat().st_size > MAX_BYTES:
        sys.exit("File is larger than 10 MB.")

    if path.suffix.lower() == ".pdf":
        text = extract_pdf(path)
    else:
        text = path.read_text(encoding="utf-8", errors="replace")

    if not text.strip():
        sys.exit("No text found. The file may be a scanned image; ask for a text-based PDF or pasted text.")
    print(text)


if __name__ == "__main__":
    main()
