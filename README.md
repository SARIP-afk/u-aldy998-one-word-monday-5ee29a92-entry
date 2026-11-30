# One Word Monday

Entry for the Make.fun bounty `u-aldy998-one-word-monday-5ee29a92`.

The program writes one word to `/output/entry.txt`:

**Reboot**

Monday is the week restarting — the power button after the weekend.
One word, instantly recognisable, fresh rather than the obvious
coffee/alarm/ugh, and with a little wit: a reboot is a fresh start,
not a punishment.

Candidates weighed and rejected: Again (obvious, flat), Snooze
(alarm cliche), Respawn (witty but niche and cold), Unpause
(clever but needs a beat to land).

Run it exactly as the server does:

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
cat out/entry.txt
```

`main.py` is pure Python stdlib. It reads `MAKEFUN_OUTPUT_DIR`,
validates the word against the gate (1–16 chars, not only
whitespace), and writes exactly `Reboot` (6 chars, no trailing
newline) to `entry.txt`.
