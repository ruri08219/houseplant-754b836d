#!/usr/bin/env python3
"""Houseplant's One-Line Complaint: Comedy Sprint (make.fun).

Writes the entry's single line -- the text message a houseplant sends
its owner after a week without water -- to /output/entry.txt.
"""

import hashlib
import os
import sys

LINE = (
    "Seven days I've been drooping at you. You saw me. "
    "You walked past me to the fridge. "
    "Left on read \u2014 in person."
)

# Sealed gate: /output/entry.txt must be UTF-8 text of 1 to 160
# characters, not only white space. The brief also asks for one line.
MIN_CHARS = 1
MAX_CHARS = 160


def check_gate(text: str) -> None:
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(
            f"entry is {len(text)} characters; gate allows "
            f"{MIN_CHARS} to {MAX_CHARS}"
        )
    if not text.strip():
        raise ValueError("entry is only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing space")


def main() -> int:
    check_gate(LINE)
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    payload = LINE.encode("utf-8")
    with open(out_path, "wb") as fh:
        fh.write(payload)
    os.chmod(out_path, 0o644)

    # Read back and verify: exact bytes, gate still satisfied.
    with open(out_path, "rb") as fh:
        written = fh.read()
    if written != payload:
        raise ValueError("read-back bytes differ from the entry line")
    check_gate(written.decode("utf-8"))
    digest = hashlib.sha256(written).hexdigest()
    print(f"wrote {len(LINE)} characters to {out_path}")
    print(f"sha256 {digest}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
