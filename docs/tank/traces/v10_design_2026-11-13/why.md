# Why the v10 design probes

Jacky asked for a v10 tank design from zero and a soft review of the current training simulator, for one RTX 4080. A learned policy trains on whatever the simulator does, so the review had to say which simulator behaviours are shown wrong by official data, which only contradict the official text, and which were not tested. It also had to size a network against the 10 s seat CPU budget from a measurement rather than a guess.

These probes are the evidence behind `docs/tank/V10_SIM_REVIEW.md` and `docs/tank/V10_DESIGN.md`. Both documents are proposals. Nothing was trained, implemented, submitted or tipped. `docs/tank/MODEL.md` is unchanged.
