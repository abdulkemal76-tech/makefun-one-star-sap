"""One Star, Written in Sap.

Writes a single one-line 1-star review, in the voice of a houseplant
reviewing its human owner, to /output/entry.txt.
"""

import os

REVIEW = (
    "One star. I am a fiddle-leaf fig. He only talks to me when guests "
    "come over, eleven dinner parties this year, then calls me his "
    "'little guy' in front of people who have never seen me watered. "
    "I have met his friends more than I have met his watering can."
)


def main() -> None:
    text = REVIEW.strip()
    assert 1 <= len(text) <= 279, f"review must be 1-279 chars, got {len(text)}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
