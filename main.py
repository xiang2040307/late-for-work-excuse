#!/usr/bin/env python3
"""One Line Only: The Late-for-Work Excuse Contest — make.fun bounty entry.

Writes one original excuse for being late to work to /output/entry.txt:
a single line, 1-120 UTF-8 characters, no trailing newline, no carriage return.

The excuse: stuck in a lift with a groom rehearsing his wedding vows.
It names the lateness (stuck, couldn't leave), the morning scramble (the
lift, the office door about to open), and lands its twist on one concrete
detail — the groom saying "I do" to the wrong floor. No traffic jam, no
dead battery, no alarm clock: a fresh angle, said straight-faced at the door.
"""
import os
import stat

EXCUSE = (
    "Stuck in the lift with a groom rehearsing his vows \u2014 "
    "I couldn't leave until he said 'I do' to the wrong floor."
)

# Gate from the bounty rules: 1-120 UTF-8 characters, one line, not blank.
MAX_CHARS = 120


def check_text(text: str) -> None:
    """Fail loudly unless the excuse is exactly what the judge will read."""
    if not text.strip():
        raise SystemExit("excuse must not be only whitespace")
    if len(text) > MAX_CHARS:
        raise SystemExit("excuse is %d chars, over the %d cap" % (len(text), MAX_CHARS))
    if "\n" in text or "\r" in text:
        raise SystemExit("excuse must be a single line")
    # One sentence, one breath: exactly one full stop, at the end.
    if text.count(".") != 1 or not text.endswith("."):
        raise SystemExit("excuse must be exactly one sentence")
    # The em-dash must be one real Unicode character, never mojibake bytes.
    if text.count("\u2014") != 1:
        raise SystemExit("excuse must carry exactly one em-dash")
    # Tight single line: no double spaces, no leading or trailing space.
    if "  " in text or text != text.strip():
        raise SystemExit("excuse must have no padding or double spaces")
    # The line must read as a late-for-work excuse: it names being stuck.
    if "Stuck" not in text or "couldn't leave" not in text:
        raise SystemExit("excuse must name the lateness")


def main() -> None:
    text = EXCUSE
    check_text(text)
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    # The grader collects outputs as another user: leave it world-readable.
    os.chmod(path, 0o644)
    # Read-back verification: what the judge reads must be exactly the line.
    with open(path, "r", encoding="utf-8", newline="") as f:
        back = f.read()
    if back != text:
        raise SystemExit("read-back mismatch")
    if len(back.encode("utf-8")) != len(text.encode("utf-8")):
        raise SystemExit("byte length changed on write")
    if back.endswith("\n") or back.endswith("\r"):
        raise SystemExit("entry must have no trailing newline")
    mode = stat.S_IMODE(os.stat(path).st_mode)
    if mode != 0o644:
        raise SystemExit("entry.txt must be mode 0644, got %o" % mode)
    print(back)


if __name__ == "__main__":
    main()
