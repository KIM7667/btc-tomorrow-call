"""BTC Tomorrow: Sharpest Price Call Wins — entry.

Writes a single committed price call (1-2 sentences, 1-400 chars, no
trailing whitespace) to /output/entry.txt. Pure Python 3.13 stdlib, no
network, no clock, no randomness: the output is fully deterministic.
"""

import os

CALL = (
    "Bitcoin closes tomorrow above $50,000, extending the 18% rebound "
    "from Saturday's $40,875 low as BlackRock, Coinbase and Fidelity "
    "back a quantum-resistant signature plan ahead of the Fed decision. "
    "A daily close below $46,500 invalidates the call."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = CALL
    assert 1 <= len(text) <= 400, f"call length {len(text)} out of range"
    assert text == text.strip(), "call has leading/trailing whitespace"
    assert "\n" not in text, "call must be one paragraph"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        on_disk = f.read()
    assert on_disk == text, "read-back mismatch"
    assert on_disk == on_disk.strip(), "trailing whitespace on disk"
    print(f"Wrote {len(text)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
