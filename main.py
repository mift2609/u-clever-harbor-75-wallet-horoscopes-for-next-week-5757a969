"""Wallet Horoscopes for Next Week — make.fun entry.

Validates the entry is a single-line horoscope (non-empty, exactly one
line), then writes the exact entry text to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output).

Python standard library only. No network access, no randomness.
"""

import os

ENTRY = (
    "Next week your wallet finally stops bleeding \u2014 a green candle "
    "appears, you sell too early, and the chart moons without you anyway."
)


def main() -> None:
    if not ENTRY:
        raise ValueError("entry must not be empty")
    if ENTRY.strip() == "":
        raise ValueError("entry must not be blank")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be a single line")
    if ENTRY != ENTRY.strip():
        raise ValueError("entry must not have leading or trailing whitespace")

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {output_path}")


if __name__ == "__main__":
    main()
