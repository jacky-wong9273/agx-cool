# Fly the official-MAIN audit and the measurements before any new training

These are the exact farm commands that follow the 3 Dec review, `docs/tank/V10_FINETUNE_PARADIGM.md`. Nothing on this page tips, posts or writes `tank/runscript.js`. Nothing resumes the Stage 2 league in `runs/main1` or writes into it or the three fine-tune runs; the continuation writes a new directory. None of it has been run yet: the branch that wrote this page ran only local tests on a CPU VM.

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

## Order of work

Revised by paradigm section 11.2:
1. **The continuation** (last section of this page). It stops itself at iteration 240 unless the learners beat the frozen start head-to-head.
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
git fetch origin cursor/tank-v10-finetune-paradigm-review-1ea0
git checkout cursor/tank-v10-finetune-paradigm-review-1ea0
sha256sum runs/main1/weights/latest.bin
sha256sum runs/finetune_official_2026-12-01_adv/weights/latest.bin
sha256sum runs/finetune_official_2026-12-01_adv/tank_v10_finetune_export.js
```

The checksums must be `a9759ab1…`, `582b829e…` and, for the export the sbatch wrote, `3f7fbae5…`, the live v13 file. Leave the first, warm and advantage fine-tune directories where they are. Do not check out this branch inside a checkout that a running evaluate is reading.

Optional, on CPU: check that this checkout rebuilds v13 byte for byte. It should print `2000194298 487860 3f7fbae51da52d6e656fa150958c026903a53893363adfe63b927062debc9f04`. A mismatch means this checkout's `agent.js` or `export.py` is not the program that played v13, and M0 would audit a different program.

```bash
python3 -c 'import hashlib,json,numpy as np; from tank.v10.export import build; d="runs/finetune_official_2026-12-01_adv"; w=np.fromfile(d+"/weights/latest.bin","<f4"); t=json.load(open(d+"/run.json"))["trained_decisions"]; s=build(w,{"mode":"argmax","loadout":"boost"},"trained on %d decisions (run.json)." % t).encode(); print(t, len(s), hashlib.sha256(s).hexdigest())'
```

## M0: provenance audit of v13

The same node class as the league job: HKU `gpu2gate1`, partition `batch`, one GPU, `--cpus-per-task=4`. Submit from `~/tank`, because Slurm opens `runs/slurm/` relative to the submit directory.

```bash
cd ~/tank && mkdir -p runs/slurm && sbatch tank/v10/finetune.sbatch
```

The sbatch uses these defaults:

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

- If `val.json` or `field.json` has `ub` < 0, the final league weights beat the older snapshot. Condition 1 of `docs/tank/V10_SELFPLAY_FEASIBILITY.md` then holds. The continuation is already built (last section of this page), and its own in-run check gates it whatever M2 says (paradigm section 11.2).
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

Read the candidate as no better than the league weights unless `val_vs_league.json` has `ub` < 0. A screen's dev delta is not this bar. It chose among epochs, so it is biased toward luck. The expected minimum of three null screens is −0.0129, and the advantage fly's chosen −0.0125 sits at that expectation (`review.json` `flies.adv_selection`).

## Overrides and refusals

- `OUT=<new dir>` writes elsewhere. A directory that already holds `weights/latest.bin` or `finetune.json` is refused, and so is the run directory that holds the starting weights.
- `CONFIG=<file>` picks another config, and `EXPECT` becomes that file's `weights_sha256`. `finetune.py` refuses:
  - a `code_hash` that is not in `LIVE_ACTORS`;
  - a `weights_sha256`, `loadout` or `base_trained_decisions` that does not match the actor registered for that hash;
  - argmax agreement below 0.999 after labelling;
  - an `lr` of 3e-4 or more, or a `kl_coef` of 0 or less;
  - a config without a `screen`, or with a screen on validation or test, or with `max_delta` above 0.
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

The trainer keeps the third fly's update. It runs only when the traces come from an export registered as `sample`, whose logged options have probabilities above 0 (paradigm section 6.6). The objective, schedule and screen are the `objective`, `advantage`, `update` and `screen` blocks of `config.finetune.json`:

- the league reward, with Φ rebuilt from the observation `board` and u from ranks;
- A from `ppo.gae` with Φ as the critic and λ 0.98;
- the clipped surrogate (clip 0.2) against the frozen starting actor, with a KL controller from 0.8 toward 0.003;
- candidates need a positive held-out gain and no 5% NLL rise;
- a 200-seed dev screen against the starting weights.

The epoch log fields, stop reasons and the reading of `finetune.json` are as the third fly documented them. See `docs/tank/V10_FINETUNE_REVIEW.md` from "The warm fly" onward, and this file at commit `71d5d7c`. The seat bars stay 5.0s / 50.0 ms / 1.0s, and the rate stays under the league's 3e-4.

## Continuation from the league weights: three learning, one frozen

Paradigm section 11. `tank/v10/continue.sbatch` with `tank/v10/config.continue.json`. Not submitted by the branch that added them.

- **Start.** A weights-only load of `runs/main1/weights/latest.bin` (`a9759ab1…`) and of the critic weights in `runs/main1/ckpt.pt`. `runs/main1` is read, never written.
- **Tables.** `self` 0.35, `frozen` 0.15 (three learner seats and the start, frozen, boost, argmax), `past` 0.25, `anchors` 0.2, `farm` 0.05.
- **Learning.** Entropy 0.002, actor lr 1e-4 (adaptive within 1e-5 to 2.5e-4), critic lr 2.5e-4, all below 3e-4. Seed 3 of the train stream. At most 3×10⁸ decisions and 36 hours of training, which leaves 12 of the job's 48 hours for the evaluation.
- **Check.** 40 critic-only iterations set the baseline of the frozen seat's utility. At iteration 240 the mean over iterations 141–240 must be below the baseline by 1.645 se. Otherwise the job stops with `check_failed`, and evaluates and exports nothing.
- **Bar.** The unchanged 1200-seed validation against `a9759ab1…`, with the `--field` reading next to it. No tip without `ub` < 0.

**Submit** (after the checkout section above; the two Stage 1 gates and `runs/bench.json` from the league job must be in place):

```bash
cd ~/tank && mkdir -p runs/slurm
sha256sum runs/main1/weights/latest.bin   # a9759ab1…
ls -l runs/main1/ckpt.pt                  # the league's last checkpoint; its saved actor must be a9759ab1…
sbatch tank/v10/continue.sbatch
```

The job writes `runs/continue_2026-12-03/`. Submitting the same file again resumes training from its `ckpt.pt`, or continues the evaluation chunks, and does nothing once `run.json` says `check_failed`.

Before `deps.sh` the job exits on:
- a missing gate or bench;
- start or reference weights with the wrong sha256, or that are symlinks;
- a run directory inside `runs/main1`.

At start the trainer also refuses:
- a critic checkpoint whose saved actor is not `a9759ab1…`;
- any symlink among the run directory, its `weights/` and their parent, or among the source files and their directories. If `~/tank/runs` is a symlink on the host, use `CONT=` and a real directory.

**Read while it runs** (`runs/continue_2026-12-03/`):

- `train.log`. The first line has `init_from=a9759ab1ae81`. After that there is one line per 100 matches up to match 1,000, then one per 1,000. Each line ends with `phase` (`critic_warmup` for iterations 1–40, then `learn`) and the frozen seat's `frozen_utility` mean and table count for that iteration.
- `log.jsonl`. One row per iteration with `phase` and `frozen_utility` [mean, tables]. Iteration 240 also has `check`.
- `run.json`:
  - `initialization`: the weights-only provenance, with the start's path and sha256, the critic's checkpoint and sha256, the frozen copy, and what was not carried;
  - `trained_decisions` (2,000,107,094 plus `run_decisions`);
  - after iteration 240, `check`, with `baseline`, `window`, `diff`, `se`, `z` and `passed`.

**Decision.**

- **`check.passed` false.** The job stops at iteration 240 (about 5 hours) with nothing evaluated. More of the same league is not improving this actor head-to-head. Do not resubmit the same continuation. The next lever has to change what the simulator trains against, and that needs its own review (paradigm section 11.4).
- **`check.passed` true.** Training goes on to the cap, and the job then writes:
  - `val_vs_league.json`: the bar, six 200-seed chunks merged;
  - `field_vs_league.json`: the same seeds with every opponent `a9759ab1…`;
  - `tank_v10_export.js`, only if the bar passed with `ub` < 0 and no errors, faults or forfeits.

  A pass of the in-run check is not the bar. Read the candidate as no better than the league weights unless `val_vs_league.json` has `ub` < 0. The job tips nothing.

**Overrides.**
- `CONT=<new dir>` writes elsewhere.
- `EVAL=0` stops after training.
- `CONFIG=<file>` picks another config, which must pass `guard.check_continuation`: every lr in (0, 3e-4), a frozen share only with `init_from`, the warm-up and the window before the check, and the check inside the run.
- `REF` must stay the league weights. The job refuses another file.
