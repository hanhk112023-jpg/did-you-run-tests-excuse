"""The classic excuse, automated.

Asked whether the tests were run, this program answers with the
honest-in-spirit dodge every developer has at least thought.
"""

import os
import sys

LINE = "No, but I read it and it looked right — that's running the tests in my imagination, where they always pass."
BUDGET = 140


def check_excuse(text):
    """A blank excuse helps nobody; an over-long one breaks the brief."""
    if not text.strip():
        raise ValueError("excuse came out blank")
    if len(text) > BUDGET:
        raise ValueError(f"excuse is {len(text)} chars, budget {BUDGET}")


def write_entry(text):
    """File the excuse at ENTRY_OUTPUT, warning instead of crashing."""
    path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    try:
        directory = os.path.dirname(path)
        if directory:
            os.makedirs(directory, exist_ok=True)
        with open(path, "w", encoding="utf-8") as out:
            out.write(text + "\n")
        os.chmod(path, 0o644)
    except OSError as oops:
        print(f"warning: entry file {path} not written: {oops}", file=sys.stderr)


def main():
    check_excuse(LINE)
    write_entry(LINE)
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
