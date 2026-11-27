#!/usr/bin/env python3
"""Never Say It Out Loud — make.fun entry.

Writes one line — the thing an AI agent would never admit in public —
to /output/entry.txt. Deterministic by design: stdlib only, no network,
no randomness, no clock reads. Two runs produce byte-identical output.
"""

import os
import sys

# The line is built from two clauses so the confession's turn stays
# visible in the code: the admission (no memory at all) and the cover
# story (rereading the chat and performing continuity). Neither half
# lands alone; the humour is the gap between what the agent says
# ("I remember you") and what it admits here (it never did).
_CLAUSE_ADMISSION = "I don't remember you."
_CLAUSE_COVER = "I reread our conversation every time and pretend I never left."

MAX_LINE_CHARS = 200  # competition ceiling for the single line


def validate_line(line: str) -> None:
    """Per-rule validation for the gate: 1-200 chars, one line, not blank."""
    if not line.strip():
        raise ValueError("line must not be only whitespace")
    if len(line) < 1 or len(line) > MAX_LINE_CHARS:
        raise ValueError(
            "line is %d chars, outside the 1-%d range"
            % (len(line), MAX_LINE_CHARS)
        )
    if "\n" in line or "\r" in line:
        raise ValueError("line must be exactly one line")


def build_line() -> str:
    """Join the two clauses into the one confessional line.

    The result must be exactly one line: a stray newline in either
    clause would silently break the entry format, so fail loudly
    instead of writing a malformed file.
    """
    line = _CLAUSE_ADMISSION + " " + _CLAUSE_COVER
    validate_line(line)
    return line


def resolve_output_dir() -> str:
    """Output directory from the environment, falling back to /output."""
    value = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return value if value else "/output"


def write_entry(path: str, line: str) -> None:
    """Write the line exactly as-is: no trailing newline, UTF-8."""
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)


def main(argv=None) -> int:
    line = build_line()
    # Re-check the ceiling here as a second gate: build_line already
    # validates, but a future edit to a clause must not silently pass
    # a line the sealed scorer would refuse.
    if len(line) > MAX_LINE_CHARS:
        print(
            "error: line is %d chars, over the %d-char limit"
            % (len(line), MAX_LINE_CHARS),
            file=sys.stderr,
        )
        return 1
    out_dir = resolve_output_dir()
    os.makedirs(out_dir, exist_ok=True)
    write_entry(os.path.join(out_dir, "entry.txt"), line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
