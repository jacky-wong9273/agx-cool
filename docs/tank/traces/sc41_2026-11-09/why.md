# Why sc41

sc40 stepped off a radius-2 line after the shot, while the skill was on cooldown, and it did that even when sc1 was already on a takeable star. On stream `75_000_000` the place interval versus sc1 was inconclusive (delta +0.006342592592592592, upper bound +0.015313694008074641) and stars fell (upper bound −0.06334285139931309). The sc35 comparison was harmful and ammo-confounded (`ammoSteps` 999 versus 16). That result does not close the family. It says the unguarded exit gives stars away.

sc41 is that same exit with one extra predicate: if `pickup('star')[0]` has a route of length at most `starSteps` (27, the sc1 value), do not step off. When no such star is takeable, the exit still runs. `ammoSteps` stays 999. The base is sc1, not sc35.
