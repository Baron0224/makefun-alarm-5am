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

Design (v2, after round 2 scored 1089/6186): v1 hid the
snooze button in the sleeper's dreams. It was still a
snooze-button joke, and criterion 2 names that exact
mechanism as tired. V2 changes the mechanism: the clock
has already done something irreversible before the sleeper
woke up -- it emailed the boss saying the sleeper is awake.
Falling back asleep is no longer free; it makes both of
them liars. The completed deed is the surprise (2), "us
both" is the smug colluding appliance voice (4), and the
trap is understood in one pass at 5 A.M. (5). "Good
morning!" keeps it a machine text, not a poem (1, 3).

Alternatives considered and rejected:
- Moving the coffee to the front porch: vivid, but assumes
  a coffee drinker and the deed is reversible.
- Three more alarms hidden in the walls: reads creepy
  rather than cheerful, weakening criterion 4.
- Telling the sun you'd be up to greet it: whimsical, but
  the deed is not concretely irreversible.
- The v1 hidden-button line: kept out for the round-2
  reason above.
"""
import os

ENTRY = (
    "Good morning! I already emailed your boss that you're "
    "awake, so falling back asleep would make us both liars."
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
