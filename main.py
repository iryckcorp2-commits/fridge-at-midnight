#!/usr/bin/env python3
"""One Line: The Fridge at Midnight.

Writes one sentence, the funniest line about opening the fridge at
midnight, to /output/entry.txt. The fridge is a search engine with
only three results, and midnight hunger keeps hitting refresh in
case the leftovers have updated. Deterministic, stdlib only,
no network.
"""
import os

LINE = (
    "I open the fridge at midnight like a search engine with only "
    "three results, close it, then refresh immediately in case the "
    "leftovers have updated."
)


def main() -> None:
    # Gate from the brief: one sentence, 1 to 280 characters.
    assert 1 <= len(LINE) <= 280, len(LINE)
    assert "\n" not in LINE
    assert LINE == LINE.strip()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(LINE)
    print("wrote %s (%d characters)" % (path, len(LINE)))


if __name__ == "__main__":
    main()
