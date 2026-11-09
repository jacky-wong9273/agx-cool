# Why

The 2026-11-09 sc35 dig on stream `65_000_000` (PR #169) moved `ammoSteps` from 999 to 16. Place improved (mean 1.43875 versus sc1 1.4575, upper bound −0.0028) and the dig failed because early-naked was 121/800 versus 120/800. The audit of that kill is McNemar p = 1.0 on 3 versus 2 discordant matches. The place result was on a stream that every earlier knob had already used. This cycle confirms the same bytes on the reserved stream `73_000_000`.

The bar was locked in `prereg.json` (sha256 `bd2902b3bb3d5ace902adebc9a6c19652d77e0115d3d5a95ff2a318a95add695`) at commit `f793cc0ac8ba5bac7ccd7f6dedd990b791a00f7b` (`2026-11-09T04:19:32+00:00`), before the run started at `2026-11-09T04:20:07Z`. Early-naked is recorded and is not a kill. `ammoSteps` stays 16. No other lever is opened.
