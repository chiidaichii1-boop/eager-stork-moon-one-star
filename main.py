#!/usr/bin/env python3
"""The Moon Gets One Star - a one-star review of the Moon.

Writes exactly one line to entry.txt in the output directory:
a genuine-looking one-star review, 120 characters at most.
Stdlib only, fully deterministic.
"""

import os

REVIEW = (
    "\u2605\u2606\u2606\u2606\u2606 Watches me sleep, drags the ocean around "
    "twice a day, and in 4.5 billion years has never paid rent. Evict it."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(REVIEW + "\n")


if __name__ == "__main__":
    main()
