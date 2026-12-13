#!/usr/bin/env python3
"""Print and validate the one-line BTC call in line.txt.

Checks the brief's rules mechanically: exactly one line, one exact BTC USD
number for Friday Dec 18, and one concrete reason (ETF flows) — no range,
no direction-only call, no loud opinion.
"""
import re
import sys
from pathlib import Path

LINE = (Path(__file__).parent / "line.txt").read_text(encoding="utf-8").strip()


def validate(line: str) -> list[str]:
    errors = []
    if "\n" in line:
        errors.append("must be a single line")
    if not 80 <= len(line) <= 240:
        errors.append(f"length {len(line)} outside 80-240 chars")
    # One exact headline number: the first $ amount, with cents-level precision
    # implied by a non-round figure, and it must lead the line.
    m = re.match(r"\$(\d{2}),(\d{3}) on Friday, Dec 18\b", line)
    if not m:
        errors.append("must open with an exact $NN,NNN number for Friday, Dec 18")
    else:
        price = int(m.group(1) + m.group(2))
        if price % 1000 == 0:
            errors.append("headline number is suspiciously round")
        if not 40_000 <= price <= 60_000:
            errors.append("headline number outside plausible regime vs ~$48.5k spot")
    if re.search(r"\$\d[\d,]*\s*[-–]\s*\$?\d", line):
        errors.append("contains a range; brief wants one number")
    for word in ("moon", "crash", "explode", "guaranteed", "to the"):
        if word in line.lower():
            errors.append(f"banned hype word: {word}")
    # One concrete, checkable reason: named flow figures.
    for needle in ("ETF", "inflow week in six", "+$571m", "$197m outflow"):
        if needle not in line:
            errors.append(f"missing concrete reason detail: {needle}")
    return errors


def main() -> int:
    print(LINE)
    errors = validate(LINE)
    if errors:
        for e in errors:
            print(f"FAIL: {e}", file=sys.stderr)
        return 1
    print(f"OK: one line, {len(LINE)} chars, one exact number, one flow reason")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
