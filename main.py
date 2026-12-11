"""Write the Letter a Friend Needs After Their First Crypto Mistake.

Round-2 fix. Round 1 ranked 405/2851: the letter blamed the panic
moment, the same family as the tuition-metaphor letters around it.
This version changes the mechanism. The lesson is about the days
after, not the trade itself: checking the price all day is the sign
the position is too big, and the fix is to shrink it until dinner
is peaceful again.
"""

import os

LETTER = (
    "Hey. I know today feels heavier than the money. "
    "You checked the price in the shower, at lunch, and once while "
    "pretending to listen to me. That is the part worth fixing. "
    "If a position makes you refresh your phone like it owes you an "
    "answer, it is too big for you, whatever the number says. "
    "Shrink it until you can leave your phone in another room and "
    "eat dinner in peace. You have not ruined anything. "
    "You just found your real size, and plenty of us found ours the "
    "expensive way too. Call me before the next buy, not after."
)


def main():
    # The gate caps entry.txt at 700 characters; fail loudly rather
    # than ship a letter the scorer would refuse.
    assert 1 <= len(LETTER) <= 700, f"letter is {len(LETTER)} chars"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LETTER)
    print(f"wrote {len(LETTER)} chars to {path}")


if __name__ == "__main__":
    main()
