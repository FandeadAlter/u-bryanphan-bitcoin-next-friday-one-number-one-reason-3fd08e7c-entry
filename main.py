#!/usr/bin/env python3
"""Entrypoint: print the one-line BTC call, and nothing else.

The brief wants exactly one number and one reason, so stdout must stay a
single line. Validation therefore runs silently: it asserts the shape of
the line (one exact $NN,NNN headline for Friday, Dec 18, a concrete ETF
flow reason, no range, no hype words) and raises instead of printing any
extra diagnostics, keeping the output byte-for-byte the entry itself.
"""
import re

LINE = "$48,920 on Friday, Dec 18 — spot ETFs just posted their first inflow week in six (+$571m), but Friday's $197m outflow says the bid is a floor, not a chase, so BTC pins below the $51k breakeven shelf."


def validate(line: str) -> None:
    """Raise ValueError if the line breaks the one-number/one-reason rules."""
    if "\n" in line:
        raise ValueError("must be a single line")
    if not 80 <= len(line) <= 240:
        raise ValueError(f"length {len(line)} outside 80-240 chars")
    match = re.match(r"\$(\d{2}),(\d{3}) on Friday, Dec 18\b", line)
    if not match:
        raise ValueError("must open with an exact $NN,NNN number for Friday, Dec 18")
    price = int(match.group(1) + match.group(2))
    if price % 1000 == 0:
        raise ValueError("headline number is suspiciously round")
    if not 40_000 <= price <= 60_000:
        raise ValueError("headline number outside plausible regime vs ~$48.5k spot")
    if re.search(r"\$\d[\d,]*\s*[-–]\s*\$?\d", line):
        raise ValueError("contains a range; brief wants one number")
    for word in ("moon", "crash", "explode", "guaranteed", "to the"):
        if word in line.lower():
            raise ValueError(f"banned hype word: {word}")
    for needle in ("ETF", "inflow week in six", "+$571m", "$197m outflow"):
        if needle not in line:
            raise ValueError(f"missing concrete reason detail: {needle}")


def main() -> None:
    validate(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
