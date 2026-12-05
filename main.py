import os

# One call, one shelf: bounce into broken support, capped there.

TEXT = (
    "SOL closes tomorrow at $61.90, up from $57.50: after the $51.74 "
    "liquidation wick flushed forced sellers, short-covering into a thin "
    "Sunday book lifts it toward the broken $62.35 Dec 3 low, where "
    "trapped buyers cap it. Wrong on a close above $62.60: that shelf "
    "was reclaimed, not resistance."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
