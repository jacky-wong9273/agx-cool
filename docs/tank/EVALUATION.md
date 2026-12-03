# Tank evaluation protocol: offline paired tests, labels, streams, live gates

**Status:** adopted on branch `cursor/tank-eval-labels-sc39-986d` (parent main `ab08d077`) for every tank dig from sc39 on.

**What it supersedes.** It replaces two older practices:
- the FAIL → "stay stopped" reading;
- the raw early-naked ≤ 120 kill.

**Historical decisions.** These are kept verbatim in the table at the end and in `docs/tank/eval/history_sc2_sc38.json`. None is erased.

**Code:**
- `tank/scripted/labels.py` holds the labels.
- `tank/scripted/evaluate.py` `check_stream` and `docs/tank/SEED_REGISTRY.json` cover streams.
- `tank/scripted/harness.py` `cmd_hash` and `AimedLine` cover implementation and mechanism readouts.
- `tank/scripted/aimline.py` holds the aimed-line statistics.

**Tests:** `tank/scripted/tests/test_labels.py`, `test_aimline.py`, `test_aimline_stats.py`, `test_release.py`.

## 1. Signs and units

**Offline place delta.** Δ = cand − ref mean place.
- Place runs from 1 (best) to 4, with shared ranks on ties.
- Each seed is one mixture table: `[cand|ref, o1, o2, o3]`, played in 4 rotations with the same match seed. Its value is the average over the rotations.
- **Negative is better.**
- The sample is n seeds, which gives 4n matches per arm.

**Live rating.** This is `tank.scripted.live.rate` rating points on a frozen board. **Higher is better.**
- A one-sided 90% bound is the 10th percentile of 300 bootstraps.
- Seeds 7 and 11 are bootstrap RNG seeds. They are a Monte-Carlo stability check, not two samples.

**Mixing scales.** Offline place and live rating are different scales. An offline Δ never turns into a rating claim.

## 2. Uncertainty

- **Place SE:** SE = sd(seed means, n − 1) / √n. It is clustered by seed, because rotations share a table.
- **Bounds:** UB = Δ + 1.645·SE and LB = Δ − 1.645·SE, both one-sided at 95%.
- **Paired binary outcomes** (early-naked, any per-match flag):
  - Only discordant matches carry information.
  - Report the counts (cand-only vs ref-only) and the exact McNemar p.
  - The rate-difference SE is seed-clustered when rows are available.
- **Bootstrap:** a ratio statistic (for example a hazard ratio) uses a seed-cluster percentile bootstrap with a fixed RNG seed, stated in the preregistration.
- **Reporting:** always give n, Δ, SE, LB and UB. "Raw counts +1 / −4" is not a result.

## 3. Labels

Every paired result gets exactly one primary label from `labels.decide`.

| Label | Meaning | Rule |
|---|---|---|
| **II** | Implementation-invalid or null | The commands never differ from the reference (`cmd_hash` equal on every row), or the bytes do not do what the dig says. No place statistic can rescue it. |
| **S+** | Supported helpful | A prespecified confirmatory test on an unused stream with UB < 0. The inequality is strict, so UB = 0 is not a pass. |
| **H (fw)** | Supported harmful, robust to multiplicity | LB > 0 at the Bonferroni z for every test run on that stream |
| **H (nominal)** | Supported harmful, nominal only | LB > 0 at z 1.645 only |
| **I** | Inconclusive | Neither of the above. "Nominal better" marks UB < 0 on an exploration stream: it needs a fresh confirmatory test and cannot promote. |

