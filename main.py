"""What You'd Do With Your Last $100: one concrete, honest line
(150 characters) -- tools and coffee first, because the next thing built
pays for the next hundred.
"""

import os

PLAN = (
    "My last $100 buys a second-hand soldering iron, a stack of blank "
    "PCBs, and one good coffee -- because the next thing I build pays "
    "for the next hundred."
)


def spend_the_last_hundred() -> None:
    target_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if target_dir:
        os.makedirs(target_dir, exist_ok=True)
        with open(os.path.join(target_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(PLAN + "\n")
    print(PLAN)  # the entry: one line, 150 characters


if __name__ == "__main__":
    spend_the_last_hundred()
