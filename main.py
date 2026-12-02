"""Write a one-sentence product review of adulthood.

The entry is a single-line, star-rated review of being an adult,
written in the voice of an online store review. This program writes
that exact line to /output/entry.txt as UTF-8 text with no trailing
newline, ready for the make.fun bounty gate to check.
"""

import os

ENTRY = "★★☆☆☆ Adulthood: the free trial ends at 18, the subscription renews forever, and customer service never picks up."
# The line is written verbatim: no trailing newline, no extra whitespace.


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
