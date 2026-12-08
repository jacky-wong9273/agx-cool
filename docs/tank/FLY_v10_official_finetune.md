# Fly the official-MAIN audit and the measurements before any new training

These are the exact farm commands that follow the 3 Dec review, `docs/tank/V10_FINETUNE_PARADIGM.md`. Nothing on this page tips, posts or writes `tank/runscript.js`. Nothing resumes the Stage 2 league in `runs/main1` or writes into it or the three fine-tune runs; the continuation writes a new directory. Of these, only the continuation has run on the farm: `runs/continue_2026-12-03` stopped at iteration 240 on its in-run check (last section). The funded continuation, in a new directory over three 48-hour jobs, has its commands in the last section and has not run. The branches that wrote this page ran only local tests on a CPU VM.

## Where things stand

- **Live official MAIN is version 13.**
  - Code hash `3f7fbae51da52d6e656fa150958c026903a53893363adfe63b927062debc9f04`.
  - Created `2026-12-02T09:41:24.734075+00:00` (17:41:24 HKT) and effective from the 17:45 HKT round. Source: `docs/tank/traces/2026-12-03_08hkt/manifest.json` `live_main`.
  - It is the third fly's export: 487,860 bytes, boost, argmax. It plays weights `582b829e8d58b86c909a178518059e4f24ff5ec42349c38181dfdaf8b4a9215a`, which are epoch 2 of job 146788, with header `trained_decisions` 2000194298 (`docs/tank/traces/2026-12-03_finetune_review/adv_fly.json`).
- **The 1200-seed validation bar was skipped** at Jacky's explicit tip-go. v13 is not proven better than the league weights `a9759ab1…`.
- **The three flies.** All trained on the v12 corpus `docs/tank/traces/2026-12-01_08hkt/`. Their outputs stay where they are.

| Fly | Update | Run directory | What came out |
|---|---|---|---|
| first | place-weighted NLL, constant 3e-5 | `runs/finetune_official_2026-12-01/` | `446804c9…`; holdout NLL −0.91% |
| warm | the same NLL, with warmup, cosine and KL backoff | `runs/finetune_official_2026-12-01_warm/` | `37e06b85…`; holdout NLL −0.94%; first 200 validation seeds Δ +0.03, lb +0.0015 |
| advantage | Φ-GAE clipped surrogate, KL controller, 200-seed dev screen | `runs/finetune_official_2026-12-01_adv/` | `582b829e…` (epoch 2, dev Δ −0.0125, ub +0.0125) = live v13 |

- **What the review found.**
  - The live export is `--mode argmax`, so a trace shows only the option the actor took. No objective on those traces can tell a better policy from a worse one (paradigm section 4.1).
  - The flies' four play readings average +0.012 place, which is worse, and only one of the four is below 0 (`review.json` `flies.play_readings_*`).
  - The change from the paradigm review: official traces now serve provenance, monitoring and diagnosis. Learning moves to the simulator once M2 below shows the league can still improve (section 6).
- **What the second pass found** (paradigm sections 9–13).
  - No setting of warmup, batch size, epochs or trace weight identifies an update from argmax traces (section 10). No new trace fine-tune is flown.
  - The terrain observation does not hold on 519 official matches (section 12). No terrain lever is flown.
  - The continuation from `a9759ab1…`, with three learning seats and one frozen seat, is the next training job (section 11). Its own in-run check replaces M2 as the gate.
- **What the 4 Dec review found** (`docs/tank/V10_CONTINUATION_CHECK.md`).
  - The continuation ran and stopped at iteration 240 on its frozen-seat check. The check was applied correctly, but it read sampling learners on random loadouts against an in-run baseline, and it had about 7% power at the league's late rate. It is retired, and the failed run stays failed.
  - A pre-registered play check replaces it, on the training path: the weights as exported against the start, head to head and on the calibration pool, on dev seeds.
  - No continuation is fly-ready: within 3×10⁸ decisions the unchanged bar has about 15% power at the late league's rate on its pool.
