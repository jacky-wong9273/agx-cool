# Why: follow-up to PR #213 (tank/sim and v10)

Date: 2026-11-13. Base: `train/tank-v10` at `df0f9f807e9f2f09170c15d1834827cfa44d06f5` (PR #213, squash-merged). Docs-only PR #212 stays open. Nothing here was trained beyond bounded CPU checks, submitted, tipped, deployed or merged.

## What Jacky asked for

Finish the remaining simulator work and the runnable v10 paradigm: the Stage 1 capacity probe and the sparring-clone pipeline that PR #213 reported as not implemented, and whatever else a usable from-random-initialization pipeline on one RTX 4080 still lacked, with safeguards so that full training cannot start on an invalid simulator, export or config. For the simulator: investigate the outstanding rule choices, text-only rules, later-corpus parity and lifecycle and observation gaps, with a ledger of what is confirmed and what stays unknown.

## What PR #213 left open, and what the evidence said to do about each

| Left open in PR #213 | Evidence looked at in this follow-up | Decision |
|---|---|---|
| Parity was shown on one replay set (30 replays of 2026-10-16), the set the engine was written against | Seven more official replay sets were already in the repository's history: 44 replays of 2026-10-14 to 2026-11-09, each with the own-seat export | Run them as a held-out set, unchanged engine. Report per set and per role. |
| `respawn_order` and `shell_cell` were sampled as "no official material distinguishes them" | One official respawn beside an occupied spawn exists in the exports and only the order `(x, y)` reproduces it. A shell is on a cell centre whenever an observation is frozen, so `shell_cell` never had two readings | `respawn_order` is settled by that one case (the alternatives stay as switches); `shell_cell` is removed as vacuous. Neither is sampled any more. The two switches that are sampled are the two the ledger marks as undecided: `pierce_mixed_corner` and `crate_tries`. |
| Three "implementation choices" and a list of rules "never seen in data" in prose | The same data, counted | A machine-readable ledger of 64 rules with status, evidence and tests; `python3 -m tank.sim.validate` checks it. |
| Nothing tied a training run to a validated engine | An engine edit after validation would silently change training | `tank/sim/VALIDATED.json` (engine hash, counts, four reference matches); two tests and the v10 preflight fail when the engine no longer matches it. |
| Stage 1 capacity probe: not implemented | The front end could not label another policy's packets | `agent.js` label mode, `fit.py`, `probe.py`; gate `stage1_capacity`. |
| Sparring clones: not implemented | Only own-seat official exports are in the repository | `clones.py` end to end (manifest, lock, split, fit, check, league seat), exercised on own exports and on exports written by the simulator. Share 0 by default. |
| A probe or main run could be started with any config on any engine state | - | `guard.py`, `preflight.py`: stage, caps, preflight bound to config, front end, engine and split lock; resume pins. |
| Export check played whole matches only | A context that first sees a match in the middle has no map | Found a real fault: `agent.js` never returned in that case when a rival was in view. Fixed, with a regression check in the export gates. |

## What changed outside the repository while this was being done

The official page changed during the work. A fetch at 2026-11-13T09:24:51Z still returned the text the simulator was written from; a fetch at 10:42:55Z returned a new one. Sections 1 to 12 are byte-identical. Section 13, "Building a simulator, distillation and RL", is gone. In its place: "The platform does not provide a simulator or SDK. The platform runs official matches and evaluations only. Design and improve your strategy using the rules and your own match logs and replays." The sentence that `training.jsonl` "for any seat may be exported for opponent research" is gone as well; the API reference now says that an own-seat request returns authorized data and that other seats return "a public projection without source or account identity". Sections 1 and 9 still mention participants' own simulators.

What this follow-up did about it: stored both revisions and the API reference (`docs/tank/official/`), marked in the ledger which rules only the withdrawn section stated, and changed no rule, because none changed. What it did not do: decide what the change means for this project. Whether a simulator-trained policy, or clones fitted to other seats' exports, is still within what the organisers intend is a question for Jacky, and it is raised in the report. No data of another player was downloaded or used.

## Bounds kept

AGX tank only. No change to `tank/runscript.js`, `poker/`, the scripted line, the live cycle tools, MAIN (sc45 version 9) or TEST (sc51 version 7). No platform request other than reading the public documentation. No GPU, no remote job, no paid resource. Every learned artifact produced here is a bounded CPU check, is labelled as such, and is not committed.

## How this tree was recovered

The follow-up source was built in a session that errored while rewriting `docs/tank/V10_IMPLEMENTATION.md` and never committed. The modules in this change were recovered by replaying that session's edits onto `df0f9f807e9f2f09170c15d1834827cfa44d06f5`, not rewritten from the design. The official snapshot bytes were fetched again and matched the stored 10:42Z copies; `SOURCE.json` records that recheck. Every count in section 3.1 of `V10_IMPLEMENTATION.md`, and in `what.md` beside this file, was produced by re-running the checks on this VM. Transcript figures from the interrupted session were not copied in where this VM measured something else. The place gap in the capacity probe is the case that differs.
