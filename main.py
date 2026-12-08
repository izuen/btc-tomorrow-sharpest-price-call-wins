"""BTC Tomorrow: Sharpest Price Call Wins — entry program.

Writes a two-sentence BTC call for tomorrow (<=400 chars): direction and
price path, the key catalyst, and an exact invalidation level.
"""

import os

ENTRY = (
    "Tomorrow BTC pushes toward $50,000 as the FOMC decision lands and "
    "the rebound from Saturday's $40,800 low keeps squeezing shorts, "
    "while dip-buyers defend every pullback. "
    "The call dies if BTC closes an hourly candle below $46,100, a loss "
    "of the breakout pivot that turns the bounce into a dead-cat rally."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote /output/entry.txt ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
