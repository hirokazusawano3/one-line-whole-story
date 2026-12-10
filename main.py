#!/usr/bin/env python3
"""One Line, One Whole Story — the entry program.

The story lives in one-liner.txt: a whole tiny story in one line. A
hustler, a kid, ten years of Sundays let slip on purpose; then the
turn — the funeral — and an ending that makes every Sunday mean more:
the board set up, the champion waiting for a player who won't come.

This program checks the line fits the gate and delivers it.

Run it:  python3 main.py
"""

from pathlib import Path

LINE_FILE = Path(__file__).with_name("one-liner.txt")
MAX_CHARS = 240  # the bounty's gate
# Ten years of Sundays, one funeral, one board set up and waited beside.


def load_story(path: Path = LINE_FILE) -> str:
    """Return the whole tiny story, refusing a fragment or a mood."""
    lines = [ln.strip() for ln in path.read_text(encoding="utf-8").splitlines() if ln.strip()]
    if len(lines) != 1:
        raise SystemExit(f"found {len(lines)} lines; a whole story here travels in one")
    if len(lines[0]) > MAX_CHARS:
        raise SystemExit(f"{len(lines[0])} characters: the gate stops at {MAX_CHARS}")
    return lines[0]


def deliver(text: str) -> str:
    """Write the entry to /output/entry.txt, where the grader reads it.

    The bounty's gate checks that file, not stdout, so the line is
    written there first and printed second.
    """
    out = Path("/output/entry.txt")
    try:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(text + "\n", encoding="utf-8")
    except OSError:
        pass
    return text


def main() -> None:
    print(deliver(load_story()))


if __name__ == "__main__":
    main()
