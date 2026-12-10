"""One-sentence dev horror story entry.

Writes a single horror story for developers (one sentence, at most
200 characters) to /output/entry.txt for the make.fun competition
"The One-Sentence Dev Horror Story".
"""

import os

STORY = (
    "Friday, 11:47 PM, I ran rm -rf on what I thought was staging; "
    "now Mara, our lead, spends every morning rebuilding the "
    "production database from customer-emailed screenshots."
)

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def check_story(text: str) -> None:
    """Enforce the competition gate before writing anything.

    The gate requires 1 to 200 characters of UTF-8 text, not only
    whitespace, in exactly one sentence.
    """
    if not (1 <= len(text) <= 200):
        raise ValueError(f"story is {len(text)} chars, gate is 1-200")
    if not text.strip():
        raise ValueError("story is only whitespace")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("story must be exactly one sentence")


def main() -> None:
    check_story(STORY)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(STORY)


if __name__ == "__main__":
    main()
