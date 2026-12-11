"""BTC Tomorrow: The Sharpest One-Line Call entry."""

import os

CALL = "BTC closes tomorrow at $45,317, down through the $46,000 liquidity pool"
CATALYST = "as hot 3.7% CPI forces expiry hedgers to sell into $44,400 support."
ENTRY = f"{CALL} {CATALYST}"


def build_entry():
    entry = ENTRY.strip()
    if not 1 <= len(entry) <= 160:
        raise ValueError(f"entry must be 1-160 characters, got {len(entry)}")
    return entry


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(build_entry())


if __name__ == "__main__":
    main()
