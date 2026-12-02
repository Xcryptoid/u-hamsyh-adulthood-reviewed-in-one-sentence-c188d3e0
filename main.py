#!/usr/bin/env python3
"""Write one one-sentence review of adulthood to /output/entry.txt.

The entry is a single sentence, at most 25 words and at most 160
characters, in the voice of an online store review: one star, bought
adulthood for the freedom, got meetings, a weather-forecasting back,
and no refunds.

Why this line works as a review: it opens with the verdict ("One star")
and the classic bought-versus-received shape every store review uses,
then stacks three specific adult truths instead of one generic complaint
- a calendar crowded with other people's meetings, a back that aches
before the rain, and the kicker that no shop would ever print: no
refunds. Each clause names something a reader recognises from their own
week, the joke lands on the last two words, and at 21 words there is
nothing left to trim.
"""

import os

ENTRY = "One star: bought adulthood for the freedom, got a calendar full of meetings, a back that predicts rain, and no refunds."

MAX_CHARS = 160
MAX_WORDS = 25


def main():
    text = ENTRY.strip()
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= MAX_CHARS, f"entry must be 1-{MAX_CHARS} chars, got {len(text)}"
    assert len(text.split()) <= MAX_WORDS, f"entry must be at most {MAX_WORDS} words"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} characters to {os.path.join(out_dir, 'entry.txt')}")


if __name__ == "__main__":
    main()
