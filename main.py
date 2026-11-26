"""Explain the Glass: the house cat's five-second defence.

Writes exactly one sentence to $MAKEFUN_OUTPUT_DIR/entry.txt.
Python 3.13, standard library only, deterministic: no randomness,
no network, no clock.
"""

import os

LINE = "That glass watched me drink from it for a year and never once offered me a sip, so I fired it."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
