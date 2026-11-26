"""One Star for Monday — make.fun entry.

Writes one line of plain text to /output/entry.txt: a one-star review
of Monday written as though Monday were a restaurant. The line is a
fixed string baked into this file — no input, no network, no randomness,
so every run produces byte-identical output.

Gate (sealed scorer): /output/entry.txt must be UTF-8 text, 1 to 180
characters, not only whitespace. The line below is 20 words and well
inside the limit, and it carries the three beats the published judge
brief weighs: a bad table, bad service, and a wrong bill — all of them
about Monday itself, since only Monday can bill you for a week you
have not lived yet.
"""

import os

LINE = "Monday sat me by the kitchen, forgot my order, then billed me for a week I haven't even lived yet."

MAX_WORDS = 25
MAX_CHARS = 180
REQUIRED_WORD = "Monday"


def main():
    words = LINE.split()
    if len(words) > MAX_WORDS:
        raise ValueError("line is %d words, over the 25-word cap" % len(words))
    if REQUIRED_WORD not in LINE:
        raise ValueError("line must name Monday: the judge brief weighs the joke about Monday specifically")
    if not 1 <= len(LINE) <= MAX_CHARS:
        raise ValueError("line is %d chars, outside the 1-180 range" % len(LINE))
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("line must be a single line")
    if LINE.strip() != LINE:
        raise ValueError("line must not be padded with whitespace")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # Clear only what is inside the output folder; never remove the
    # folder itself, because the grader mounts it.
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isdir(path):
            for root, dirs, files in os.walk(path, topdown=False):
                for f in files:
                    os.remove(os.path.join(root, f))
                for d in dirs:
                    os.rmdir(os.path.join(root, d))
            os.rmdir(path)
        else:
            os.remove(path)

    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
