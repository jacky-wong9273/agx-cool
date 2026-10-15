# REVIEW — H1-v8 re-smoke `11db833` (PR #36)

**Source:** draft PR #36 commit `11db833dbf2c77f5c4d2b46810522fad61399abf`, branch `cursor/poker-h1v8-bb-sb-utg-5d4b`, cut from H1-v7 `f8cb1d2`. Local act() smoke with `view.players` seat/position labels.

## Results — PASS (no strategy block)

| Check | Result |
| --- | --- |
| SB medium vs UTG min-open | 10/10 raise to 660 |
| BB medium vs UTG min-open | 10/10 raise to 660 |
| BTN/CO medium vs UTG | 0/10 each (fold) |
| HJ medium vs UTG | 10/10 raise to 660 (v7 line) |
| BB medium vs HJ | 10/10 raise to 660 (v7 line) |
| SB/BB vs UTG with caller | 0 raises |
| Short-stack BB vs UTG | fold, not jam |
| UTG drop 77–TT/AJs/KQs | 6/6 fold |
| UTG JJ/AQ open; QQ/AK jam | holds |
| Premium face open | allin |

## Call

Strategy clear vs H1-v8 lock. Tip v7 stays until Jacky’s go. No `main`.
