"""Write the two-line entry: a reusable image prompt plus its forced detail.

Design: a photographic scaffold (off-centre composition, eye level, late
window light, muted palette, film grain) that can be pointed at many
subjects through the [subject] slot, with exactly one concrete object
forced into every picture: a chipped blue tile behind the subject.
The whole file, both lines and newlines included, stays within the
140-character gate.
"""

import os
from pathlib import Path

PROMPT = (
    "[subject] off-centre at eye level, late window light, "
    "muted colours, film grain, one chipped blue tile behind it"
)
DETAIL = "one chipped blue tile"


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    text = PROMPT + "\n" + DETAIL + "\n"
    (output_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
