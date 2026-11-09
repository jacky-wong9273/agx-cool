# Why sc44

The cooldown line-exit family is still open. sc40 on stream `75_000_000` was NO-GO_HARM. sc41 on stream `76_000_000` was I (delta +0.002384259259259259, upper bound +0.010364193633300812). sc42 on stream `77_000_000` was I (delta −0.0005092592592592592, upper bound +0.0044049585779227015). sc43 on stream `78_000_000` was PASS S+ with `repairSteps` 8 and is TEST version 5. `closes_family` stays false. This dig does not reopen `aimedOn`, `exitAimed`, or the banked suppress, and it does not stack the kit cap.

sc44 is the sc1 bytes with one parameter change. `turnAware` goes from 1 to 0. `route` returns BFS, the step-shortest planner, instead of Dijkstra, the turn-cost planner. `repairSteps` stays 16. `ammoSteps` stays 999.

The question on stream `79_000_000` is the place effect versus sc1. A null file, a place label H, or an inconclusive interval does not tip.
