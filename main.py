#!/usr/bin/env python3
"""TIDEWRIGHT - a four-line game pitch for The Hundred-Play Pitch Jam.

Writes exactly four lines to /output/entry.txt:
  1. Name
  2. Hook (one sentence on why it is fun)
  3. Core loop (what the player does in the first 30 seconds)
  4. Why replay (what makes every run different and pulls you back)

Gate: UTF-8 text, 1-800 characters, not only whitespace.
Stdlib only. Deterministic: same output on every run.
"""

import os

PITCH = (
    "TIDEWRIGHT\n"
    "Hook: Build a sandcastle town in the minutes before the tide returns, then watch the sea try to take it.\n"
    "Core loop: The tide pulls back and you have thirty seconds to scoop, stamp and stack wet-sand walls, doors and towers before the first wave hits.\n"
    "Why replay: Every run deals a new moon phase, a new tide speed and a new haul of flotsam tools, while gulls steal your flags and storms arrive unannounced, so you keep coming back to save one more tower than last time."
)


def main() -> None:
    text = PITCH
    assert 1 <= len(text) <= 800, f"pitch is {len(text)} chars, must be 1-800"
    assert text.strip(), "pitch must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print(text)


if __name__ == "__main__":
    main()
