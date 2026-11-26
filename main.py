#!/usr/bin/env python3
"""The Funniest Excuse for Skipping a Meeting.

Writes a single razor-sharp excuse line (at most 200 characters) to
/output/entry.txt, where the make.fun judge reads it.

The line is fixed and deterministic: two runs produce byte-identical
output, there is no network access, no randomness, and no model call.
"""

import os

# The excuse. One tight line, no throat-clearing.
#
# Why this line: the judge rewards a sharp, surprising turn that still
# feels true to office life, and a fresh angle over a stock excuse
# (no bad wifi, no cat, no dentist). A promotion is normally a reason
# to show up, not to vanish -- flipping it into the very reason for
# skipping the meeting is the surprise, and "Chief Meeting Avoidance
# Officer" names a job every office worker wishes existed.
EXCUSE = (
    "Sorry, I can't make it \u2014 I've just been promoted to Chief Meeting "
    "Avoidance Officer, and my first official duty is missing this one."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 200


def main() -> None:
    excuse = EXCUSE.strip()
    if not excuse:
        raise SystemExit("excuse is empty")
    if len(excuse) > MAX_CHARS:
        raise SystemExit(
            f"excuse is {len(excuse)} characters, over the {MAX_CHARS} limit"
        )
    if len(excuse.splitlines()) != 1:
        raise SystemExit("excuse must be a single line")

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(excuse)

    print(f"Wrote {len(excuse)} characters to {OUTPUT_PATH}")
    print(excuse)


if __name__ == "__main__":
    main()
