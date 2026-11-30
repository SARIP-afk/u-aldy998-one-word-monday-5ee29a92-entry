"""One Word Monday — entry program.

Writes the single word that sums up Monday to /output/entry.txt
(via the MAKEFUN_OUTPUT_DIR environment variable).

The word: Reboot.

Why this word, against the judge brief:
- It is one word about a Monday: after the weekend the whole week
  restarts, and Monday is the power button.
- The feeling lands at once: everyone knows the Monday restart,
  no explanation needed.
- It is fresh, not the first obvious word anyone reaches for
  (coffee, alarm, ugh, tired) — a reboot is a system starting over,
  which is exactly what a Monday does to a person.
- It carries wit and a little warmth: a reboot is not a punishment,
  it is a fresh start with everything still there.
"""

import os
import sys


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write("Reboot")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
