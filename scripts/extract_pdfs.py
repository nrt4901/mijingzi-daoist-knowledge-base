#!/usr/bin/env python3
"""Extract page-scoped text and metadata from PDFs into a maintainable corpus."""

from __future__ import annotations

import argparse
import hashlib
import json
import re
from pathlib import Path

from pypdf import PdfReader


def safe_stem(path: Path) -> str:
    stem = re.sub(r"\s*\(z-library\.sk.*$", "", path.stem, flags=re.IGNORECASE)
    stem = re.sub(r'[<>:"/\\|?*]+', "_", stem).strip(" .")
    return stem


def file_hash(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def extract_pdf(path: Path, output_dir: Path) -> dict:
    reader = PdfReader(str(path))
    book_dir = output_dir / safe_stem(path)
    book_dir.mkdir(parents=True, exist_ok=True)

    pages = []
    nonempty_pages = 0
    character_count = 0
    for index, page in enumerate(reader.pages, start=1):
        try:
            text = (page.extract_text() or "").replace("\x00", "").strip()
            error = None
        except Exception as exc:  # Keep the corpus usable if one page is malformed.
            text = ""
            error = f"{type(exc).__name__}: {exc}"
        if text:
            nonempty_pages += 1
            character_count += len(text)
        pages.append({"page": index, "text": text, "error": error})

    page_jsonl = book_dir / "pages.jsonl"
    with page_jsonl.open("w", encoding="utf-8", newline="\n") as stream:
        for page in pages:
            stream.write(json.dumps(page, ensure_ascii=False) + "\n")

    metadata = {
        "title": safe_stem(path),
        "source_file": str(path),
        "sha256": file_hash(path),
        "page_count": len(pages),
        "nonempty_pages": nonempty_pages,
        "empty_pages": len(pages) - nonempty_pages,
        "text_coverage": round(nonempty_pages / len(pages), 4) if pages else 0,
        "character_count": character_count,
        "pdf_metadata": {str(k): str(v) for k, v in (reader.metadata or {}).items()},
        "page_text_file": str(page_jsonl),
    }
    (book_dir / "metadata.json").write_text(
        json.dumps(metadata, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    return metadata


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("pdfs", nargs="+", type=Path)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()

    args.output.mkdir(parents=True, exist_ok=True)
    catalog = [extract_pdf(path.resolve(), args.output.resolve()) for path in args.pdfs]
    (args.output / "catalog.json").write_text(
        json.dumps(catalog, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    for item in catalog:
        print(
            f"{item['title']}: {item['page_count']} pages, "
            f"{item['text_coverage']:.1%} text coverage, "
            f"{item['character_count']} characters"
        )


if __name__ == "__main__":
    main()
