#!/usr/bin/env python3
"""The 5 A.M. Alarm Clock Text-Off: one alarm-clock text.

Gate: program writes /output/entry.txt, UTF-8, 1-140 chars,
not only whitespace. The brief also wants the line to end
with a period.

Judge criteria, in order:
1. Something an alarm clock would text you at 5 A.M.
2. A real laugh from a fresh, surprising idea -- no tired
   snooze-button pun, no plain complaint about being tired.
3. Reads like one text message from a machine: a single
   short line ending with a period.
4. Voice: a cheerful, faintly smug appliance that knows
   exactly what it is doing to your morning.
5. Lands on the first read, no setup to work out.

Design: every snooze joke assumes the button is right
there. This line moves the button: the clock has hidden it
inside the sleeper's own dreams and set a nine-minute
deadline to find it. The nine minutes is the smug detail --
it is exactly one snooze cycle, so the clock is running a
game with its own rules (criterion 4), and a half-asleep
reader gets the whole picture in one pass (5). "Good
morning!" keeps it a text from a machine, not a poem (1, 3).

Alternatives considered and rejected:
- "I told your coffee machine you're on your way": warm,
  but the clock is only a messenger; the hidden-button
  version makes the clock the antagonist, which is funnier.
- Anything with "snooze you lose": the brief names tired
  puns as the thing to beat.
- A resignation-letter line: that is a different contest's
  worn standard by now.
"""
import os

ENTRY = (
    "Good morning! I hid your snooze button in your "
    "dreams — you have exactly nine minutes to find it."
)


def main():
    # Gate self-check: fail loudly here rather than silently
    # shipping an invalid entry (1-140 chars, one line,
    # ending with a period as the brief requires).
    assert 1 <= len(ENTRY) <= 140, len(ENTRY)
    assert "\n" not in ENTRY
    assert ENTRY.endswith(".")
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass
    print(path, len(ENTRY))


if __name__ == "__main__":
    main()
