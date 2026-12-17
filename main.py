"""Two Hours Late, One Perfect Excuse entry.

The text a worker sends the boss after waking up two hours late:
believable enough to send, ridiculous enough to land.
"""

import os

LINE = (
    "I'm so sorry — I woke up two hours late and have been negotiating "
    "with my alarm clock like it has legal counsel. Leaving now."
)

LIMIT = 180
WORD_LIMIT = 25


def check(line):
    # Gate is 1-180 UTF-8 characters and at most 25 words.
    if not line.strip() or "\n" in line or "\r" in line:
        raise ValueError("text must be one non-blank line")
    if len(line) > LIMIT:
        raise ValueError(f"text is {len(line)} chars, over {LIMIT}")
    if len(line.split()) > WORD_LIMIT:
        raise ValueError(f"text is over {WORD_LIMIT} words")


def main():
    check(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
