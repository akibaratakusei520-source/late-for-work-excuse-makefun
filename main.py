"""Late for Work Excuse — a one-line entry for make.fun.

One line, spoken at the office door: the lift broke down, and the
only other passenger was a mime — who refused to press any button.
"""

import os
from pathlib import Path

LINE = "Sorry — the lift broke down, and I was trapped inside with a mime who refused to press any button."

OUTPUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main() -> None:
    """Write the single line to entry.txt for the sealed scorer."""
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("LINE must be exactly one line")
    if not LINE.strip():
        raise ValueError("LINE must not be empty")
    if len(LINE) > 120:
        raise ValueError("LINE must be at most 120 characters")
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    target = OUTPUT_DIR / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")
    target.chmod(0o644)
    print(f"Wrote one line to {target}")


if __name__ == "__main__":
    main()
