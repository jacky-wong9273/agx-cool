# Self-play from the v10 actor: four copies, one frozen, three learning

This was written as a feasibility assessment. Reading A was built later on 3 Dec 2026 (`docs/tank/V10_FINETUNE_PARADIGM.md` section 13: `tank/v10/config.continue.json`, `tank/v10/continue.sbatch`). No job has been started.

**Revisited on 3 Dec 2026** in `docs/tank/V10_FINETUNE_PARADIGM.md` section 7. Condition 2 below, that the cheaper trace lever is read first, is now settled: on argmax traces that lever is unidentified. Condition 1, that Stage 2 was still improving, is still unmeasured. Its measurement is step M2 of `docs/tank/FLY_v10_official_finetune.md`, and the continuation is built only if M2 passes.

**Revised again later on 3 Dec 2026** in `docs/tank/V10_FINETUNE_PARADIGM.md` section 11:
- the verdict is now "build reading A now";
- condition 1 is measured inside the continuation by a frozen-seat check fixed before the run, instead of by M2 beforehand;
- conditions 3–5 are unchanged;
- the continuation starts with a critic warm-up and carries no KL to the start.

The changes below are the build list. The tip bar, condition 4, does not change.

## Verdict

**Not worth it yet. Worth trying later only under the conditions below.**

The league that produced `a9759ab1` already was self-play with frozen copies. It ran 2×10⁹ decisions in which half the tables were four copies of the learner and a quarter seated frozen past snapshots (`tank/v10/config.json` `league`; `tank/v10/league.py` `table`). A "three learning, one frozen" table is a small variant of that mix. The open question is not whether this can be built. It is whether more league training from `a9759ab1` would still improve it, and this checkout has no evidence either way.

- The Stage 2 learning curve, `runs/main1/log.jsonl`, is not in git.
- No paired validation of `a9759ab1` against its own late snapshots is in git.
- `docs/tank/V10_DESIGN.md` (Stage 2) calls the sufficiency of 2×10⁹ decisions "unknown".

Conditions under which it is worth one farm job:

1. **Stage 2 was still improving at the end.** Evidence would be either of these:
   - the `utility_by_table["past"]` and `place_with_anchor` series in `runs/main1/log.jsonl` still trending over the last thousand iterations;
   - a 1200-seed paired validation (`tank.v10.evaluate`) of `a9759ab1` against a snapshot about 500 iterations older, with `ub` < 0.
2. **The cheaper lever has been read first.** The second trace fine-tune (`docs/tank/V10_FINETUNE_REVIEW.md`) has run, and its agreement change and paired validation against `a9759ab1` are known.
3. **The warm-start code exists, with tests.** It must include the four fixes in "What would have to change" below. Without them, a warm start can delete files inside `runs/main1`, reset entropy to 5 times the league's final value, or stop on the 2×10⁹ cap.
4. **The acceptance rule is fixed before the run.** Validation split, 1200 seeds, `calibration` pool, against `a9759ab1` with boost/argmax on both sides: accept only if `ub` < 0. In `evaluate.py` `paired`, `ub` is the one-sided 95% upper bound of `delta`, candidate minus reference mean place.
5. **The budget fits one 48-hour job.** 1–3×10⁸ decisions is about 8–25 hours at the farm rate below.

## Two readings of "freeze one, learn three"

- **A: one network in three seats, plus a frozen copy of `a9759ab1` in the fourth seat.** This is what the league already does with shared weights, and it is the reading assessed below.
- **B: three separate networks learning, plus one frozen.** Not recommended. The trainer, `ppo.update`, the single current blob in `rollout.py`, and the checkpoint keys all assume one actor and one critic. B would also split the data three ways. The deliverable is still one export, so two of the three networks would be thrown away.

## What already exists

| Piece | Where | What it gives |
|---|---|---|
| Table kinds `self`, `past`, `anchors`, `farm`, `clones` | `league.py` `KINDS`, `table` | `self` is four learner seats. `past` is one or two learners plus frozen v10 snapshots. |
| League shares 0.5 / 0.25 / 0.2 / 0.05 | `config.json` `league` | The mix that trained `a9759ab1`. |
| A frozen v10 seat | `rollout.py`, seat spec in the module docstring and `opts` in the match loop | A v10 seat without `learn` writes no trace and no rows, and can be pinned to `"mode": "argmax"`. |
| Weights in shared memory, one copy per path | `rollout.py` `_weights`, `MAX_SHARED` 64 | Any number of seats can use the same frozen blob. |
| Utility against each snapshot | `league.py` `record` | The same mechanism can track the learner's utility against the frozen seat. |
| Paired evaluation | `evaluate.py` `paired` | `delta`, `se`, `ub`, `lb`, per-opponent place. |
| Farm job shape | `train.sbatch`, `docs/tank/traces/v10_job_wall_2026-11-23/job_wall.json` | 4 CPUs, one RTX 4080 SUPER, 48 hours. |