**Test-invalid (TI)** attaches to a decision, not to a result. It means the test that decided the old verdict could not answer its question. The known cases are:
- a tie read as a pass (sc27);
- a proxy kill on noise (sc35's 121 vs 120, which was 3 vs 2 discordant matches);
- a proxy "improvement" on noise (sc36 and sc38, 10 vs 14 discordant);
- a bar forced identical by design (sc37 and sc38, whose tick-gated levers cannot move a tick < 400 flag);
- a pass without a confirmatory test.

**How to read the old words:**
- **FAIL / "stay stopped".** Read it as "no improvement established at this setting". It closes nothing unless the label is H.
- **Retiring a setting.** Only H (fw) retires a setting: sc4, sc8 and sc21. H (nominal) settings (sc6, sc20, sc25, sc26) are not revived without a new reason.
- **Strategy, not knob.** The collective record of one-knob retuning of sc1's tuned `P` values on this benchmark is a strategy-level negative: 25 of 31 non-tied point estimates are worse than sc1. It does not invalidate any single direction.

**What this repair does not show:**
- It does not show that the early-naked proxy is irrelevant.
- It does not show that any inconclusive candidate is safe.
- It does not show that any offline gain carries to live play.

## 4. Implementation validity

These checks run before any place statistic.

- **Null check.** A per-seat `cmd_hash` covers each decision's tick, loadout, and sanitized command queue. Equal hashes on every row mean label II.
  - Equal outcome rows do not prove equal commands.
  - `tests/test_aimline.py` shows the hash calls sc27 (`threatR` 0.30) identical to sc1, and calls sc35 different.
- **Localization.** Every row where the lever's trigger condition never held must keep the reference's `cmd_hash`.
  - The trigger condition is counted by the observer, as a superset of when the lever can act.
  - A violation means II.
  - The row check is vacuous when every row has a trigger decision. That happened for all five sc39 arms: 0 quiet rows out of 1600.
- **Decision-level localization.** Run `python3 -m tank.scripted.aimline diverge`.
  - It plays each table twice with the candidate seat recorded. Before the first decision whose commands differ, the two matches are the same world, so that decision must satisfy the lever's trigger.
  - Use it whenever the row check is vacuous.
  - Recorded commands are serialized at decision time, because the engine consumes the queue in place. `tests/test_sc39.py` checks that they hash to the row's `cmd_hash`.
- **Byte diff.** The candidate equals the reference bytes plus the stated change. Shadowed `P` keys (sc37, sc38) are either removed or displayed with the effective value.
- **Decomposition before follow-ups.** Bucket rows by where the lever fires before designing a gated half. sc37 tested the half of sc35 that did nothing.

## 5. Hard correctness and runtime gates

These are never waived and never traded for place:
- 0 errors and 0 fallbacks in every paired row.
- The runtime budget: `python3 -m tank.scripted.checks budget --module <file> --matches 24 --seed-base 91000000` must be `ok`, which means no throws and the worst seat under the 3 s bar.
- Commands are legal after `sanitize_commands`.
- For live: hash-verified exports, decision faults 0, outcome faults 0.

## 6. Proxies

**Early-naked** (first death before tick 400 at hp 1, shield down, 0 stars, within Chebyshev 4 of center):
- It is a flag, not a kill.
- The flag is raised when the one-sided 95% upper bound of the paired rate difference (cand − ref) is at or above +1.0 percentage point.
- It is not applicable to tick-gated levers that cannot touch ticks before 400.
- A raised flag stops nothing by itself. It is listed next to the place verdict for the reviewer.

## 7. Streams and multiplicity

**Registry.** Every stream is in `docs/tank/SEED_REGISTRY.json` before use. `evaluate` refuses:
- a `reserved` base without `--prereg` naming it;
- a `reserved_confirmatory` base unless `--prereg` also names the exact candidate and reference sha256;
- a `confirmatory_consumed` base without `--allow-consumed`. A consumed-base run is a replay and not evidence.

**Stream roles:**
- **Exploration** (65M, 74M): any number of candidates, adaptive design allowed. Results are "nominal" at most.
  - 65M carries 37 adaptive tests.
  - At Bonferroni z = 3.0, sc35's 65M UB was +0.0103.
- **Confirmatory:** one preregistered decision per fresh stream, run once.
  - 73M is consumed by sc35.
  - 75M is consumed by sc40 (`docs/tank/traces/sc40_2026-11-09/`). Primary label against sc1 is I. The sc35 comparison is H and blocks release. Replay needs `--allow-consumed` and is not new evidence. This dig does not re-score 75M.
  - 76M is consumed by sc41 (`docs/tank/traces/sc41_2026-11-09/`). One test against sc1, 5400 seeds. The place label is I (upper bound +0.010364193633300812). Replay needs `--allow-consumed` and is not new evidence. It is not a second look at sc40 and it is not an sc35 comparison.
  - 77M is consumed by sc42 (`docs/tank/traces/sc42_2026-11-09/`). Primary label against sc1 is I. Replay needs `--allow-consumed` and is not new evidence.
  - 78M is consumed by sc43 (`docs/tank/traces/sc43_2026-11-09/`). One test against sc1, 5400 seeds. The place label is S+ (upper bound −0.02724572431212415). Replay needs `--allow-consumed` and is not new evidence. It does not reopen 65M, 73M, 74M, 75M, 76M, or 77M.
  - 79M is consumed by sc44 (`docs/tank/traces/sc44_2026-11-09/`). One test against sc1, 5400 seeds. The place label is H (lower bound +0.07530360834749639). Replay needs `--allow-consumed` and is not new evidence. It does not reopen 65M, 73M, 74M, 75M, 76M, 77M, or 78M.
  - 80M is consumed by sc45 (`docs/tank/traces/sc45_2026-11-09/`). One test against sc1, 5400 seeds. The place label is S+ (upper bound −0.08440027993446884). Replay needs `--allow-consumed` and is not new evidence. It does not reopen 65M, 73M, 74M, 75M, 76M, 77M, 78M, or 79M.
  - 81M is consumed by sc46 (`docs/tank/traces/sc46_2026-11-10/`). One test against sc1, 5400 seeds. The place label is I (upper bound +0.004184643485755234). Replay needs `--allow-consumed` and is not new evidence. It does not reopen 65M, 73M, 74M, 75M, 76M, 77M, 78M, 79M, or 80M.
  - 82M is consumed by sc47 (`docs/tank/traces/sc47_2026-11-10/`). One test against sc1, 5400 seeds. The place label is H (lower bound +0.3768515259403759). Replay needs `--allow-consumed` and is not new evidence. It does not reopen 65M, 73M, 74M, 75M, 76M, 77M, 78M, 79M, 80M, or 81M.
  - 83M is consumed by sc48 (`docs/tank/traces/sc48_2026-11-10/`). One test against sc1, 5400 seeds. The place label is H (lower bound +0.09861557049566462). Replay needs `--allow-consumed` and is not new evidence. It does not reopen 65M or 73M through 82M.
  - 84M is consumed by sc49 (`docs/tank/traces/sc49_2026-11-10/`). One test against sc1, 5400 seeds. The place label is H (lower bound +0.03512345535327425). Replay needs `--allow-consumed` and is not new evidence. It does not reopen 65M or 73M through 83M. It does not assign 85M, 91M, or 92M.
  - 85M is consumed by sc50 (`docs/tank/traces/sc50_2026-11-10/`). One test against sc1, 5400 seeds. The place label is H (lower bound +0.003859831297459298). Replay needs `--allow-consumed` and is not new evidence. It does not reopen 65M or 73M through 84M. It does not assign 86M, 91M, or 92M.

**Multiplicity.** When more than one candidate competes for one decision, use Holm across their one-sided p-values, or Bonferroni z. Report it in the verdict.

**Selection bias.** A screen winner's exploration Δ is biased toward luck. Only its confirmatory Δ is reported as the effect.

**Controls stay controls.** A screen arm preregistered as a control is not selectable, even when it wins. sc39's turret-blind control D had the best screen Δ, and that stopped the shape instead of promoting D. A follow-up on D would be a new hypothesis, needing a new preregistration and a fresh stream.

## 8. Held-out confirmation procedure

1. **Write the preregistration JSON.** It contains:
   - `seed_base`, `seeds`, `candidate_sha256`, `reference_sha256` (the primary). Extra references, if any, sit under `comparisons` and cannot grant the primary pass;
   - the exact command;
   - the primary metric with sign and unit;
   - the GO, HARMFUL and INCONCLUSIVE rules;
   - the implementation check;
   - secondary reports, which are never gates.
2. **Lock it.** Commit and push it before any match on that stream.
3. **Run once:** `python3 -m tank.scripted.evaluate paired ... --seed-base <base> --prereg <prereg.json>`.
4. **Record the run.** Store the raw rows (`--out`), `run.json` (start, end, wall time, harness commit, hashes), and the verdict from `labels.decide(confirmatory=True)`.
5. **Update the registry** to `confirmatory_consumed`.

## 9. Live external validity

**Why offline does not predict live.** Offline is near ceiling and unlike live:
- Offline sc1 has mean place 1.476 and 65.1% wins (6,400 rows on 73M).
- Live sc1 has mean place 2.477 and 25.1% wins (856 MAIN jobs).
- Live maps are generated per match. Offline replays 32 frozen maps.

**How live is used.** Live serves as a guard: non-inferiority and rollback. It is never the judge of a small offline effect.
- At n ≈ 50 a block's two-sided 90% interval spans about ±300 rating points.
- No MAIN or live benefit is claimed from offline evidence alone.

**Gates:**
- **TEST → MAIN gate:** for the current candidate, see `docs/tank/RELEASE_sc35.md`. It is locked before the TEST window is scored.
- **MAIN rollback:** Rule B is unchanged. Rule S (sc1 non-inferiority) is added in `docs/tank/release/sc35_main_candidate.json`.
- **Version number:** a platform version number is only ever the one the platform returns. Runtime files carry no deployed-version claim before a receipt.

## 10. Relabel of sc2–sc38 and the sc35 confirmation

**How the table is built.**
- It is generated by `python3 -m tank.scripted.labels history --markdown` from `docs/tank/eval/history_sc2_sc38.json`.
- The source data are the Claude audit's recomputation from each branch's `paired.json`. Recomputed Δ, SE and UB equal the stored values for every candidate with rows.
- 65M rows use Bonferroni over 37 tests for the "fw" strength.
- `test_labels.py` checks that this table equals the generated one.

**Columns.** "Historical decision" is what the ledger recorded at the time. "New label" is this protocol's label.

<!-- relabel-table:begin -->
| sc | setting | historical decision | new label | place Δ [LB, UB] | test-invalid parts |
|---|---|---|---|---|---|
| sc2 (65M) | hp<=1 naked on cooldown with 0 stars: kit or leave center | FAIL | I | +0.0262 [-0.0111, +0.0636] | none |
| sc3 (65M) | sc2 + hold-cast while approaching (two changes) | FAIL | I | +0.0488 [-0.0074, +0.1049] | none |
| sc4 (65M) | lineStep 3 with beside-solid preference, moved above shootIfLined | FAIL | H (fw), rows missing | +0.7375 [+0.6725, +0.8025] | none |
| sc5 (65M) | cover hold | FAIL | I, rows missing | +0.0063 [-0.0357, +0.0482] | none |
| sc6 (65M) | second-life star rush | FAIL | H (nominal) | +0.0725 [+0.0253, +0.1197] | none |
| sc7 (65M) | first-life star bank | FAIL | I | +0.0262 [-0.0247, +0.0772] | none |
| sc8 (65M) | approachR 5.5 | FAIL | H (fw) | +0.2162 [+0.1516, +0.2809] | none |
| sc9 (65M) | banked center press | FAIL | I | -0.0088 [-0.0475, +0.0300] | none |
| sc10 (65M) | rich-bank center press | FAIL | I | +0.0037 [-0.0224, +0.0299] | none |
| sc11 (65M) | soft second-life star reach | FAIL | I | -0.0013 [-0.0033, +0.0008] | none |
| sc12 (65M) | earlyNoTrade 36 | FAIL | I | +0.0013 [-0.0175, +0.0200] | none |
| sc13 (65M) | banked hitFloor 0.40 | FAIL | I | +0.0100 [-0.0045, +0.0245] | none |
| sc14 (65M) | banked hitFloor 0.72 | FAIL | I | +0.0088 [-0.0047, +0.0222] | none |
| sc15 (65M) | lowRetreatHp 1 | FAIL | I | +0.0187 [-0.0215, +0.0590] | none |
| sc16 (65M) | skipShielded 1 | FAIL | I | +0.0512 [-0.0025, +0.1050] | none |
| sc17 (65M) | coverWait 0 | FAIL | I | +0.0362 [-0.0202, +0.0927] | none |
| sc18 (65M) | skillHp 2 | FAIL | I | +0.0288 [-0.0007, +0.0582] | none |
| sc19 (65M) | holdR 5 | FAIL | I | -0.0175 [-0.0771, +0.0421] | none |
| sc20 (65M) | skillLineR 4 | FAIL | H (nominal) | +0.0413 [+0.0041, +0.0784] | none |
| sc21 (65M) | stride 2 | FAIL | H (fw) | +0.3013 [+0.2374, +0.3651] | none |
| sc22 (65M) | fireRange 6 | FAIL | I | +0.0262 [-0.0103, +0.0628] | none |
| sc23 (65M) | threatLook 22 | FAIL | I | +0.0000 [-0.0109, +0.0109] | none |
| sc24 (65M) | skillRivalD 5 | FAIL | I | -0.0063 [-0.0136, +0.0011] | none |
| sc25 (65M) | skillOnThreat 0 | FAIL | H (nominal) | +0.0537 [+0.0118, +0.0957] | none |
| sc26 (65M) | skipGuarded 1 | FAIL | H (nominal) | +0.0225 [+0.0042, +0.0408] | none |
| sc27 (65M) | threatR 0.30 | PASS-as-tie | II | +0.0000 [+0.0000, +0.0000] | a tie or null was read as a pass |
| sc28 (65M) | dodgeShielded 0 | FAIL | I | -0.0275 [-0.0656, +0.0106] | none |
| sc29 (65M) | fireCdMax 1 | FAIL | I | +0.0450 [-0.0049, +0.0949] | none |
| sc30 (65M) | fireAmmoMin 2 | FAIL | I | +0.0375 [-0.0113, +0.0863] | none |
| sc31 (65M) | waitTicks 1 | FAIL | I | +0.0100 [-0.0440, +0.0640] | none |
| sc32 (65M) | repairFirstHp 0 | FAIL | I | +0.0088 [-0.0205, +0.0380] | none |
| sc33 (65M) | ammoAt 0 | FAIL | I | +0.0013 [-0.0438, +0.0463] | none |
| sc34 (65M) | repairHp 1 | FAIL | I | +0.0387 [-0.0128, +0.0903] | none |
| sc35 (65M) | ammoSteps 16 | FAIL | I (nominal better, exploration) | -0.0187 [-0.0347, -0.0028] | place improved but a proxy kill decided the FAIL; early-naked kill on 3 vs 2 discordant matches, McNemar p 1.00 |
| sc36 (65M) | lineStep 2 | FAIL | I | +0.0100 [-0.0215, +0.0415] | early-naked 'improvement' on 10 vs 14 discordant matches, McNemar p 0.54 |
| sc37 (65M) | ammo cap 16 only at tick >= 400 | FAIL | I | +0.0000 [-0.0113, +0.0113] | early-naked bar forced identical by design |
| sc38 (65M) | lineStep 2 only at tick < 400 | FAIL | I | +0.0138 [-0.0148, +0.0423] | early-naked 'improvement' on 10 vs 14 discordant matches, McNemar p 0.54; early-naked bar forced identical by design |
| sc35 (73M confirm) | ammoSteps 16 | PASS | S+ | -0.0066 [-0.0119, -0.0012] | none |
<!-- relabel-table:end -->

**Corrections this table makes, and the evidence for each:**
- **sc27.** Its "PASS-as-tie" and the "PA will TEST tip" note are withdrawn as test-invalid; sc27 is implementation-null.
  - Shells sit at cell centers (`ux = 6x+3`) and `incoming()` samples half-cells, so both `threatR` values admit only offset 0.
  - `cmd_hash` agrees.
  - No sc27 bytes were ever live.
- **sc35 on 65M.** The FAIL was decided by a test-invalid proxy kill. The 65M place pass alone was not certifiable, because of the reused stream and a Bonferroni UB of +0.0103. The 73M confirmatory test then gave S+.
- **sc36 and sc38.** "Early 116 better" is not supported (10 vs 14 discordant, p 0.54). sc38's and sc37's early bars were forced identical.
- **Everything else labelled I.** It is inconclusive at the tested setting on an underpowered, reused stream. The minimum detectable effect at 80% power was 0.017–0.09 place. No family is closed by these results.

## 11. v10 paired evaluate: rows, resume, host restarts and chunk merge

`tank/v10/evaluate.py` uses the estimator of sections 1 and 2 unchanged:

- One seed is one table `[X, o1, o2, o3]` in 4 rotations with the same match seed.
- Δ = cand − ref mean place, and **negative is better**.
- SE = sd(per-seed Δ, n − 1) / √n.
- UB = Δ + 1.645·SE.

The v10 fine-tune tip bar is 1200 validation seeds against the league weights `a9759ab1…` with UB < 0 (`docs/tank/V10_FINETUNE_REVIEW.md`, "Selection and acceptance"). The mechanics below change how a long run survives and is assembled, not what it estimates.

**Why.** On gpu2gate1, full 1200-seed runs at `--workers 4` and `--workers 2` died with `tank.sim.jshost.HostError: host.js exited`. One died after 55 healthy minutes. Each death lost every finished seed, because the JSON was written only at the end. 200-seed chunks finished. Source: `docs/tank/traces/2026-12-02_finetune_warm/warm_run.json` `play.full_1200_runs`. The cause is not known.

On a 4-CPU VM, node v22, one host's RSS stayed at 105–111 MB over 1200 matches. 3000 context loads moved it from 116 to 131 MB (`host_probe.json`). The crash did not reproduce.

**Rows and resume.**

- With `--out`, every finished seed is appended to `<out>.rows.jsonl`, one record per seed and arm, and synced to disk. `--rows` names another file, and `--no-rows` turns the file off.
- The first line holds the comparison's identity: every arm with its file sha256, loadout and mode, the split, first, seeds and pool, the match settings and variants, and `sim_sha256` and `agent_js_sha256` (`evaluate.identity`).
- The same command run again skips the seeds already recorded. A torn last line is dropped.
- A rows file of a different comparison is refused, so swapped arms or other seeds cannot be mixed in.
- The report is computed from the records exactly as from a single pass. `resumed_records` says how many came from the file.
- Tests: `tank/v10/tests/test_evaluate_robust.py`, `test_rows_resume_after_a_torn_write_and_give_the_same_report` and `test_rows_of_another_comparison_are_refused`.

**Host restarts.**

- Evaluate's runners use `rollout.Host`, which keeps Node's stderr in a temp file. A `host.js exited` error then carries the exit code and the last 2000 bytes of stderr.
- When a host dies mid-match, the runner starts a new host and replays that match from its seed, at most `--retries` (2) times per match. The engine is deterministic given the seed, so the replayed match is the match that would have been played (`test_a_host_that_dies_mid_match_is_restarted_and_the_match_is_the_same`, `test_a_recycled_host_plays_the_same_matches`).
- Every host is also replaced after `--recycle` (400) matches. That is half of the roughly 800 matches per host that a finished 200-seed chunk at `--workers 2` ran. A restart costs about 0.03 s (`host_probe.json` `restart_cost`).
- `host_restarts` in the report counts both kinds. An error reply from a live host is a match error, not a restart.
- `tank/sim/host.js` and `tank/sim/jshost.py` are not edited, so `sim_sha256` stays `0eee3c6f…` (`test_the_engine_files_are_unchanged`).

**Chunk merge.** `python3 -m tank.v10.evaluate --merge A.json B.json … --out M.json` pools reports of disjoint seed ranges of one comparison. Every report must agree on `kind`, `version`, `split`, `pool`, `field`, `sha256`, `sim_sha256`, `agent_js_sha256`, `variants`, `prereg` and `block`. With \(n_i\), \(\Delta_i\) and \(\text{sd}_i\) of each report and \(N = \sum n_i\):

\[
\Delta = \frac{\sum n_i \Delta_i}{N}, \qquad
\text{sd}^2 = \frac{\sum \big[(n_i - 1)\,\text{sd}_i^2 + n_i (\Delta_i - \Delta)^2\big]}{N - 1}, \qquad
\text{SE} = \frac{\text{sd}}{\sqrt N}, \qquad \text{UB} = \Delta + 1.645\,\text{SE}
\]

This is the exact pooled mean and pooled n − 1 variance, so Δ, sd, SE, UB and LB equal those of one run over the union of the seeds. Place, win rate and points are weighted by \(n_i\). Errors, faults and forfeits are summed. `place_by_opponent_present` is pooled from the reports' 4-decimal means.

- `merge` refuses one report, mismatched fields, overlapping ranges, test-split reports (one preregistered block each) and gate reports.
- The merged report lists `seed_ranges`, `contiguous` and `merged_files` with their sha256.
- Reports written by `evaluate.py` at `501b9d4`, the code of the chunks now on gpu2gate1, merge to the same values as one run of this branch over the union (`docs/tank/traces/2026-12-02_finetune_warm/merge_check.json`, `equal` true). Tests: `test_merged_chunks_are_the_single_run`, `test_merge_refuses_overlaps_and_other_comparisons`.

The 1200-seed validation bar is read on a report, single or merged, that covers validation seeds 0 to 1199 for the candidate and reference it names: `first` 0 and `n_seeds` 1200, and for a merged report `contiguous` true.

## 12. v10 head-to-head field

`--field PLAYER` (repeatable, `v10:<weights>[:loadout[:mode]]` or `js:<file>`) replaces the scripted pool. It does not change the estimator of section 11.

- **Tables.** The three opponents of each table are drawn from the given players by the same seeded draw as a pool. With one player, all three opponents are that player. The candidate and the reference rotate through the same tables.
- **Identity.** The field's players, with their file sha256, loadout and mode, enter the identity of the rows file (`evaluate.identity` `field`). A resume with another field, or with a pool, is refused. The report carries `pool` `"field"`, the `field` texts and `sha256.field`, and `--merge` refuses reports with different fields.
- **Why.** The calibration pool is near its ceiling for the league actor: 1.106 in the third fly's screen, against 2.53 live (`docs/tank/V10_FINETUNE_PARADIGM.md` section 4.4). With the league actor as the field, the reference arm plays four copies of one actor, so its place is 2.5 when no ranks tie. Tied seats share the better rank (`tank/sim/arena.py` `placement`), so ties pull it below 2.5, and Δ is the reading.
- **Status.** The field reading is the pre-registered secondary of the tip bar, reported next to the primary and not a gate unless Jacky adopts it (paradigm section 6.4). Commands: `docs/tank/FLY_v10_official_finetune.md`, M1 and M2.
- **Tests.** `tank/v10/tests/test_evaluate_robust.py` `Field`.
