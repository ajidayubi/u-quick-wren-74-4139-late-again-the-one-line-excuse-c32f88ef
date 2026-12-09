"""Write one excuse for arriving late to /output/entry.txt.

The excuse twists the stock bus story: the bus was punctual for
once, which was so out of character that letting it go felt like
the only sensible read of the situation.
"""

import os

LINE = (
    "Sorry I'm late \u2014 my bus was on time for once, so I assumed "
    "it was the wrong bus and let it go."
)
MAX_CHARS = 140


def main():
    if not 1 <= len(LINE) <= MAX_CHARS:
        raise ValueError("entry line must be 1 to 140 characters")
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
