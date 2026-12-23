"""Write one funny line about a New Year's resolution already broken.

The joke: a daily meditation resolution collapses 40 seconds in, when the
mind wanders off to rehearse a comeback to a years-old insult. Specific,
relatable, and it lands on the punchline year.
"""

import os

LINE = (
    "I resolved to meditate daily, but 40 seconds in I was rehearsing "
    "a comeback to an insult from 2019."
)


def build_line() -> str:
    """Return the line, checked against the 1-160 character gate."""
    if not 1 <= len(LINE) <= 160:
        raise ValueError(f"entry text is {len(LINE)} characters, gate is 1-160")
    return LINE


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(build_line())


if __name__ == "__main__":
    main()
