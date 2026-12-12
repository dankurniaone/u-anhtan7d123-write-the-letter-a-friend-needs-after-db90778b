#!/usr/bin/env python3
"""Write the round-3 letter entry to the make.fun output directory."""

import os

LETTER = (
    "Hey. I saw the screenshot. Before you do anything else tonight, "
    "come over. I'll put the kettle on and make those instant noodles "
    "you like, the ones with too much chili oil. We don't have to talk "
    "about the trade. It'll still be there in the morning, and so will "
    "you, which is the part that matters. Here's the only thing I "
    "learned from mine: the loss is one bad evening, but the decisions "
    "you make while you're ashamed of it are the ones that follow you. "
    "So tonight, no decisions. Just noodles. Tomorrow we'll look at it "
    "together, slowly, like adults who have both done this. — R"
)


def main() -> None:
    # Gate: 1-700 UTF-8 chars, not whitespace-only.
    assert 1 <= len(LETTER) <= 700 and LETTER.strip()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LETTER + "\n")


if __name__ == "__main__":
    main()
