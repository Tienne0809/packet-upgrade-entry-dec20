#!/usr/bin/env python3
"""Write the one-sentence instant-noodle upgrade to the entry files."""

from pathlib import Path

SENTENCE = (
    "Bloom the seasoning packet in sizzling chili-garlic butter, toss the "
    "noodles until glossy, then crown them with a jammy egg and scallions "
    "for a silky, fiery restaurant-grade slurp."
)


def main() -> None:
    for target in (Path("/output/entry.txt"), Path("entry.txt")):
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(SENTENCE + "\n", encoding="utf-8")
        except OSError:
            if str(target).startswith("/output"):
                raise
    print(SENTENCE)


if __name__ == "__main__":
    main()
