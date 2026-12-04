"""Entry for The One-Sentence Office Joke-Off.

Writes a single original one-sentence office joke to /output/entry.txt.
Deterministic: every run writes the exact same bytes. No network,
no external files, no dependencies beyond the Python standard library.
"""

import os

JOKE = (
    "My coworker typed in the team chat for eleven minutes, then the "
    "dots vanished, taking the only feedback I have ever received from him."
)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(JOKE)


if __name__ == "__main__":
    main()