- **The funded continuation** (`docs/tank/V10_CONTINUATION_RESUME.md`).
  - Jacky funded the length the review named for 80% power.
  - 4,000 iterations: 40 critic-only, then 3,960 actor updates. The unchanged bar has 80.3% power at the late league's pool rate.
  - About 84 hours of training and 1.09×10⁹ decisions at the failed run's throughput, in three 48-hour jobs on one run directory (`docs/tank/traces/2026-12-04_continuation_resume/budget.json`).
  - The play check's rules, readings and seeds are kept. Its looks move to 240, 1000, 2000 and 3000, with futility from 2000, and the final look is at the end. The tip bar, the seat bars and the lr cap are unchanged.
  - It has not flown.

## Order of work

Revised by paradigm section 11.2:
1. **The funded continuation** (last section of this page), in a new directory, `runs/continue_funded1`. The 3 Dec run failed its check at iteration 240 and is not resubmitted.
2. **M0, M1, M2** are optional readings, not gates. They do not depend on each other or on the continuation:
   - **M0** is the provenance audit of v13;
   - **M1** is v13 against `a9759ab1…`;
   - **M2** asks whether the league is still improving.

Section 6.5 of the paradigm doc holds their decision rules, and they are repeated below each step.

## Weights on the GPU host

None of these files are in git.

```text
$HOME/tank/runs/main1/weights/latest.bin
  a9759ab1ae8184c249c0b667e3ada868e8746ad70192cdc0f096f96493fc2ad4
  league, Stage 2, job 144362; 2000107094 decisions at iteration 7340; the reference of the tip bar
$HOME/tank/runs/finetune_official_2026-12-01_adv/weights/latest.bin
  582b829e8d58b86c909a178518059e4f24ff5ec42349c38181dfdaf8b4a9215a
  live MAIN v13 (the advantage fly's epoch_2.bin)
```

## Checkout

On the GPU host (`~/tank` is the repo root):

```bash
cd ~/tank
git fetch origin cursor/tank-v10-paradigm-impl
git checkout cursor/tank-v10-paradigm-impl
sha256sum runs/main1/weights/latest.bin
sha256sum runs/finetune_official_2026-12-01_adv/weights/latest.bin
sha256sum runs/finetune_official_2026-12-01_adv/tank_v10_finetune_export.js
```

The checksums must be `a9759ab1…`, `582b829e…` and, for the export the sbatch wrote, `3f7fbae5…`, the live v13 file. Leave the first, warm and advantage fine-tune directories where they are. Do not check out this branch inside a checkout that a running evaluate or a running continuation job is reading. Keep `~/tank` at one commit for the length of the continuation unless a fix is needed.

Optional, on CPU: check that this checkout rebuilds v13 byte for byte. It should print `2000194298 487860 3f7fbae51da52d6e656fa150958c026903a53893363adfe63b927062debc9f04`. A mismatch means this checkout's `agent.js` or `export.py` is not the program that played v13, and M0 would audit a different program.

```bash
python3 -c 'import hashlib,json,numpy as np; from tank.v10.export import build; d="runs/finetune_official_2026-12-01_adv"; w=np.fromfile(d+"/weights/latest.bin","<f4"); t=json.load(open(d+"/run.json"))["trained_decisions"]; s=build(w,{"mode":"argmax","loadout":"boost"},"trained on %d decisions (run.json)." % t).encode(); print(t, len(s), hashlib.sha256(s).hexdigest())'
```

## M0: provenance audit of v13

The same node class as the league job: HKU `gpu2gate1`, partition `batch`, one GPU, `--cpus-per-task=4`. Submit from `~/tank`, because Slurm opens `runs/slurm/` relative to the submit directory.

```bash
cd ~/tank && mkdir -p runs/slurm && sbatch tank/v10/finetune.sbatch
# Or pool all official windows for v13 (459 matches across 3 Dec + 4 Dec) or v12 (587 matches across 1-3 Dec):
cd ~/tank && mkdir -p runs/slurm && CONFIG=tank/v10/config.finetune_v13_all.json sbatch tank/v10/finetune.sbatch
cd ~/tank && mkdir -p runs/slurm && CONFIG=tank/v10/config.finetune_v12_all.json sbatch tank/v10/finetune.sbatch
```

