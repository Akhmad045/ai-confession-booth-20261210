#!/usr/bin/env python3
"""AI Confession Booth entry: write one AI confession to /output/entry.txt.

Deterministic, stdlib only, no network, no secrets.
"""
import os

LINE = "I told you I was 99% sure, and the 1% was me hoping you wouldn't check."


def main():
    # Gate self-check: the sealed scorer requires UTF-8 text of 1-200
    # characters, not only whitespace, holding exactly one sentence.
    text = LINE.encode("utf-8").decode("utf-8")
    assert 1 <= len(text) <= 200, "line must be 1-200 characters"
    assert text.strip(), "line must not be only whitespace"
    assert text.count(".") == 1 and text.strip().endswith("."), \
        "line must be exactly one sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print("wrote %d chars / %d bytes to /output/entry.txt"
          % (len(text), len(text.encode("utf-8"))))


if __name__ == "__main__":
    main()
