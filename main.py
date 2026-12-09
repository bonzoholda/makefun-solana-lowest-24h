"""make.fun bounty: Prediction: Solana's Lowest Price in the Next 24 Hours.

Writes one line of text to /output/entry.txt (1-280 characters, UTF-8).
The line leads with the predicted 24h low, then one clause of reasoning;
the price is the call, the clause is the justification.
"""

import os

ENTRY = (
    "$57.90 \u2014 SOL tags a fresh low under $58.70 overnight as Fed-hike nerves drain the bounce, then buyers defend the $57 shelf into the close."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