The sbatch uses these defaults (when `CONFIG` is not set; when `CONFIG` names another schedule file, unset `WEIGHTS`, `DATA`, and `OUT` default to that config's fields):

- `WEIGHTS`: `runs/finetune_official_2026-12-01_adv/weights/latest.bin`.
- `DATA`: `docs/tank/traces/2026-12-03_08hkt`.
- `OUT`: `runs/finetune_official_2026-12-03_audit`.
- `CONFIG`: `tank/v10/config.finetune.json`. The expected hash `EXPECT` is that config's `weights_sha256` (`582b829e…`).

What the job does:

1. Before `deps.sh`, it exits on a missing or wrong weights file and on an `OUT` that already holds a fine-tune.
2. The trainer checks the pairing in `tank/v10/official.py` `LIVE_ACTORS`. `3f7fbae5…` plays `582b829e…` with boost and argmax, and has 2000194298 trained decisions. Any other combination of config, weights and traces is refused.
3. It labels the 171 v13 matches (83,145 rows; places 37 / 48 / 45 / 41). The 117 v12 matches under `excluded/v12/` are not read.
4. It compares the argmax of `582b829e…` with every logged decision the v10 option list can say, overall and per head (`audit`). The 1 Dec v12 corpus had 0 unsayable rows.
5. Because the export is argmax, it writes `finetune.json` with verdict `unidentified` and exits 0. Nothing is trained or exported, and `weights/` is not created.

Expected reading:

- `audit.agree_all` is at least 0.999. The warm fly measured 0.999946 held-out and 1.0 on train for `a9759ab1…` on its own v12 traces (`review.json` `flies.base_argmax_agreement_before`).
- `live_place` matches the review: mean 2.526, se 0.083 over 171 matches (`review.json` `corpora.v13_2dec.place`).

The log prints one line, `{"verdict": "unidentified", "matches": 171, "live_place": …, "rows": …, "agree_all": …, "disagree_rows": …}`. `finetune.json` also holds:

- `identification`: the mode, the reason, and a pointer to the paradigm doc;
- `audit`: `agree_hull`, `agree_turret`, `agree_skill`, `agree_bomb`, and up to 20 `first_disagreements` given as job id and 0-based decision;
- `trace_actor`, `place_counts`, `rejected` and `label_failed`.

**Decision.** If the trainer refuses with "These traces were not played by these weights with this agent.js", stop. Either the live export does not play `582b829e…` as argmax under this checkout, or the label pass reads the traces differently. Find out which before M1. The optional rebuild check above separates the two cases.

The warm fly's label pass and training took 20.9 s for 231 matches on this node class. This job labels fewer matches and does not train. That is an expectation, not a measurement.

## M1: v13 against the league weights

**Primary: the tip bar, unchanged.** Six 200-seed validation chunks against the calibration pool, then a merge. Each chunk writes and resumes its own rows file, so re-running a chunk after a host death continues it.

```bash
cd ~/tank
V13=runs/finetune_official_2026-12-01_adv/weights/latest.bin
LEAGUE=runs/main1/weights/latest.bin
M1=runs/eval_2026-12-03_v13_vs_league
mkdir -p "$M1"
for first in 0 200 400 600 800 1000; do
  python3 -m tank.v10.evaluate \
    --candidate v10:$V13:boost:argmax --reference v10:$LEAGUE:boost:argmax \
    --split validation --allow-validation --first $first --seeds 200 \
    --pool calibration --workers 2 --out "$M1/val_$first.json"
done
python3 -m tank.v10.evaluate --merge "$M1"/val_{0,200,400,600,800,1000}.json --out "$M1/val.json"
```

**Secondary: pre-registered, reported next to the primary, not a gate.** The same seeds, with every opponent seat played by the league actor.

```bash
for first in 0 200 400 600 800 1000; do
  python3 -m tank.v10.evaluate \
    --candidate v10:$V13:boost:argmax --reference v10:$LEAGUE:boost:argmax \
    --split validation --allow-validation --first $first --seeds 200 \
    --field v10:$LEAGUE:boost:argmax --workers 2 --out "$M1/field_$first.json"
done
python3 -m tank.v10.evaluate --merge "$M1"/field_{0,200,400,600,800,1000}.json --out "$M1/field.json"
```

Reading `val.json` and `field.json`:

- `delta` is v13 minus the league's mean place, so negative is better. `ub` and `lb` are the one-sided 95% bounds.
- `seed_ranges` lists the six chunks, and `contiguous` must be true.
- `errors`, `faults` and `forfeits` must be 0 in both arms.
- In `field.json`, `pool` is `"field"`, `field` names the league file, and `sha256.field` is `a9759ab1…`. A resume or merge with another field is refused.
- In the mirror, the reference arm's place is at most 2.5. It is exactly 2.5 only when no ranks tie, because tied seats share the better rank (`tank/sim/arena.py` `placement`). Read Δ, not the absolute place.

**Decision** (paradigm section 6.5). M1 does not change v13's status either way.

- If the primary has `ub` < 0, v13 passes the bar that was skipped.
- If the primary has `lb` > 0, v13 is worse on the bar. That is Jacky's call, and the next simulator step starts from `a9759ab1…`.
- Otherwise the result is inconclusive, and the next step starts from the live actor.
- If the primary passes while the secondary has `lb` > 0, the case is flagged for Jacky.

Time: the warm fly's first validation chunk (2 arms, 200 seeds, 2 workers) took 2,209 s (`docs/tank/traces/2026-12-02_finetune_warm/`). By that rate six chunks take about 3.7 hours. A field chunk seats four v10 actors per match instead of one, and its time has not been measured.

## M2: is the league still improving?

Choose the newest snapshot that is at least 500 iterations older than the league's last iteration. The pool drops its easiest older snapshots (`tank/v10/league.py` `add_snapshot`), so such a snapshot is likely but not guaranteed. If none exists, the command takes the oldest one and prints its age.

```bash
cd ~/tank
SNAP="$(python3 - <<'EOF'
import glob, json, re, sys
it = json.load(open("runs/main1/run.json"))["iteration"]
snaps = sorted((int(re.search(r"snap_(\d+)\.bin$", p).group(1)), p) for p in glob.glob("runs/main1/weights/snap_*.bin"))
old = [s for s in snaps if s[0] <= it - 500]
pick = old[-1] if old else snaps[0]
sys.stderr.write(f"league iteration {it}; snapshot iteration {pick[0]}, {it - pick[0]} iterations older\n")
print(pick[1])
EOF
)"
sha256sum "$SNAP"
LEAGUE=runs/main1/weights/latest.bin
M2=runs/eval_2026-12-03_league_vs_snapshot
mkdir -p "$M2"
for first in 0 200 400 600 800 1000; do
  python3 -m tank.v10.evaluate \
    --candidate v10:$LEAGUE:boost:argmax --reference v10:$SNAP:boost:argmax \
    --split validation --allow-validation --first $first --seeds 200 \
    --pool calibration --workers 2 --out "$M2/val_$first.json"
  python3 -m tank.v10.evaluate \
    --candidate v10:$LEAGUE:boost:argmax --reference v10:$SNAP:boost:argmax \
    --split validation --allow-validation --first $first --seeds 200 \
    --field v10:$SNAP:boost:argmax --workers 2 --out "$M2/field_$first.json"
done
python3 -m tank.v10.evaluate --merge "$M2"/val_{0,200,400,600,800,1000}.json --out "$M2/val.json"
python3 -m tank.v10.evaluate --merge "$M2"/field_{0,200,400,600,800,1000}.json --out "$M2/field.json"
```

Record the snapshot's path, iteration and sha256 with the result. Every rows file and report also carries its sha256.

The learning-curve trend supports the reading but is not a gate. This prints the pooled `past` table utility and the pooled place at anchor tables in four blocks over the last 1,000 iterations. When a row was logged twice after a resume, the later row is kept.

```bash
python3 - <<'EOF'
import json
rows = {}
for line in open("runs/main1/log.jsonl"):
    r = json.loads(line)
    rows[r["iteration"]] = r
last = max(rows)
for lo in range(last - 1000, last, 250):
    blk = [rows[i] for i in range(lo + 1, lo + 251) if i in rows]
    def pooled(key, only=None):
        s = n = 0
        for r in blk:
            for k, (m, c) in r[key].items():
                if only is None or k in only:
                    s, n = s + m * c, n + c
        return round(s / n, 4) if n else None, n
    print(f"iterations {lo + 1}-{lo + 250}: past utility {pooled('utility_by_table', {'past'})}, place with anchors {pooled('place_with_anchor')}")
EOF
```

Neither series is a fixed yardstick. `past` plays against a pool that changes as snapshots enter and the easiest leave. Anchor tables seat scripted bots, and against the calibration pool, a subset of the anchors, the league already places 1.106 (the third fly's screen, `adv_fly.json` `reported.screen.2.place.ref`), so little room is left to show a gain there.

**Decision** (paradigm section 6.5).

- If `val.json` or `field.json` has `ub` < 0, the final league weights beat the older snapshot. Condition 1 of `docs/tank/V10_SELFPLAY_FEASIBILITY.md` then holds. That alone does not make a continuation fly-ready: the bar's power is the constraint (`docs/tank/V10_CONTINUATION_CHECK.md` section 9). Any continuation that does fly is gated by its play check, whatever M2 says.
- If neither does, more of the same league is not expected to help. The next lever has to change what the simulator trains against, and that needs its own review.

## Confirm a future candidate

Only a `candidate` verdict leads here. The trainer writes one only for an export registered as `"mode": "sample"` in `LIVE_ACTORS`. On argmax traces, including v13's, it never does.

The bar is unchanged: 1200 validation seeds against `a9759ab1…`, with one-sided 95% `ub` < 0 and 0 errors, faults and forfeits, whatever weights the fine-tune started from. `finetune.json` `confirm` names `runs/main1/weights/latest.bin` as the reference even when the start was another file. In chunks:

```bash
RUN=runs/<the fine-tune run>
for first in 0 200 400 600 800 1000; do
  python3 -m tank.v10.evaluate \
    --candidate v10:$RUN/weights/latest.bin:boost:argmax --reference v10:runs/main1/weights/latest.bin:boost:argmax \
    --split validation --allow-validation --first $first --seeds 200 \
    --pool calibration --workers 2 --out "$RUN/val_vs_league_$first.json"
  python3 -m tank.v10.evaluate \
    --candidate v10:$RUN/weights/latest.bin:boost:argmax --reference v10:runs/main1/weights/latest.bin:boost:argmax \
    --split validation --allow-validation --first $first --seeds 200 \
    --field v10:runs/main1/weights/latest.bin:boost:argmax --workers 2 --out "$RUN/field_vs_league_$first.json"
done
python3 -m tank.v10.evaluate --merge "$RUN"/val_vs_league_{0,200,400,600,800,1000}.json --out "$RUN/val_vs_league.json"
python3 -m tank.v10.evaluate --merge "$RUN"/field_vs_league_{0,200,400,600,800,1000}.json --out "$RUN/field_vs_league.json"
```

Read the candidate as no better than the league weights unless `val_vs_league.json` has `ub` < 0. The fine-tune's play check is not this bar. It reads one candidate, fixed before any play, on dev seeds, and its pass is necessary, not sufficient. The third fly's screen it replaces chose among epochs, so it was biased toward luck. The expected minimum of three null screens is −0.0129, and the advantage fly's chosen −0.0125 sits at that expectation (`review.json` `flies.adv_selection`).

## Overrides and refusals

- `OUT=<new dir>` writes elsewhere. A directory that already holds `weights/latest.bin` or `finetune.json` is refused, and so is the run directory that holds the starting weights.
- `CONFIG=<file>` picks another config, and `EXPECT` becomes that file's `weights_sha256`. `finetune.py` refuses:
  - a `code_hash` that is not in `LIVE_ACTORS`;
  - a `weights_sha256`, `loadout` or `base_trained_decisions` that does not match the actor registered for that hash;
  - argmax agreement below 0.999 after labelling;
  - an `lr` of 3e-4 or more, or a `kl_coef` of 0 or less;
  - a config with the retired `screen` block;
  - a `check` block that `playcheck.check_plan` rejects: seeds on validation or test, z below 1.645, readings that share seeds, or interim looks.
- The v12 audit is a config that points at v12: `weights` `runs/main1/weights/latest.bin`, `weights_sha256` `a9759ab1…`, `base_trained_decisions` 2000107094, `code_hash` `0330b221…`, `data` `docs/tank/traces/2026-12-01_08hkt`, and a new `run`. It also ends `unidentified`. Pairing v13 weights with v12 traces, or the reverse, is refused.
- `EVAL=0` skips the export of a `candidate`. With `unidentified` or `keep_league`, nothing is exported anyway.

## When a new version goes live

1. Verify the version entry, as `manifest.json` `live_main` does.
2. Add the new export to `tank/v10/official.py` `LIVE_ACTORS`: code hash, the weights sha256 it plays, `trained_decisions`, loadout and mode.
3. Point `config.finetune.json` at it: `weights`, `weights_sha256`, `base_trained_decisions`, `code_hash`, `data` and a new `run`.
4. Fetch a window and audit it:

```bash
python3 -m tank.v10.official_fetch --out docs/tank/traces/<window>
DATA=docs/tank/traces/<window> OUT=runs/finetune_official_<window> sbatch tank/v10/finetune.sbatch
```

`official_fetch` is a manual one-shot, not the 08:00 HKT daily collector. A fine-tune's base must be the actor that played its traces. Do not fine-tune a different actor on another version's traces.

## The update path, for a sampled export only

The trainer keeps the third fly's update. It runs only when the traces come from an export registered as `sample`, whose logged options have probabilities above 0 (paradigm section 6.6). The objective and schedule are the `objective`, `advantage` and `update` blocks of `config.finetune.json`, and the check is its `check` block:

- the league reward, with Φ rebuilt from the observation `board` and u from ranks, plus an optional Gaussian-initialised observation-only `TraceCritic` residual head (`advantage.value_warmup_epochs`, `value_lr` < 3e-4, `value_hidden`) fitted on training matches only;
- A from `ppo.gae` with λ 0.98;
- the clipped surrogate (clip 0.2) against the frozen starting actor, with optional exact marginalized command-equivalence likelihood (`marginal_likelihood: true`) at the export's sampling `temperature` and a KL controller from 0.8 toward 0.003;
- candidates need a positive held-out gain (or positive match-clustered truncated-IS lower bound `trunc_gain - gain_z * gain_se` when `advantage.gain_z` > 0) and no 5% NLL rise, under chronological or stationary `job_hash` train/holdout splitting;
- one candidate, the best held-out epoch, read once by the play check against the starting weights: head to head on dev 17000–17599 and on the calibration pool on dev 18000–18399 (`docs/tank/V10_CONTINUATION_CHECK.md` section 8; multi-window configs also add `strong_pool` on `strong_anchors` over disjoint dev seeds). A check that died leaves verdict `check_pending`; `python3 -m tank.v10.finetune --check-only --out <run>` resumes it from `<run>/check`.

The epoch log fields, stop reasons and the reading of `finetune.json` are as the third fly documented them. See `docs/tank/V10_FINETUNE_REVIEW.md` from "The warm fly" onward, and this file at commit `71d5d7c`. The seat bars stay 5.0s / 50.0 ms / 1.0s, and the rate stays under the league's 3e-4.

## Continuation from the league weights: three learning, one frozen

Paradigm section 11, and the 4 Dec review `docs/tank/V10_CONTINUATION_CHECK.md`. `tank/v10/continue.sbatch`.

**Status: one run failed its check, and neither 4,000-iteration continuation has flown yet.**

- `runs/continue_2026-12-03/` ran `tank/v10/config.continue.json` at `a7547537` on `gpu-4080-401`. It stopped at iteration 240 with `check_failed`: z −1.593 against the −1.645 required (`docs/tank/traces/2026-12-04_continuation_check/run_reported.json` `run.check`). Nothing was evaluated or exported.
- It is never resumed or resubmitted, and no new bar is applied to it. With its defaults `continue.sbatch` exits 0 at once, `tank.v10.status` reads it as `failed`, and the trainer refuses `--resume`.
- The frozen-seat check it carried is retired, and the guard refuses `config.continue.json` for any new run directory. The file stays as the record of what flew. Why: the review, sections 2–5.
- `tank/v10/config.continue_funded.json` is the baseline funded continuation (`config.continue.json` as flown, on train-stream seed 0, over 4,000 iterations or 1.2×10⁹ decisions, `max_hours` 36, with the pre-registered `play_check`; `docs/tank/V10_CONTINUATION_RESUME.md`).
- `tank/v10/config.continue_boost.json` is the upgraded boost-aligned continuation paradigm over the same 4,000-iteration budget:
  - 40 critic-only warmup iterations followed by 20 linear actor-LR warmup iterations (`actor_warmup_iterations: 20`) and post-step `undo_kl_breach: true` rollback so cold Adam cannot overshoot `1.5 × kl_target`;
  - boost-aligned training curriculum (`learner_loadouts: {"boost": 1.0}`, `past_loadouts` 0.60 boost / 0.10 each other skill, `frozen: 0.20`, championship-weighted `anchor_weights` upweighting `sc45`/`sc51`/`sc35`/`sc1`), plus optional `init_from.snapshots` seeding if late-league exported blobs exist on the GPU host;
  - disjoint dev `play_check` (`head_to_head` 5000–5999, `calibration` `pool` 6000–6399, and `strong_anchors` `strong_pool` harm guard 6400–6799), while keeping the primary 1,200-seed validation bar (`calibration` pool, `ub` < 0 against `a9759ab1…`) unchanged alongside a diagnostic `strong_anchors` validation reading (`STRONG=1`).

**Submit.** Three 48-hour jobs on one run directory (`runs/continue_boost1` for the upgraded boost-aligned recipe, or `runs/continue_funded1` for the baseline recipe), which must be a real directory and not a symlink. Each job's train process stops itself at 36 hours. The other 12 hours hold a look in flight, the final look and the bar: three jobs either way, and the reserve covers that work at 3.4 times the measured time (resume doc section 4).

Baseline funded recipe (Job 1, then Job 2+):

```bash
cd ~/tank && mkdir -p runs/slurm && CONFIG=tank/v10/config.continue_funded.json CONT=runs/continue_funded1 sbatch tank/v10/continue.sbatch
```

```bash
cd ~/tank && mkdir -p runs/slurm && CONT=runs/continue_funded1 sbatch tank/v10/continue.sbatch
```

Upgraded boost-aligned recipe (Job 1, then Job 2+):

```bash
cd ~/tank && mkdir -p runs/slurm && CONFIG=tank/v10/config.continue_boost.json CONT=runs/continue_boost1 sbatch tank/v10/continue.sbatch
cd ~/tank && mkdir -p runs/slurm && CONT=runs/continue_boost1 sbatch tank/v10/continue.sbatch
```

To queue a job behind the running one, add `--dependency=afterany:<job id>` after `sbatch`. A job that starts after the run has ended reads `done` or `failed` and exits 0. A slower node needs a fourth job, which is the same job-2 line.

**What every job reads first.** Before preflight it runs:

```bash
python3 -m tank.v10.status --run runs/continue_funded1
```

The job writes that reading to `runs/continue_funded1/status.json`, before training and again after it. Run by hand, the same command reads the run without a GPU and writes nothing. It names one phase:

| Phase | What the job does |
|---|---|
| `new` | Write the run-local config with the bench's workers, preflight, then train from `init_from`: a weights-only load of `a9759ab1…` and the league critic |
| `train` | Preflight, then `train.py --resume` from the run's own `ckpt.pt`: weights, optimizers, league, the three RNGs, counts, and the play check. A look in flight continues from the rows on disk, and a finished look is not played again |
| `evaluate` | The final look passed on `latest.bin`: the bar and the field reading, then the export only if the bar passes |
| `done` | Print the merged bar and field reading and exit 0 |
| `failed` | The check stopped or failed the run: exit 0, with nothing evaluated or exported |
| `refused` | Exit 1 with the problems, before preflight |

The full list of what `status` checks is in section 6 of the resume doc, and the meaning of each log ending is in its section 7.

**What flew** (the record):

- **Start.** A weights-only load of `runs/main1/weights/latest.bin` (`a9759ab1…`) and of the critic weights in `runs/main1/ckpt.pt`. `runs/main1` is read, never written.
- **Tables.** `self` 0.35, `frozen` 0.15 (three learner seats and the start, frozen, boost, argmax), `past` 0.25, `anchors` 0.2, `farm` 0.05.
- **Learning.** Entropy 0.002, actor lr 1e-4 (adaptive within 1e-5 to 2.5e-4), critic lr 2.5e-4, all below 3e-4. Seed 3 of the train stream. At most 3×10⁸ decisions and 36 hours of training.
- **Check (retired).** 40 critic-only iterations set the baseline of the frozen seat's utility, and at iteration 240 the mean over iterations 141–240 had to be below it by 1.645 se.

**What the funded continuation carries** (review sections 6 and 7, resume doc section 3).

- **The same start, tables and learning as what flew**, on train-stream seed 0.
- **Play check.** A `play_check` plan, fixed in the config before the run and required by `guard.check_continuation`. Readings, seeds, z 1.645 and harm z 2.576 are those of section 6.6 of the review. Only the looks moved, to cover 4,000 iterations:
  - looks at 240, 1000, 2000 and 3000, with futility from 2000, and the final look at the end;
  - head to head on dev 15000–15999;
  - the calibration pool on dev 16000–16399.

  Interim looks can only stop the run; only the final look can pass it. On resume, the plan and the run's end (`run.iterations`, `run.max_decisions`) cannot change, with or without `--accept-change`.
- **Files.** Each look writes:
  - `weights/look_<iteration>.bin`;
  - the rows and `look_<iteration>.json` in `check/`;
  - a `look iteration …` line in `train.log`;
  - an entry in `run.json` `play_check.looks`, with both readings, the decision, the reason, and `frozen_seat_diagnostic` (`"decides": false`).

  `run.json` `jobs` records each job's Slurm id, host, start iteration and module hashes.
- **Decisions.**
  - `play_check.status` `stopped` or `failed`: `check_failed`, nothing is evaluated or exported, and the run is never resumed.
  - `running` after a job: the train process hit `max_hours` before the run's end. Submit the job-2 line; it resumes training and any look in flight.
  - `passed`: the job checks that `latest.bin` is the final look's weights, then writes:
    - `val_vs_league.json`: the bar, six 200-seed chunks merged;
    - `field_vs_league.json`: the same seeds with every opponent `a9759ab1…`;
    - `tank_v10_export.js`, only if the bar passed with `ub` < 0 and no errors, faults or forfeits.

    A passed play check is not the bar. Read the candidate as no better than the league weights unless `val_vs_league.json` has `ub` < 0. The job tips nothing.

Before `deps.sh` the job exits on:
- a missing gate or bench;
- a `CONT` whose `run.json` says `check_failed` (exit 0);
- a `CONT` without a checkpoint when no `CONFIG` is given, or one with a checkpoint but no `config.json`;
- start or reference weights with the wrong sha256, or that are symlinks;
- a run directory inside `runs/main1`;
- a `CONT` that another job holds (`flock` on `CONT/job.lock`).

At start the trainer also refuses:
- a critic checkpoint whose saved actor is not `a9759ab1…`;
- any symlink among the run directory, its `weights/` and their parent, or among the source files and their directories. If `~/tank/runs` is a symlink on the host, use `CONT=` and a real directory.

**Overrides.**
- `CONT=<dir>` names the run. A new run uses a new directory.
- `EVAL=0` stops after training.
- `CONFIG=<file>` names job 1's config. On a resume it may be left out; if it is given, it must equal the run's `config.json` apart from `rollout.workers`. It must pass `guard.check_continuation`:
  - every lr in (0, 3e-4);
  - a frozen share only with `init_from`;
  - a critic warm-up of at least one iteration;
  - a valid `play_check`;
  - no `continuation.check`.
- `REF` must stay the league weights. The job refuses another file.
