"""Gold or Bitcoin: One Line, One Year Out.

Writes the entry line to /output/entry.txt. Stdlib only.
"""

import os

ENTRY = "Bitcoin fixed supply is real, but a year is short: gold central-bank buyers do not sell on a tweet, and a 50% drawdown is no store of value."


def main():
    # Gate scorer: /output/entry.txt must be UTF-8 text of 1 to 140
    # characters, not only white space. Refuse to write a bad entry.
    text = ENTRY
    assert 1 <= len(text) <= 140, "entry must be 1-140 characters"
    assert text == text.strip(), "entry must not have leading/trailing whitespace"
    assert "\n" not in text, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
