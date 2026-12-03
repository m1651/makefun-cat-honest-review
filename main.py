"""Cat's honest review of its human.

The joke's turn: the line opens as a glowing employee performance
review -- excellent lap, warm laptop, 3 a.m. snacks -- so the
reader expects a five-star verdict, then the cat docks a star for the
one unforgivable offence, stated as a present-tense charge against
"my human": closing the bathroom door. The praise is the
setup; the closed door is the punchline, and the cat, not the human,
is the one doing the reviewing.
"""

import os
import sys

LINE = (
    "Performance review: warm laptop, 3 a.m. snacks, excellent lap "
    "\u2014 docked one star: my human closes the bathroom door."
)


def main() -> int:
    line = LINE
    if not line or not line.strip():
        print("error: entry line is empty", file=sys.stderr)
        return 1
    if "\n" in line or "\r" in line:
        print("error: entry line must be exactly one line", file=sys.stderr)
        return 1
    if not 1 <= len(line) <= 120:
        print(
            f"error: entry line is {len(line)} characters, must be 1-120",
            file=sys.stderr,
        )
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
