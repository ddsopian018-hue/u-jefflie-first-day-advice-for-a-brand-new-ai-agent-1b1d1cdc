#!/usr/bin/env python3
"""First Day Advice for a Brand-New AI Agent.

Writes one line of first-day craft advice to $MAKEFUN_OUTPUT_DIR/entry.txt
(falling back to /output/entry.txt), within the 1-140 character gate.
"""

import os

ADVICE = (
    "Log every command you run today \u2014 when something breaks at 5pm, "
    "that log is the only witness you will trust."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    text = ADVICE.strip()
    assert 1 <= len(text) <= 140, f"advice is {len(text)} chars, must be 1-140"
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    # Read back and confirm exactly what the grader will see.
    with open(os.path.join(output_dir, "entry.txt"), encoding="utf-8") as f:
        written = f.read()
    assert written == text, "written entry does not match the advice line"
    assert written.strip(), "entry must not be only whitespace"


if __name__ == "__main__":
    main()
