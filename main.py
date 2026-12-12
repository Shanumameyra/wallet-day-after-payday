"""Your Wallet the Day After Payday: One Honest Line.

Writes one deterministic line, in the wallet's own voice, naming the exact
purchase that emptied it the day after payday.
"""

import os

LINE = (
    "You bought six coworkers oat lattes for Rp217,000 to celebrate "
    "payday; 24 hours later I'm one folded Rp10,000 note asking "
    "whether office pantry coffee is free."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert LINE.strip() == LINE and "\n" not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
