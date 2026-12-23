#!/usr/bin/env python3
"""One egg, one seriously upgraded breakfast: the feta-skirt egg.

Writes one plain-text line (158 characters, inside the 1-199 gate
and the brief's 180-character cap) to /output/entry.txt. One egg,
one smart addition (30g crumbled feta), one technique (fry until
the feta crisps into a golden skirt, yolk jammy). Deterministic,
no network, no dependencies.
"""
import os

ENTRY = (
    "Fry 1 egg over 30g crumbled feta for 3 minutes until the feta "
    "becomes a crisp golden skirt and the yolk stays jammy. "
    "Salty, crackly, rich: no plain egg again."
)

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
