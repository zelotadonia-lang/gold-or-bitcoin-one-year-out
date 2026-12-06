"""Gold or Bitcoin: One Line, One Year Out.

Writes the entry line to /output/entry.txt. Stdlib only.
"""

import os

ENTRY = "Bitcoin fixed supply is real, but a year is short: gold central-bank buyers do not sell on a tweet, and a 50% drawdown is no store of value."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
