# Why sc48

sc47 on stream `82_000_000` left the farm after a banked star with the shield down and the skill on cooldown. That leave was place label H (delta +0.3869444444444444, lower bound +0.3768515259403759). The diagnosis that walking out was the fix was wrong. The live cell is still there: the 08:46 HKT keep recorded 6/46 strict early-naked deaths, tick under 400, hp 1, shield down, stars 0, Chebyshev at most 4, and `skillCd` never 0.

sc48 stays inside that band. `earlyCdHold` is 1. After the sc1 combat head, shield down, `skillCd` > 0, tick < 400, and cheb <= 4 calls `aimOrWait` and returns. The predicate fires at stars 0, so it can touch the unfixed cell. `dodge` stays 1. `oneCast` stays 1. `turnAware` stays 1. `repairSteps` stays 16. `ammoSteps` stays 999. The banked cooldown leave is not restacked, and there is no milder leave.

The question on stream `83_000_000` was whether staying in the band and suppressing non-combat movement while naked on cooldown before tick 400 improves place versus sc1. It does not. The place label is H.
