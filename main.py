#!/usr/bin/env python3
"""Entry for Your Wi-Fi Router Finally Confesses (<=280 chars).

The frozen face was held on purpose. The blinking light was
laughter.
"""
import os

ENTRY = 'I confess: I didn\'t "lose signal" during your video call — I saw your boss\'s face freeze mid-sentence, thought it was funny, and held it there for a full minute. The blinking light was me laughing.'
LIMIT = 280  # gate: 1..280 characters


def main():
    assert 1 <= len(ENTRY) <= LIMIT
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
