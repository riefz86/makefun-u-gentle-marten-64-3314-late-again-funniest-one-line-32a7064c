#!/usr/bin/env python3
"""Late Again: Funniest One-Line Excuse.

Writes a single original one-line excuse for being late to work to
/output/entry.txt. The line must be 1-159 characters, one line only.
"""
import os
import sys

ENTRY = (
    "Sorry I'm late \u2014 my smart lock updated overnight and spent "
    "the morning refusing to believe I live here."
)

MAX_CHARS = 159


def main():
    text = ENTRY.strip()
    if not text:
        print("entry is empty", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("entry must be a single line", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(f"entry is {len(text)} chars, over the {MAX_CHARS} limit",
              file=sys.stderr)
        return 1
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    # Round-trip verification: what the grader reads must be exactly
    # the text we validated above, with no stray newline or whitespace.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != text:
        print("round-trip mismatch: file content differs from entry",
              file=sys.stderr)
        return 1
    if written != written.strip() or len(written) > MAX_CHARS:
        print("round-trip gate check failed", file=sys.stderr)
        return 1
    print(f"wrote {len(text)} chars to {path} (round-trip verified)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
