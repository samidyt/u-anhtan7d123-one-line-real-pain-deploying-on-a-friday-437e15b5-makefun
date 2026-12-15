#!/usr/bin/env python3
"""One Line, Real Pain: Deploying on a Friday — make.fun entry.

Writes a single original one-liner (<=140 chars) to entry.txt in the
output directory (MAKEFUN_OUTPUT_DIR, else /output, else ./output).
"""
import os
from pathlib import Path

# Draft pass 1: visual metaphor — unsupervised prod as a toddler with a
# permanent marker; the rental walls raise the stakes of the damage.
LINE = (
    "I deployed Friday at 4:59 and left prod unsupervised all weekend, "
    "like a toddler with a permanent marker in a white-walled rental."
)


def output_dir() -> Path:
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return Path(env)
    if Path("/output").is_dir():
        return Path("/output")
    return Path("output")


def check_gate(line: str) -> None:
    """Mirror the sealed gate: UTF-8 text, 1-140 chars, not only space."""
    line.encode("utf-8")  # raises if not encodable
    if not (1 <= len(line) <= 140) or not line.strip():
        raise ValueError(f"gate fail: {len(line)} chars")
    if "\n" in line or line.strip() != line:
        raise ValueError("gate fail: must be a single trimmed line")


def main() -> None:
    # 4:59 = one minute before everyone logs off; that timing is the joke's
    # recognisable trigger, so keep it exact rather than rounding to 5.
    check_gate(LINE)
    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
