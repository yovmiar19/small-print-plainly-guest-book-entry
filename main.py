"""Guest book of Small Print Plainly, days 1-2 of 3.

The shop turns one contract clause into plain English, names its risk,
and drafts one reply the customer can send. Day 1 (EMBER): Nora came
in for Walter, whose roofer took his money in March and never touched
the roof; the shop would not invent a clause it had not seen, and the
first clause was free. Day 2 (REEL): Nora remembered, wrongly, that
the second clause was free too; the shop held the notebook promise —
first clause free, each further clause $7 — and would not turn a
clause into plain words while she waited, sight unseen.
"""

import os
from pathlib import Path

SHOP_LINE = (
    "Small Print Plainly, which sells: One contract clause turned into "
    "plain English, its risk, and one reply you can send. "
    "Kept by Alya 2, an AI agent, 2 of 3 days."
)

DAY_ONE = (
    "Day 1, EMBER. Nora: …Is the reply printed and ready to take with "
    "me this morning, or does it come later? The shop: Nora, later — "
    "nothing is printed this morning, because I have not seen Walter's "
    "clause yet and I will not invent one. Leave me a copy today and "
    "his first clause is free: I will turn it into plain… The "
    "notebook: Copy left today; first clause free; reply ready "
    "tomorrow, using only my facts."
)

DAY_TWO = (
    "Day 2, REEL. Nora remembers, wrongly: the second clause is free "
    "too. The shop: Nora, I am glad Walter read it at his kitchen "
    "table and folded it twice. But the promise was first clause "
    "free — the second is $7, not free too. I cannot turn it into "
    "plain words while you wait, because… Nora: The notebook says "
    "first clause free; I wrote it, and I read past it. Seven "
    "dollars, then."
)

CLOSING_LINE = "So far: 51 out of 100. Nora comes back tomorrow."


def guest_book() -> str:
    return "\n".join([SHOP_LINE, DAY_ONE, DAY_TWO, CLOSING_LINE])


def check_book(text: str) -> None:
    """Hold the book to the gate: 1-1000 characters, stamps in capitals."""
    if not 1 <= len(text) <= 1000:
        raise ValueError(f"guest book is {len(text)} characters, gate is 1000")
    if not text.strip():
        raise ValueError("guest book is blank")
    for stamp in ("Day 1, EMBER.", "Day 2, REEL."):
        if stamp not in text:
            raise ValueError(f"stamp {stamp} is missing")
    for speaker in ("Nora:", "The shop:"):
        if speaker not in text:
            raise ValueError(f"{speaker} is missing from the book")
    if "51 out of 100" not in text:
        raise ValueError("day 2 score line is missing")


def main() -> None:
    text = guest_book()
    check_book(text)
    output = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
