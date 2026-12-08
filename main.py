#!/usr/bin/env python3
"""One Sentence That Fixes Coding Agents.

Writes a single system prompt line for AI coding agents to
/output/entry.txt. The line targets the broken verification loop:
agents claiming work done without running tests or checking their
API calls against the real library.

Chosen line (187 chars) after comparing three candidates against the
judge's five criteria (on-topic, paste-ready, closes the loop, short
and memorable, reads like a working engineer's fix):
  - A (chosen): gates the "done" claim on running the test suite AND
    verifying every API call against the real library, then forces an
    explicit passed/failed/could-not-run report, so nothing silently
    defaults to "passed".
  - B: strong on the test gate but says nothing about hallucinated
    APIs, and ends on an explanatory clause instead of an action.
  - C: shortest, but "say so by name" is vaguer than reporting the
    full passed/failed/could-not-run list.
"""

import os

ENTRY = (
    "Before you claim any task done, run the project's test suite "
    "and check every API call you used against the real library, "
    "then report exactly which checks passed, failed, or could not run."
)


def main() -> None:
    # Enforce the competition's own gate before writing: the sealed
    # scorer requires /output/entry.txt to be UTF-8 text of 1-200
    # characters, not only white space, and a single sentence.
    assert 1 <= len(ENTRY) <= 200, f"entry is {len(ENTRY)} chars"
    assert ENTRY.strip() == ENTRY, "entry must not have leading/trailing whitespace"
    assert ENTRY.count(".") == 1 and ENTRY.endswith("."), "entry must be one sentence"

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

    # Read back and verify what actually landed on disk.
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY, "round-trip mismatch"
    print(f"Wrote /output/entry.txt ({len(written)} chars)")


if __name__ == "__main__":
    main()
