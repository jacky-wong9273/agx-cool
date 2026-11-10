# Why sc49

sc48 on stream `83_000_000` held inside Chebyshev 4 and called `aimOrWait` while the shield was down and the skill was on cooldown before tick 400. That hold was place label H (delta +0.1099537037037037, lower bound +0.09861557049566462). The diagnosis that an early hold was the fix was wrong. sc47's leave after a banked star was already place label H and is not restacked.

sc49 does not hold and does not leave. `nakedCdNoFire` is 1. After the sc1 combat prefix, the existing no-trade test also skips a lined shot when the shield is down, `skillCd` > 0, `(hp|0)` <= 1, tick < 400, and cheb(cell, floor(center)) <= 4. The call then follows the unchanged sc1 tail. `earlyNoTrade` stays 21. `dodge` stays 1. `oneCast` stays 1. `turnAware` stays 1. `repairSteps` stays 16. `ammoSteps` stays 999.

The question on stream `84_000_000` was whether skipping that naked low-hp center shot, and then doing what sc1 already does, improves place versus sc1. It does not. The place label is H. The no-fire command hash differs, so the lever is not null. The early-naked flag is up and does not change the place label.
