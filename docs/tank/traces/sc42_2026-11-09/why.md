# Why sc42

sc40 stepped off every radius-2 clear line after the shot, while the skill was on cooldown. On stream `75_000_000` the place label versus sc1 was I and stars fell (upper bound −0.06334285139931309). sc41 kept that exit except when sc1 was already on a takeable star. On stream `76_000_000` the place label versus sc1 was I (delta +0.002384259259259259, upper bound +0.010364193633300812). The star upper bound was +0.016459353389542984, so the clear star drop did not repeat, and deaths were descriptively higher (lower bound +0.003701130156111416). The lever was not null. That result does not close the family and it does not tip.

sc42 is the sc41 exit with one more predicate: do not call `exitAimed` when `(me.stars|0)` is not 0. A star already in hand is kept. When the tank is unbanked and the first star is not takeable, the exit still runs. `ammoSteps` stays 999. The base is sc1, not sc35, and not sc41's file as a stack.
