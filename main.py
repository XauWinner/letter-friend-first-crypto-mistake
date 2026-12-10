#!/usr/bin/env python3
"""Write the Letter a Friend Needs After Their First Crypto Mistake.

Writes one short, warm letter to /output/entry.txt.

Sealed gate: UTF-8 text, 1-700 characters, not only whitespace.
The entry below is 589 characters (611 bytes) -- comfortably inside the cap.
The guard below fails loudly instead of ever writing an invalid entry.
"""

import os
import sys

ENTRY = (
    "Hey. I know that feeling \u2014 the knot in your stomach, checking the price "
    "over and over like looking at it might change it. I did the same thing my "
    "first time. I bought a story I hadn\u2019t really understood, because everyone "
    "else was buying it too. So here\u2019s the one thing I\u2019d keep: never put money into "
    "something you can\u2019t explain in one plain sentence. If you can\u2019t say why "
    "it\u2019s worth it, you don\u2019t know yet \u2014 and not knowing is a reason to "
    "wait, not to buy. The money\u2019s gone, and that stings, but the lesson is yours "
    "to keep. You\u2019ll carry it into the next one. And knowing is the whole game."
)

MAX_CHARS = 700


def validate(text: str) -> str:
    """Enforce the sealed gate on any candidate text; raise on violation."""
    if not (1 <= len(text) <= MAX_CHARS):
        raise ValueError(f"entry length {len(text)} outside 1-{MAX_CHARS}")
    if not text.strip():
        raise ValueError("entry is only whitespace")
    text.encode("utf-8")  # raises if not valid UTF-8
    return text


def main() -> int:
    # Guard: enforce the sealed gate before writing anything.
    try:
        validate(ENTRY)
    except ValueError as exc:
        print(f"gate rejected entry: {exc}", file=sys.stderr)
        return 1

    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    out_dir = os.path.dirname(out_path)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    # No trailing newline: the file is exactly the letter, nothing more.
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
