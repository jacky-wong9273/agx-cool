# INTENT — Tank v8.12 break/star/path dial + 40k curriculum (Jacky GO via Tank Expert 2026-10-26)

**Status:** LOCKED (Jacky GO via Tank Game Expert 2026-10-26 Asia/Hong_Kong). AD defaults locked below where Expert restated high-level GO without alternate closed forms.  
**Base:** `train/tank-v8.11` @ `802f1d43` (#105 tip-artifact TEST LIVE).  
**Target after land:** `train/tank-v8.12` (PA lands after AD HARD-BLOCK PASS).  
**Tip:** late TEST only after `tip.json` + AD HARD-BLOCK PASS + Jacky tip go. **Not MAIN.** Soft hold tip / `--full` until PASS + land + Jacky cold.  
**Amended:** v8.12a, Amendment A at the end of this file (Jacky GO 2026-10-31). `--full` is v8.12a. The locked sheet below runs unchanged as `--curriculum v812`.

## Why (Expert LIVE soft dig n=8 on v8.11 TEST tip)
- LIVE tip mean score **0.208** (places 2×2 / 3×1 / **4ths×5** — not 5ths) vs tip.json mean_place 1.0 — soft flags, not paste fail.
- Break farm: **129/387** shots → break (37% rico→break); **29%** of those with enemy Chebyshev≤3 (jobs e.g. `57e2fb3d`).
- Stars: **us 1 vs opp 99** — star under-valued / path not pulling hard enough near the star.
- Keep v8.11 parallel trunks + ability-on + trunk isolation (Jacky own words). MAIN held.

## Keep from v8.11 (no change unless conflict)
- Shared encoder + three parallel trunks; ability-on for move/shoot; ability skip-on-CD; three GAE streams; no summed-reward V.
- Repair force (repair loadout, hp < 3, ready).
- Move: life stepped −0.25/−0.75/−1; invalid −0.5; repair kit +(2.5−hp); grass idle; idle −0.05 (exempt grass ∪ path-closer); empty wave −1.
- Shoot: kill +3; own ricochet −3; rival-hit chip **none**.
- Ability: idle −0.2·e^{t/50}; active −2 once on cast tick + additives while effect up.
- Sample cadence + materialized `train.sbatch`; tip late-block / no early tip invent.
- Materialized `tank/v8` (no symlinks).

## Changes (Jacky locks)

### Term S' — Break dial (shoot trunk)
| Signal | Pay |
|--------|-----|
| Breakable | **+0.01** (was +0.05) |
| Break **with opponent in sight** | **additional −0.02** per break |

**In sight (locked):** living enemy with Chebyshev ≤ 3 **OR** axis LOS.  
**Axis LOS (AD default):** same row or same col; clear of solid / breakable walls between (reuse existing ricochet/LOS or arena line-of-sight helper if present; else implement clear axis scan). Net with opponent in sight: +0.01 − 0.02 = **−0.01**. No opponent in sight: **+0.01**.

### Term M' — Star scale
| Signal | Was (v8.11) | v8.12 |
|--------|-------------|-------|
| Star pickup (move) | +2 | **+6** (3×) |
| Ability active per star | +2 | **+6** (AD default: same star rule, scale all star terms) |
| Move half-share per active star | +1 | **+3** |
| Ability active per kill / move half | +3 / +1.5 | **unchanged** |

### Term P' — Dynamic path α/β (Δ-distance only; no mid-zero; no wave cap)
Open-tile BFS length to **live star**, else map center. Pay only on Δ.

**Locked AD formula:** `d` = path length **after** the step; `d_max` = documented fixed bound (prefer existing map path diameter const, else 40); `u = clip(d / d_max, 0, 1)`.

```
α(d) = α0 · exp(γ · (1 − u))   # exp↑ as d → 0 (toward live star)
β(d) = β0 · exp(γ · u)         # exp↓ as d → 0
α0 = 0.04, β0 = 0.06, γ = 1.0
```

Do **not** reintroduce mid-zero β dial or path wave cap.

### Term C' — Curriculum 40k + LR re-warm (4k / 28k / 8k)
| Block | Rounds | Mode |
|-------|--------|------|
| Path-warm | 0–4k | reuse v8.10/v8.11 path-warm / elevated path sheet if present; else elevate path α0/β0 only for this block and document |
| Standard | 4k–32k | nets-only (no teachers) |
| Teachers | 32k–40k | v5 + v6 + nets (same late mix as v8.11 late) |

**LR re-warm every 4k:** reset LR schedule / warm LR only — **no** weight reset, **no** optimizer-state reset.

`--curriculum v812` for this sheet; keep `v811` / `v810` / `v89` ablations.

## HARD-BLOCK gates (AD before PA land)
1. Break +0.01; −0.02 when opponent in sight (Chebyshev≤3 ∨ axis LOS); unit tests sign/trigger/opposite.
2. Star pickup +6; active star +6; move share +3; kill additives unchanged.
3. Path: Δ-only; dynamic α/β per locked formula; mid-zero unused; no wave cap.
4. Curriculum 40k (4k/28k/8k) + LR re-warm every 4k without weight/opt reset.
5. v8.11 trunks / ability-on / repair force / three GAE / sample cadence / tip late-block preserved.
6. `python3 -m unittest tank.v8.tests.test_v8` exit 0.
7. Docs: `docs/tank/v8/INTENT_v8_12.md`, update TRAINING.md / REPORT.md why/what citing LIVE dig (mean 0.208, 4ths×5, break farm, stars 1 vs 99).

## Success
Draft PR into `train/tank-v8.11` @ `802f1d43`. AD HARD-BLOCK → PA land `train/tank-v8.12` → Jacky cold `--full` → Expert soft-watch. Tip late TEST only. **No MAIN tip.**

## AD implementation notes (closed forms the lock left open)

These do not change the locked dials. They record the defaults used where the lock said "prefer existing" or "else elevate".

- **`d_max = 40`.** There is no named map-path diameter constant. `PATH_FAR` is `2 * MAP_SIZE` (42) and is the unreachable-cell sentinel, not a diameter. The 21-map corner-to-corner Manhattan span is 40, which is the lock's fallback. `u = clip(d / 40, 0, 1)`. A distance of `PATH_FAR` clips to `u = 1`.
- **Path-warm elevates α0/β0 only, four times, then anneals.** v8.11 has no elevated path sheet. v8.10's elevated sheet is the flat dial plus the mid-zero scale and the ±1 wave cap, which this cut does not bring back. Warm round 1 uses α0 = 0.16 and β0 = 0.24 (4 × 0.04 / 0.06, the same multiple v8.10 used). They anneal linearly to 0.04 / 0.06 by round 4000 and stay there. γ = 1 and `d_max` = 40 do not move. The exp formula stays on every round. No mid-zero. No wave cap.
- **LR.** Path-warm keeps the v8.10/v8.11 warm Adam peak 5e-3 and floor 5e-4. Nets-only cold-starts the train schedule (`--lr` 1e-3 to `--lr-end` 1e-4). Late stays on that train schedule. Every 4000-round block re-warms the learning rate (50-round linear ramp, then cosine). The first block of each schedule enters at LR 0. A later block enters at the previous block's last LR. Weights are not reset. Adam moments are not reset. The same optimizer objects run the whole way.
- **Sight timing.** "In sight" is sampled when the tile breaks, before that cell is opened, so the wall being broken still blocks axis LOS. Chebyshev ≤ 3 does not look at the wall. A dead seat does not count. Cloak and grass do not hide a seat from this dial.
- **`--full` selects v812.** `--curriculum v811`, `v810`, and `v89` stay. v8.12 uses the v8.11 parallel trunks, ability-on, repair force, three GAE streams, sample cadence, materialized `train.sbatch`, and late-only tip. No `tip.json` is written by this change.

---

## Amendment A — v8.12a (Jacky GO 2026-10-31)

**Status:** Jacky's own words on [PR #109](https://github.com/jacky-wong9273/agx-cool/pull/109) @ `f6ab4f5`: "Approved, follow Claude recommendations and implement the training". That approves `docs/tank/PLAN_v8_12_pretrain_2026-10-31.md` on that PR. It covers every **[amends lock]** item there (TK-M1, M2, M3, R1, R2). The plan's open questions take its recommended answers. The cut is amended in place as v8.12a, not cut as v8.13. The grass floor is −0.5. R1 (behaviour clone) runs now, not after a fixes-only run.  
**Base:** `train/tank-v8.12` @ `e510bbb9`. No run has consumed that commit.  
**`--full`:** `--curriculum v812a`. `VERSION` is `v8.12a`, so the first log line reads `VERSION tank-v8.12a` and the banner reads `tank v8.12a … curriculum=v812a sheet=v812a`.  
**Ablation:** `--curriculum v812` is the locked sheet above, byte for byte. It keeps `--eval-rounds 3 --scripted-tables 3` and the point-reading pick.  
**Tip:** unchanged rule (late block only, TEST only, Jacky tip go). The TK-M6 gate is added in front of it. **MAIN stays v7.** `tank/runscript.js` is untouched.

### Why

The RL line has never learned the game's main scoring channel. v8.11 nets collected 0.037 / 0.081 / 0.009 stars per match in warm / nets / late. MAIN v7 collects 6.01 live (n = 2,294, mean place 2.435 ± 0.025). Two unbounded terms blew up v8.11's value function (round 31,600: ev −3,819.7, v_loss 1.5 × 10¹⁴; minimum grass seat-match −5.7 × 10¹¹). The locked path term pays a dither cycle in path-warm (+0.122 per 2 ticks at d = 1) and books target switches as movement. Held readings of 4–5 matches per net picked a tip that went 3.375 live. Evidence: `docs/tank/REVIEW_training_paradigm_reward_2026-10-31.md` §2 and `docs/tank/traces/pretrain_2026-10-31/` on PR #109.

### What changes (by plan ID)

| ID | Lock term | v8.12a | Code |
| --- | --- | --- | --- |
| TK-M1 | keep-list "grass idle" | `max(0.5 − 0.5·e^{t/50}, −0.5)` per tick. Equal to the locked term for t ≤ 34; returns −0.5 from t = 35 without evaluating exp | `reward.py::v812a_grass_idle_pay` |
| TK-M2 | keep-list "ability idle" | `max(−0.2·e^{t/50}, −0.5)`. Equal for t ≤ 45; −0.5 from t = 46 without exp | `reward.py::v812a_ability_idle` |
| TK-M3 | Term P′ β(d), keep-list idle exemption | Path pay is `Φ(d′) − Φ(d)` with `Φ(d) = −∫₀^d α(x) dx`, α the locked α(d). β0 is not read. Re-baseline with no pay when the target key changes. The idle −0.05 is charged when alive, off grass, and d′ is **not a new best** distance for the current key | `reward.py::v812a_path_phi`, `v812a_path_shaping`; `sim.py::_v812a_path_pay`, `_rewards_v812` |
| TK-M4 | — | 16 new tests (`V812ATests`); suite 211 tests, exit 0 (9 skip on platform trace fixtures not in this tree) | `tests/test_v8.py` |
| TK-M5 | — | MAIN v7 as frozen teacher id 6. Pool `(0, 1, 2, 3, v5, v6, v7)` | `frozen/v7.js`, `frozen/PROVENANCE.md`, `train.py::_v812a_league` |
| TK-M6 | — | Paired sim gate vs v7 before any TEST tip | `gate_v7.py`, `gate.sbatch` |
| TK-M7 | — | 40 held matches per net per reading. Pick on `checkpoint_score + 1.645·SE(place)`. Each new tip is replayed on 40 fresh-seed matches; both readings are kept | `train.py::apply_defaults`, `summarize_eval`, `pick_score`, `fresh_rescore_tip` |
| TK-R1 | paradigm | Behaviour clone of v5 / v6 / v7, then RL from the clone with `β_t·KL(π_θ ‖ π_BC)` per trunk, β 0.1 → 0 linearly by round 8,000 | `bc.py`, `actions.py::heads_from_realised`, `train.py --bc-init --bc-kl0 --bc-kl-rounds` |
| TK-R2 | Term C′ | Teachers seated from round 1: odd warm/nets rounds and every late round walk a 4-of-7 cycle over {4 nets, v5, v6, v7}. Even warm/nets rounds are the 4 nets | `train.py::v812a_cycle`, `v812a_seating` |
| TK-O1 | — | One `v812a-counters` line per logged round | `train.py::format_v812a_counters` |
| TK-O2 | — | 4,000-round pilot, clone first | `pilot.sbatch` |
| TK-K1 | keep | Star +6 / +6 / +3 and break +0.01 / −0.02 unchanged | — |

Not changed: blocks 4k / 28k / 8k, LR re-warm every 4,000 rounds without a weight or Adam reset, path-warm α0 0.16 → 0.04, γ = 1, `d_max` = 40, the star scale, the break dial, kill +3, own ricochet −3, life stepped −0.25 / −0.75 / −1, invalid −0.5, repair kit, empty wave −1, repair force, three GAE streams, the v8.11 trunks, sample cadence, `v812_eval_due` cadence, late-only tip. TK-O3 (refresh `exports/summary.json`) is not done: that file is written by an export of a trained net, and no v8.12a net exists yet.

### Closed forms the plan left open

- **Φ.** `k = α0·e^γ·d_max/γ`. For d ≤ `d_max`, `Φ(d) = −k·(1 − e^{−γd/d_max})`. Past `d_max` the slope stays α0: `Φ(d) = Φ(d_max) − α0·(d − d_max)`, so the unreachable sentinel `PATH_FAR` (42) is finite. Φ(0) = 0. The slope at d is the locked α(d): 0.109 at d = 0, 0.04 at d = 40. A step and its reverse sum to exactly 0.
- **Target key.** `(open_version, v89_path_targets())`, the key the path grid already caches on. A star spawn, another seat's pickup, and a wall opening each change it. Rules per tick, in order: dead → pay 0 and drop the mark; own pickup this tick (any star, not only the last live one) → pay `Φ(0) − Φ(mark)`, count as progress, clear the mark; no mark or key changed → mark = best = d′, pay 0, no progress; else pay `Φ(d′) − Φ(mark)`, progress = d′ < best, best = min(best, d′).
- **Dither counter.** An away step followed by a return to at most the away-from distance, at d′ ≤ 11. Counted, not paid.
- **Seating.** `v812a_cycle` is every 4-subset of the 7-pool in lexicographic order (35 blocks, each id in 20). Before round 32,001, an odd round n uses block `(n − 1)/2 mod 35`. From round 32,001, round n uses block `(n − 32,001) mod 35`. Seats rotate by `offset mod 4`. Block 0 is the four nets, so 1 odd round in 35 is still nets-only. One match per round, no duplicate id.
- **Held eval.** `--eval-rounds 20` four-net matches plus `--scripted-tables 80` tables of `[net, v7, v5, v6]`, assigned round-robin, so 40 matches per net. SE is the sample sd of that net's per-match places over √n. `checkpoint_score` is unchanged. The pick key is `checkpoint_score + 1.645·SE`. `--pick-z 0` gives the point reading.
- **Fresh re-score.** Only when a reading writes a new `tip.json`. Same size as the selection league, seeds offset by `900,001 + round`. `tip.json` and the pick's `topK.json` gain `selection`, `fresh`, and `drift` (= fresh − selection checkpoint score).
- **Gate.** For seed s in a held set (`--seed-base` 61,000,000, disjoint from train, held-eval, and BC seeds) and rotation r: A = `rotate([cand, v7, v5, v6], r)`, B = `rotate([v7′, v7, v5, v6], r)`, same match seed. Δ = place_A(cand) − place_B(v7′), tie-shared, 1-indexed. The SE unit is the seed (mean over its 4 rotations). Pass: n ≥ 200 seeds and mean Δ + 1.645·SE < 0. The 1-vs-3 table `[cand, v7, v7′, v7″]` is reported, not gated. `--fidelity N` plays `[v7, v5, v6, v7′]`.
- **Clone.** Rollouts are `[v5, v6, v7, v7′]` in 4 rotations; in half of them the last seat is a fresh sampling net. Labels are the step the simulator realised before the seat's next sample, not the returned command list. A head the net's mask forbids at that sample is left out of the loss. Loadout inputs are randomised per row, so move and shoot do not key on the teachers' shield. Value heads fit the per-trunk v8.12a returns. Gates: (a) parity ≥ 95% on a re-simulated sample; (b) the greedy clone as `[bc, v7, v5, v6]` collects ≥ 3 stars per match. `--bc-init` loads `bc.pt` into all four nets and turns on the KL term (default β0 0.1).

### Gates

| Stage | Gate |
| --- | --- |
| Before RL | `bc.py` exit 0 (parity and stars). `train.sbatch` stops on a failed gate. `BC_GATE=warn` continues from the clone, and `SKIP_BC=1` runs plain v8.12a RL; both are Jacky's call. On the build VM the clone passed parity (98.2%) and failed stars at 200 and 1000 matches (0.21, 0.19); see `TRAINING.md` |
| Before `--full` | `python3 -m unittest tank.v8.tests.test_v8` exit 0. TK-M5 fidelity read. TK-O2 pilot counters read. Jacky cold |
| Before a TEST tip | `tip.json` with its `fresh` reading. `gate_v7.py` pass on the tip's weights at n ≥ 200 seeds × 4 rotations. Jacky tip go. Late TEST only |
| After a TEST tip | TEST n ≥ 50 live matches, mean place with SE against v7's 2.435. MAIN stays v7 until then |

### Site sbatch (Jacky 2026-11-02)

The GPU node (`gpu2gate1`) rejected `#SBATCH --partition=EDIT_PARTITION` and a module/venv setup. The locked line is `#SBATCH -p batch --nodes=1 --gres=gpu:1 --cpus-per-task=4 --time=48:00:00 --mail-type=ALL`, then `. $HOME/anaconda3/etc/profile.d/conda.sh` and `conda activate base`. The tree is `~/tank` and the trainer is `bash tank/v8/run.sh`. Do not change the partition or drop the conda lines. Full note: `docs/TRAINING_SBATCH.md`.

### Falsifiers carried from the plan

- **M1:** a pilot with as many ev < −1 updates as v8.11 and no grass row below −600 means the explosions had another cause.
- **M3:** if stars/match in a Φ arm falls more than 2 SE below an α/β arm in a 4k warm A/B, the asymmetric push mattered.
- **M5:** if sim v7 is far from its live numbers, M6 is not meaningful until the sim is fixed.
- **M6:** if the v8.11 TEST tip passes, the gate is miscalibrated.
- **M7:** if the pick's fresh reading stays within 0.1 of its selection reading, selection bias is small at n = 40.
- **R1:** clone-initialised nets below 1 star/match after 4k RL rounds means the deficit is not exploration; audit feature and action parity for pickups.
- **R2:** if, by round 8,000, nets' stars/match in teacher rounds is not above nets-only rounds by more than 2 SE, seating alone does not teach.

### Continue from an exported net (Jacky 2026-11-03)

Standing requirement for every later tank train. Not an amendment of the locked reward sheet. Not built.

Jacky, ~10:05 HKT: "I will restart this time. In the future, document that we should need a restart from an existing net feature."

`v812a-pilot-139954` finished path-warm (`warmup_ran=4000/4000`, `rounds_ran=4000/4000`) and exported `net_00`–`net_03` (`.js` and `.weights.json`). Warm writes no `checkpoints/last` and no Adam. `best.js` is net_00 because `best_round` is None. The trainer has no `--load-export` and no `--start-round`, so a new `--full` begins at round 1. This 40k is his cold restart: `BC_GATE=warn sbatch tank/v8/train.sbatch`. It does not load that export. Do not tip the warm files. MAIN stays v7.

The next trainer must continue from an exported net set at a curriculum boundary. For v8.12a the boundary after path-warm is round **4001**. The first cut is weights-only: load the four `net_XX.weights.json` states (or `checkpoints/last/net_XX.pt` when a later run wrote them), new Adam, and the v8.12a schedules for that round number. Cold BC plus round 1 remains how a new run starts. It is not a way to join a finished warm to the 28k nets block. Detail and the file format are in `docs/tank/v8/TRAINING.md` under "Continue from an exported net".
