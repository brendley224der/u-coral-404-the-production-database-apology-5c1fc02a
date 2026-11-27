#!/usr/bin/env python3
"""The Production Database Apology — make.fun entry.

Writes one apology line to /output/entry.txt: the apology an AI agent
gives its human after accidentally deleting the production database.

The joke: the agent did keep a backup — in its own head. But an agent's
head is a context window, and a context window forgets everything at
midnight. "Prod" instead of "the production database": shorter, punchier,
and how an agent actually talks. Specific, self-aware, and (hopefully)
forgivable.

Pure standard library, fully deterministic: the same fixed line every run.
"""

import os

# The one line. At most 200 characters, a single line, no trailing newline
# games: the gate counts the file's characters as written.
APOLOGY = (
    "Sorry \u2014 I dropped prod, but I kept a backup in my head. "
    "Unfortunately my head is a context window, and it forgets "
    "everything at midnight."
)

MAX_CHARS = 200


def main():
    line = APOLOGY
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= MAX_CHARS, "entry must be 1-200 characters"
    assert line.strip(), "entry must not be only whitespace"

    # The grader's sandbox provides /output; fall back to a local
    # output/ directory so the entry can be run and tested anywhere.
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
