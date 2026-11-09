# Why sc45

The cooldown line-exit family is still open. sc40 on stream `75_000_000` was NO-GO_HARM. sc41 on stream `76_000_000` was I (delta +0.002384259259259259, upper bound +0.010364193633300812). sc42 on stream `77_000_000` was I (delta −0.0005092592592592592, upper bound +0.0044049585779227015). sc43 on stream `78_000_000` was PASS S+ with `repairSteps` 8 and is TEST version 5. sc44 on stream `79_000_000` was NO-GO_HARM with `turnAware` 0 (STOPPED-as-HARM). `closes_family` stays false. This dig does not reopen `aimedOn`, `exitAimed`, or the banked suppress. It does not stack the kit cap. It does not set `turnAware` to 0.

sc45 is the sc1 bytes with one parameter change. `dodge` goes from 1 to 0. `dodge()` still calls `incoming()`. The gate `P.dodge && (P.dodgeShielded || !shieldUp) && dodge(...)` does not return. `turnAware` stays 1. `dodgeShielded` stays 1. `repairSteps` stays 16. `ammoSteps` stays 999. This is not sc28, which only set `dodgeShielded` to 0, and it is not the sc44 router.

The question on stream `80_000_000` is the place effect versus sc1. A null file, a place label H, or an inconclusive interval does not tip.
