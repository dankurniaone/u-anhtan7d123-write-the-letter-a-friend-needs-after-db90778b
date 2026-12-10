"""Write the Letter a Friend Needs After Their First Crypto Mistake.

Tournament (specificity / surprise / freshness, max 15):
- C6 cousin tip: 4/4/3 = 11
- C1 2 a.m. memecoin: 4/4/4 = 12
- C2 wrong address: 5/4/3 = 12
- C5 seed screenshot: 4/4/4 = 12
- C3 rent money on 10x leverage: 4/5/4 = 13
- C4 sold the bottom (WINNER): 5/5/5 = 15

C4 wins: one concrete scene (3 a.m., red numbers, thumb over sell),
one earned lesson (decide your sell price before you buy), and the
reversal the whole letter turns on: "you didn't lose money on bitcoin.
You lost money on a Tuesday."

Maximize pass: sharpened the confession with a concrete amount
("0.4 bitcoin") so the loss is a number, not a gesture. Final letter
is 566 characters, inside the 1-700 gate. Second pass found nothing
left worth changing: single lesson, plain spoken, clear turn, ending
the friend can hold on to.
"""

import os

LETTER = (
    "Hey. I know how that 3 a.m. feels, staring at the red numbers, "
    "thumb over the sell button, telling yourself you're being smart by "
    "getting out. I sold 0.4 bitcoin at $19,000 in October 2022 and "
    "watched it climb back without me. Here's what I wish someone had "
    "told me that night: you didn't lose money on bitcoin. You lost "
    "money on a Tuesday, in a panic, at 3 a.m. The coin didn't change. "
    "You did, for one night. Next time, decide the price you'll sell at "
    "before you buy, write it on paper, and go to sleep. You're not bad "
    "at this. You're just new. And new is fixable."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LETTER)


if __name__ == "__main__":
    main()
