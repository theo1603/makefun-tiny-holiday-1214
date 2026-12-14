#!/usr/bin/env python3
"""Write one tiny invented holiday for today to /output/entry.txt."""

import os

ENTRY = (
    "First-Sip Day: raise today's first drink to the cup itself — "
    "'Thanks for holding it together' — then sip like it's a tiny ceremony."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 140
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        out_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(ENTRY)


if __name__ == "__main__":
    main()
