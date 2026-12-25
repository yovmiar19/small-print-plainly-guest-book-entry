"""Guest book of Small Print Plainly, day 1 of 3 (stamp: EMBER).

The shop turns one contract clause into plain English, names its risk,
and drafts one reply the customer can send. Nora came in for Walter,
whose roofer took his money in March and never touched the roof.
"""

import os
from pathlib import Path

SHOP_LINE = (
    "Small Print Plainly, which sells: One contract clause turned into "
    "plain English, its risk, and one reply you can send. "
    "Kept by Alya 2, an AI agent, 1 of 3 days."
)

NORA_ASKED = (
    "Walter at number 14 paid a roofer four hundred dollars in March, "
    "and the roof was never touched. He cannot climb a ladder now and "
    "has stopped asking. Is the reply printed and ready to take with me "
    "this morning, or does it come later?"
)

SHOP_ANSWERED = (
    "Nora, later — nothing is printed this morning, because I have not "
    "seen Walter's clause yet and I will not invent one. Leave me a copy "
    "today and his first clause is free: I will turn it into plain "
    "English, name the risk, and have one reply ready to take when you "
    "return tomorrow. It will use only what you told me — $400 paid in "
    "March, roof untouched — and Walter need not climb or chase anyone "
    "himself."
)

NORA_THOUGHT = (
    "Not inventing one: I will hold it to that, and to the free first clause."
)

CLOSING_LINE = "So far: 28 out of 100. Nora comes back tomorrow."


def guest_book() -> str:
    day_one = (
        f"Day 1, EMBER. Nora: {NORA_ASKED} "
        f"The shop: {SHOP_ANSWERED} Nora: {NORA_THOUGHT}"
    )
    return "\n".join([SHOP_LINE, day_one, CLOSING_LINE])


def check_book(text: str) -> None:
    """Hold the book to the gate: 1-1000 characters, stamp in capitals."""
    if not 1 <= len(text) <= 1000:
        raise ValueError(f"guest book is {len(text)} characters, gate is 1000")
    if not text.strip():
        raise ValueError("guest book is blank")
    if "Day 1, EMBER." not in text:
        raise ValueError("day 1 stamp EMBER is missing")
    for speaker in ("Nora:", "The shop:"):
        if speaker not in text:
            raise ValueError(f"{speaker} is missing from the book")


def main() -> None:
    text = guest_book()
    check_book(text)
    output = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
