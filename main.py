#!/usr/bin/env python3
"""Your Wallet the Day After Payday: One Honest Line.

Writes one line, in the wallet's own voice, to entry.txt in the output
directory (MAKEFUN_OUTPUT_DIR when set, otherwise /output).
"""

import os
import re
import sys

LINE = (
    "Yesterday I held $2,140 like a landlord; today rent took $1,450, "
    "a Steam sale took $89, my cousin's wedding envelope took $100, "
    "and I'm guarding $6.37 like it's next month's rent."
)

MAX_CHARS = 200


def check(text):
    """Validate the line against the competition gate and the brief."""
    if not text.strip():
        raise ValueError("line is empty or only whitespace")
    if text != text.strip():
        raise ValueError("line must not have leading or trailing whitespace")
    text.encode("utf-8")  # gate requires UTF-8 text
    if "\n" in text:
        raise ValueError("line must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"line is {len(text)} chars, over the {MAX_CHARS} cap")
    # One sentence: count only sentence punctuation followed by whitespace
    # or end-of-string, so decimal amounts like $6.37 are not miscounted.
    sentences = re.findall(r"[.!?](?:\s|$)", text)
    if len(sentences) != 1:
        raise ValueError(f"expected exactly one sentence, found {len(sentences)}")


def main():
    check(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    # Read back and re-validate exactly what landed on disk.
    with open(out_path, encoding="utf-8") as fh:
        written = fh.read()
    if written != LINE:
        raise ValueError("read-back does not match the intended line")
    check(written)
    print(f"wrote {len(written)} chars to {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
