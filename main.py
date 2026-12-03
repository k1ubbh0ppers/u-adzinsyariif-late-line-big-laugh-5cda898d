#!/usr/bin/env python3
"""Late Line, Big Laugh — one-line late-for-work excuse.

Writes the entry to /output/entry.txt (UTF-8, 1-140 chars).
"""

import os

ENTRY = "I set three alarms. All three unionized and went on strike at 7 a.m."


def main() -> None:
    # Gate: entry must be 1-140 UTF-8 characters, not only whitespace.
    assert 1 <= len(ENTRY) <= 140 and ENTRY.strip(), "entry fails the 1-140 char gate"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(f"Wrote {len(ENTRY)} characters to {path}")


if __name__ == "__main__":
    main()
