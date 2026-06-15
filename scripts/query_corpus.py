#!/usr/bin/env python3
"""Search page-scoped JSONL corpus files and print source-grounded context."""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("query", help="Literal text or regular expression")
    parser.add_argument("--corpus", type=Path, default=Path("knowledge-base/corpus"))
    parser.add_argument("--regex", action="store_true")
    parser.add_argument("--limit", type=int, default=20)
    parser.add_argument("--context", type=int, default=100)
    args = parser.parse_args()

    pattern = re.compile(args.query) if args.regex else re.compile(re.escape(args.query))
    count = 0
    for jsonl in sorted(args.corpus.glob("*/pages.jsonl")):
        title = jsonl.parent.name
        with jsonl.open(encoding="utf-8") as stream:
            for line in stream:
                page = json.loads(line)
                text = re.sub(r"\s+", " ", page["text"])
                for match in pattern.finditer(text):
                    start = max(0, match.start() - args.context)
                    end = min(len(text), match.end() + args.context)
                    print(f"[{title}, PDF p.{page['page']}] {text[start:end]}")
                    count += 1
                    if count >= args.limit:
                        return


if __name__ == "__main__":
    main()
