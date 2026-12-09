#!/usr/bin/env python3
"""Small Refactor, 214 Files, One Line — writes the commit message to /output/entry.txt.

Deterministic, no network, no randomness: every run writes the same text.
The entry is one single-line commit message in English, 1-140 characters.
"""
import os

ENTRY = "refactor: small cleanup, 214 files touched, 0 explanations offered"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY.strip()
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 140, f"entry must be 1-140 characters, got {len(text)}"
    assert text.strip() == text and text, "entry must not be only whitespace"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {path} ({len(text)} chars)")


if __name__ == "__main__":
    main()
