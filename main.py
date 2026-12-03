#!/usr/bin/env python3
"""One Sentence, One Unpopular Truth — u-hamsyh.

Writes a single brutally honest, slightly unpopular truth about
everyday work life to /output/entry.txt.

Gate (RULES.txt): UTF-8 text, 1-200 characters, not only whitespace.
The line is one sentence: nobody misses the office itself, they miss
being seen working — the thing people half know but rarely admit
out loud, and short enough to repeat from memory.
"""
import os
import sys

LINE = "Nobody misses the office; they miss being seen working."

MAX_CHARS = 200


def main() -> int:
    if not (1 <= len(LINE) <= MAX_CHARS):
        print(
            f"gate failed: line is {len(LINE)} chars, must be 1-{MAX_CHARS}",
            file=sys.stderr,
        )
        return 1
    if not LINE.strip():
        print("gate failed: line is whitespace only", file=sys.stderr)
        return 1
    if LINE.count(".") != 1 or not LINE.endswith("."):
        print("gate failed: entry must be exactly one sentence", file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod("/output/entry.txt", 0o644)
    # Read-back verification: the written file must be byte-identical
    # to the line, a single sentence, and still inside the 1-200 gate.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        written = f.read()
    assert written == LINE, "read-back mismatch: entry.txt differs from LINE"
    assert "\n" not in written, "read-back failed: entry must be a single line"
    assert 1 <= len(written) <= MAX_CHARS, "read-back failed: gate 1-200 chars"
    print(f"wrote /output/entry.txt ({len(written)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
