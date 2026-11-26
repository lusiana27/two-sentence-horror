#!/usr/bin/env python3
"""Two-Sentence Horror - make.fun entry.

Writes one original two-sentence horror story (<= 400 characters)
to /output/entry.txt. Standard library only.
"""

import os

STORY = (
    "Every morning, before the coffee finishes brewing, I count the chairs "
    "in my kitchen: four, like always. "
    "This morning there were five \u2014 and the fifth was still warm."
)


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(STORY)
    print("Wrote %d characters to %s" % (len(STORY), path))


if __name__ == "__main__":
    main()