A "three learning, one frozen" table is a `past` table with three learner seats and its past seat pinned to `a9759ab1`.

## What would have to change

The changes fall in `tank/v10/train.py`, `league.py`, `guard.py`, a new config, the sbatch and tests. None of them touches `agent.js`, the spec or the export, so the actor size and the seat bars stay the same.

1. **Warm start into a new run directory.**
   - `Trainer.__init__` always builds a random actor, critic and optimizers (`train.py`, `self.actor = Actor(self.spec, seed=seed)` and the lines after it). The run record says `"initialization": "random (seed %d); no weights from any earlier model"`.
   - `--resume` only continues a run directory in place (`guard.check_resume`; `Trainer.load`). Resuming `runs/main1` would write into it, which is not allowed.
   - A new `init_from` path would read `runs/main1/ckpt.pt` without writing to it, load the actor and the critic, check the weights hash against `a9759ab1…`, and record that provenance in `run.json`.
   - The critic matters because it is training-only and sees the full state. A random critic would give noisy advantages in the first iterations.
2. **Snapshot paths and eviction.**
   - The league state in `ckpt.pt` lists snapshot paths inside `runs/main1/weights/`. `League.load_state` keeps every path that exists.
   - `Trainer.step` deletes evicted snapshots with `os.remove` (`train.py`, after `add_snapshot`).
   - Loading that state into a new run would let the new run delete league files. The pool must start empty, or the snapshots must be copied into the new run directory first.
3. **Entropy schedule.** `Trainer.step` computes the entropy coefficient from `self.iteration / entropy_decay_iterations`. A new run starts at iteration 0, which means a coefficient of 0.01: 5 times the 0.002 the league ended at (`config.json` `ppo.entropy` [0.01, 0.002]). The schedule needs an offset, or a constant 0.002.
4. **Decision cap and provenance.**
   - `guard.decision_cap` with `run.max_decisions` 2×10⁹ would stop a resume of `runs/main1` at once: 2,000,107,094 already reaches the cap (`train.py` `run`, the `tr.decisions >= cap` check).
   - A new run counts from 0, so its `trained_decisions` must add the base count. The fine-tune already does this with `base_trained_decisions`.
5. **A `frozen` table kind.**
   - Add the kind to `league.py` `KINDS` and `table`: three `me()` seats plus `{"kind": "v10", "weights": <frozen path>, "loadout": "boost", "mode": "argmax", "name": "frozen:a9759ab1"}`.
   - Extend `record` to keep the learner's utility against that seat.
   - The frozen blob is never in the snapshot pool, so eviction cannot reach it.
6. **Admission.** `guard.py` `STAGES` is smoke / probe / main. A warm-started run needs a stage or config that the preflight and the gates in `train.sbatch` accept, plus tests for all of the above.

## Data and compute shape

- **Farm rate.** Job 141395 saved 576,038,551 decisions at iteration 2123 after its 48-hour wall (`job_wall.json`). That is about 3,330 decisions/s, about 81 s per 262,144-decision iteration, and about 5.8×10⁸ decisions per 48-hour job.
- **Rows per table.** In the official corpus one seat makes about 475 decisions per match: 109,650 rows over 231 matches (`docs/tank/traces/2026-12-01_08hkt/what.md`). A three-learner table yields about 1,400 rows, so an iteration of only such tables would be about 180 tables.
- **Suggested mix.** `self` 0.35, `frozen` 0.15, `past` 0.25, `anchors` 0.2, `farm` 0.05. The frozen share comes out of `self`, and the past, anchors and farm shares that produced `a9759ab1` are kept.
- **Budget.** 1–3×10⁸ decisions is about 8–25 hours, inside one job. That is 5–15% of the league's 2×10⁹.
- **Scale against the trace fine-tune.** The fine-tune's 71,050 rows are about 21 seconds of farm self-play. Self-play data is unlimited but comes from the league's opponents. The traces are the only data from the official field.

