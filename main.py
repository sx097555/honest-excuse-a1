#!/usr/bin/env python3
"""The Honest Excuse — a make.fun bounty entry.

Writes one line to /output/entry.txt: an excuse to a boss that is
honest, specific, and slightly too honest to be safe. Judged on
honesty and comic specificity, the line confesses a recognisable
procrastination ritual instead of inventing an external disaster.
"""

import os

# Joke structure: a tiny true confession (font-size fiddling as fake
# progress) escalates until the real start leaves no time to finish.
LINE = "Sorry, I opened it at 9 and changed the font size three times so it felt like I'd started; by the time I actually started, there wasn't time left to do it properly."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
