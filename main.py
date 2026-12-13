"""Emit a one-line review of being human.

This tiny deterministic program writes the entry line to
/output/entry.txt, creating the output directory first if needed.
No inputs, no randomness, and no network access at all.
"""

from pathlib import Path

ENTRY = (
    "Would love again despite the back pain, the taxes, and crying "
    "because the soup was exactly right. \u2605\u2605\u2605\u2605\u2606"
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
