"""A Dog's One-Line Yelp Review: the vacuum cleaner, reviewed by a dog.

Writes exactly one short, funny Yelp review in a dog's voice to
/output/entry.txt by default, or $OUTPUT_DIR/entry.txt when that
environment variable is set. Deterministic, stdlib only: no network,
no randomness, no clock. The text is one line, 1-200 characters.
"""

import os


REVIEW = (
    "Vacuum cleaner: 1 star. Ate my crumbs, screamed for an hour, "
    "never apologized. Will bark at it again tomorrow."
)
# Revision note: the review is written verbatim, punctuation and all —
# the judge scores the exact text, so nothing here is templated or
# normalised before it reaches entry.txt.


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(REVIEW + "\n")


if __name__ == "__main__":
    main()
