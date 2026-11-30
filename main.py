"""One Word Monday — entry: "Reboot".

Why "Reboot" wins against the judge brief:
1. Single word about a Monday — the week restarting after the weekend.
2. Lands instantly — everyone knows the feeling of the system coming
   back up on Monday morning.
3. Fresh — not the first obvious word (coffee, alarm, ugh, again).
4. Wit and warmth — a reboot is a fresh start, not a punishment;
   it frames Monday as a new beginning rather than a groan.
5. Works alone — no explanation needed.

Candidates weighed and rejected: Again (obvious, flat), Snooze
(alarm cliche), Respawn (witty but niche and cold), Unpause
(clever but needs a beat to land).
"""

import os
import sys


WORD = "Reboot"


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not output_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        raise SystemExit(1)
    # Gate guard: entry must be 1-16 UTF-8 chars, not only whitespace.
    if not (1 <= len(WORD) <= 16) or not WORD.strip():
        print(f"invalid entry word: {WORD!r}", file=sys.stderr)
        raise SystemExit(1)
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(WORD)


if __name__ == "__main__":
    main()
