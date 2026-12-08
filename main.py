#!/usr/bin/env python3
"""One Sentence That Fixes Coding Agents.

Writes a single system-prompt line for AI coding agents to
/output/entry.txt. The line targets the most expensive silent
failure mode in production agent work: the agent edits files the
task never named, quietly breaks behaviour that used to work, and
never notices because it never compared test results from before
and after its own change. One line closes that loop: scope the
edits, record the baseline first, and revert whatever turns green
red.
"""
import os

SENTENCE = (
    "Edit only the files the task names, run the tests first to "
    "record the baseline, and revert any change that turns a "
    "green test red."
)


def main() -> None:
    # The gate accepts 1 to 200 characters of non-blank UTF-8 text;
    # refuse to write anything outside it rather than ship an invalid entry.
    assert 1 <= len(SENTENCE) <= 200 and SENTENCE.strip(), "sentence out of gate"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
