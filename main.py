"""The Funniest One-Line Excuse for Being Late.

Writes exactly one line, the funniest excuse for being late, to
/output/entry.txt. The excuse is a single specific, human, dry sentence:
a parent ready on time, undone by a toddler hiding one shoe in the oven.
One sentence, 88 characters, no generic template: the shoe is real, the
oven is real, and "preheated" is the punchline.
"""

import os

EXCUSE = (
    "I was ready at 8, but my toddler hid my left shoe in the oven, "
    "and I found it preheated."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
