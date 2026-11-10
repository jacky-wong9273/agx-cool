# Why sc46

The cooldown line-exit family is still open. sc40 on stream `75_000_000` was NO-GO_HARM. sc41 on stream `76_000_000` was I (delta +0.002384259259259259, upper bound +0.010364193633300812). sc42 on stream `77_000_000` was I (delta −0.0005092592592592592, upper bound +0.0044049585779227015). sc43 on stream `78_000_000` was PASS S+ with `repairSteps` 8 and is TEST version 5. sc44 on stream `79_000_000` was NO-GO_HARM with `turnAware` 0. sc45 on stream `80_000_000` is PASS S+ with `dodge` 0 on open PR 188 and is not stacked here. `closes_family` stays false. This dig does not reopen `aimedOn`, `exitAimed`, or the banked suppress. It does not stack the kit cap. It does not set `turnAware` to 0. It does not set `dodge` to 0.

sc46 is the sc1 bytes with one parameter change. `oneCast` goes from 1 to 0. `castSkill` stays `if (!(P.oneCast && cast)) me.useSkill(); cast = true`. With `oneCast` 0 every reached gate calls `useSkill()` on the same tick. `dodge` stays 1. `turnAware` stays 1. `repairSteps` stays 16. `ammoSteps` stays 999. `skillOnThreat` stays 1. This is not the route planner and it is not the dodge ablation.

The question on stream `81_000_000` is the place effect versus sc1. A null file, a place label H, or an inconclusive interval does not tip. Extra skill commands can sit in the 16-command queue. That queue pollution is the harm this measurement watches.
