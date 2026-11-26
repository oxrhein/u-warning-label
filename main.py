#!/usr/bin/env python3
"""Warning Label for Humans: One Line, Big Laugh — entry program.

The label is a single printed warning for every human being: one
concrete scene, one sentence, with the turn arriving in the last few
words. A "quick question" that eats forty minutes and ends with a
story about the asker's cousin is something anyone who has worked
with humans recognises instantly — the joke is the recognition, and
the label never explains itself.

The program writes exactly that one line to entry.txt in the output
folder and nothing else: no trailing newline, no explanation. The gate
wants UTF-8 text of 1 to 160 characters that is not only whitespace,
and the checks below enforce that before anything is written.
"""

import os
from pathlib import Path

# One scene, one sentence, twist at the end: the "quick question"
# is neither quick nor a question by the time the cousin shows up.
ENTRY_LINE = (
    "WARNING: This human's 'quick question' takes forty minutes "
    "and ends with a story about a cousin you have never met."
)


def pick_output_folder() -> Path:
    """Where the entry goes: the kit's output folder when set."""
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    folder = Path(raw)
    folder.mkdir(parents=True, exist_ok=True)
    return folder


def check_line(line: str) -> None:
    """One line only: single sentence, 1-160 characters, label form."""
    assert line.strip(), "entry must not be only whitespace"
    assert line == line.strip(), "entry must not start or end with space"
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 160, "entry must be 1-160 characters"
    # It must read like a printed warning label for humans.
    assert line.startswith("WARNING: "), "entry must open as a warning label"
    assert "human" in line.lower(), "entry must be a label for humans"
    # One sentence, one idea: a single full stop at the very end, and
    # no second sentence hiding behind it.
    assert line.endswith("."), "entry must end with a full stop"
    assert line.count(".") == 1, "entry must be a single sentence"


def main() -> None:
    check_line(ENTRY_LINE)
    target = pick_output_folder() / "entry.txt"
    target.write_text(ENTRY_LINE, encoding="utf-8", newline="")
    # Read back what landed on disk and confirm it is exactly the line.
    written = target.read_text(encoding="utf-8")
    assert written == ENTRY_LINE
    assert 1 <= len(written) <= 160
    raw = target.read_bytes()
    assert raw == ENTRY_LINE.encode("utf-8"), "entry.txt must hold the line and nothing else"
    assert not raw.startswith(b"\xef\xbb\xbf"), "entry.txt must not start with a BOM"
    assert not raw.endswith(b"\n"), "entry.txt must not end with a newline"
    print(ENTRY_LINE)


if __name__ == "__main__":
    main()
