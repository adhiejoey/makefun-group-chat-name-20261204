#!/usr/bin/env python3
"""Ship the group-chat-name entry to the make.fun output folder.

Reads ./entry.txt, makes sure it is a single line of UTF-8 text
within the 140-character cap, and writes those exact bytes to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
Exits 0 on success, 1 with a stderr message on any failed check.
"""

import os
import sys

MAX_LEN = 140


def main() -> int:
    base = os.path.dirname(os.path.realpath(__file__))
    src_path = os.path.join(base, "entry.txt")
    try:
        with open(src_path, "rb") as f:
            raw = f.read()
    except OSError as exc:
        print(f"error: cannot read entry.txt: {exc}", file=sys.stderr)
        return 1
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError:
        print("error: entry.txt is not valid UTF-8", file=sys.stderr)
        return 1
    if not text.strip():
        print("error: entry is empty or whitespace only", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("error: entry must fit on one line", file=sys.stderr)
        return 1
    if len(text) > MAX_LEN:
        print(
            f"error: entry is {len(text)} characters, limit is {MAX_LEN}",
            file=sys.stderr,
        )
        return 1
    out = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "wb") as f:
        f.write(raw)
    return 0


if __name__ == "__main__":
    sys.exit(main())