## How the frozen copy is served

Serve it as a v10 seat without `learn`, with `mode` argmax and `loadout` boost, which is exactly what plays MAIN version 12 (`docs/tank/FLY_v10_official_finetune.md`, header).

- Copy `runs/main1/weights/latest.bin` into the new run directory, for example as `weights/frozen_a9759ab1.bin`.
- Check its sha256 against `a9759ab1…` when the run starts.
- Keep it out of the snapshot pool.

Rollout cost per table is unchanged, but that seat produces no rows. A frozen table yields three-quarters of a `self` table's rows for the same CPU time.

## Risks

- **Collapse and cycling.** Three of four seats are the same moving network. Keeping the past, anchors and farm shares (50% together) keeps the mix that trained `a9759ab1` stable. The frozen seat only adds one fixed reference.
- **Diluted signal.** Utility is pairwise and zero-sum (`tank/v10/state.py` `utility`), so the four seats' utilities sum to 0.
  - Each learner seat has three pairwise terms, and only one of them is against the frozen copy. Two-thirds of each learner's signal comes from playing against itself.
  - Mean learner utility is −u_frozen / 3, so the frozen seat's own utility is the clean per-table measure to watch.
- **Non-stationarity and KL drift.** The league bounds each update (`kl_target` 0.01, `ppo.py` stop at 1.5× and lr ÷1.5). Nothing bounds cumulative drift from `a9759ab1`.
  - Over 10⁸ decisions the actor can move far. That is the point of RL, but it also makes a regression against the official field possible.
  - A KL-to-base penalty would be new code. The paired gate is the only check that exists today.
- **Overfitting to clones of ourselves.** The learner can learn to beat `a9759ab1`'s deterministic argmax specifically, and that need not transfer to the field. Judge with the `calibration` pool, which does not include `a9759ab1`, not with u_frozen.
- **Seat time.** The actor, `agent.js` and the spec are unchanged, so the per-call cost and the 5.0 s / 50 ms / 1.0 s bars are unchanged (`export.py` `LIMITS`). The re-export still has to pass `gates_passed`.
- **Detectability.** A 1200-seed paired evaluation has a finite standard error. A small real gain can still fail `ub` < 0, and then the run's cost buys nothing.
- **Cost.** One 48-hour farm job, plus the code and tests above.

## How it relates to the trace fine-tune

The two levers are different, not competing.

| | Self-play continuation | Trace fine-tune |
|---|---|---|
| Learning signal | On-policy RL against league opponents | The league's advantage on official outcomes (third fly); the first two flies were place-weighted self-imitation |
| Data | Unlimited | 87,204 rows (71,050 in the first two flies) |
| Step size | Unbounded cumulative drift | Bounded by KL ≤ 0.0045 to the base |
| Cost | Hours of farm time | Minutes |

- **Order.** Run the trace fine-tune first. It is cheap, it is bounded, and it is set up for its third fly, which keeps the league weights unless a candidate beats them in play (`docs/tank/V10_FINETUNE_REVIEW.md`, from "The warm fly" onward).
- **After self-play.** If a self-play actor ever goes live, the trace fine-tune should run on that actor's own official traces, with that actor as the KL base. Fine-tuning a self-play actor on `a9759ab1`'s traces would be behaviour cloning toward `a9759ab1`, which pulls the self-play gains back.
- **Files.** The two use separate run directories, and neither writes `runs/main1`.

## Design sketch

This is a sketch only; it is not built.

```json
{
 "stage": "main",
 "init_from": {"ckpt": "runs/main1/ckpt.pt", "weights_sha256": "a9759ab1ae8184c249c0b667e3ada868e8746ad70192cdc0f096f96493fc2ad4",
               "load": ["actor", "critic"], "base_trained_decisions": 2000107094},
 "league": {"self": 0.35, "frozen": 0.15, "past": 0.25, "anchors": 0.2, "farm": 0.05,
            "frozen_weights": "weights/frozen_a9759ab1.bin", "frozen_mode": "argmax", "frozen_loadout": "boost",
            "snapshot_every": 10, "max_snapshots": 40, "start_pool": "empty"},
 "ppo": {"entropy": [0.002, 0.002]},
 "run": {"max_decisions": 300000000, "max_hours": 48}
}
```

The run directory would be `runs/selfplay_<date>`. The acceptance rule is condition 4 above, plus no worse than `a9759ab1` against `js:tank/scripted/candidates/sc45.js` on the same seeds.
