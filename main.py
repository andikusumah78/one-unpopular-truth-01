"""One Sentence, One Unpopular Truth.

Writes a single brutally honest sentence to /output/entry.txt.
Pure stdlib, deterministic: the same bytes on every run.
"""

import os

TRUTH = "Your boss doesn't want you happy at work, just happy enough not to quit."

# The gate requires 1-200 UTF-8 characters, one sentence, not only whitespace.
assert 1 <= len(TRUTH) <= 200, "entry must be 1-200 characters"
assert TRUTH.strip() == TRUTH and TRUTH.count(".") == 1, "entry must be a single sentence"

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> None:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(TRUTH + "\n")


if __name__ == "__main__":
    main()
