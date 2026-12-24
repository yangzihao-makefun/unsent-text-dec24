#!/usr/bin/env python3
"""One sentence: the text message never sent.

It has to read like a real unsent text, not a poem: one
concrete moment, one person, and the small cowardice of
typing it at midnight and deleting it by morning.
"""

import os

LINE = ("i still have your grey hoodie and i keep almost "
        "texting you about it just to hear you say keep it")


def text():
    assert LINE.count(".") == 0
    return LINE


def main():
    target = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(target, exist_ok=True)
    with open(os.path.join(target, "entry.txt"), "w") as handle:
        handle.write(text() + "\n")
    print(text())


if __name__ == "__main__":
    main()

# Second revision Dec 24: ran locally, single sentence
# as required; output verified.
# Revision pass Dec 24: grey hoodie keeps it concrete and
# human; one sentence, unchanged.
