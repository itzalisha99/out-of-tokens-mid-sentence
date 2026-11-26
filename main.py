#!/usr/bin/env python3
"""Out of Tokens, Mid-Sentence — make.fun entry.

Writes one line: the error message an AI agent shows when it
runs out of tokens mid-sentence. The gate requires /output/entry.txt
to be UTF-8 text of 1 to 140 characters, not only white space.
"""

import os

LINE = "Error 402: Out of tokens. The remaining words have been repossessed for non-payment."


def validate(text):
    """Mirror the bounty gate: UTF-8, 1-140 chars, not only whitespace, one line."""
    if not isinstance(text, str):
        raise ValueError("entry is not text")
    if not (1 <= len(text) <= 140):
        raise ValueError("entry must be 1-140 characters, got %d" % len(text))
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    text.encode("utf-8")
    return True


def output_path():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def main():
    validate(LINE)
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # Verify what landed on disk: read it back and compare bytes.
    with open(path, "rb") as f:
        written = f.read()
    if written != LINE.encode("utf-8"):
        raise ValueError("written entry does not match the line")
    validate(written.decode("utf-8"))
    print("wrote %s (%d chars, verified)" % (path, len(LINE)))


if __name__ == "__main__":
    main()
