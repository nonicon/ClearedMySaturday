"""Cleared My Saturday: one text message reply from a dad to his kid.

Writes one short line (comfortably inside the 160-character cap) to entry.txt in
the output directory. The line pairs blunt unsolicited advice with the
classic dad escalation: two tutorial videos, a newly bought tool, and a
Saturday already cleared for a repair nobody asked him to make.
"""

import os

LINE = (
    "Don't hire anyone yet. I watched two videos, "
    "bought a stud finder, and cleared my Saturday."
)


def main() -> None:
    """Write the dad text to entry.txt in the output directory."""
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
