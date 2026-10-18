# Tank v8 review (Opus)

Four reviews, newest first. Review 4 is the v8.2 training cut. Review 3 is the Gaussian weight init. Review 2 follows Jacky's full CUDA run on PR #39: it removes early stopping, adds the reward changes, and gives the start command. Review 1 is the PR #39 review. Where they disagree, the newer review wins.

Reviews 1–3 describe the PR #40 run: 1000 rounds, a held check every 5, Adam peak `3e-4`, ten nets, and a shared `checkpoints/best` pack. Those figures are that run. They are not the v8.2 defaults. The start command is still `bash tank/v8/run.sh --full`.

# Review 4: v8.2

Jacky is watching the PR #40 1000-round run separately. This cut does not resume it. Start it with:

```bash
bash tank/v8/run.sh --full
```

That is 50 star-curriculum rounds, then exactly 10000 rounds × 1200 ticks at width 256. There is no early stop. The second log line must include `tank v8.2`, `star_warmup=50 rounds=10000`, `eval_every=20`, `lr=1.000e-03 lr_end=1.000e-04`, `star_warmup_coef=8 star_warmup_wave=5 star_warmup_center=0.5`. Do not add `--patience`, `--min-rounds`, or `--frozen-place-ceiling`. Warm rounds log `seating=teacher-table net_bomb=off`. Full rounds log `seating=mixed net_bomb=on`.

## Why

Two failures in the live PR #40 run, on the reward Review 2 shipped.

**Farmers vacuum the stars.** Frozen v5 finished matches at 19–23 stars. Twenty stars is 40 official points. A kill-taking net in that log (4–6 kills) scores 12–18. At a table where v5 farms 20 stars, each other seat pays about −5 of star-denied and the +2 never fires for them. The first 10 full-length rounds on this reward (seed 20261015, untrained nets) already show the missing credit: mean dense −2.6, star-denied −2.7 to −3.1, idle −6.5, about 12.6 idle windows out of 24. Round 10 of that log is `dense=-2.25 star_denied=-3.10 idle=-6.30 idle_windows=12.6`. Short exposure to v5/v6 plus `+2` per star does not teach the star signal.

**v8.1 lesson, on top of that.** A net can learn that a star pays and still not know where to walk. The tile view is 5×5. A corner spawn does not see `(10, 10)`. Once the tank is near the center, the star is in view and the pickup is easy. Paying more for the pickup alone does not move a net that never enters that view. The curriculum therefore pays the walk as well as the pickup.

**Place-only selection shipped a passive net.** The CUDA run ended `rounds_ran=105 stop=patience best_round=55`. The held key was mean place, then mean score only as a tiebreak, so any place gap beat any number of kills. The round-55 checkpoint had no kill-taking.

## What changed

| # | Change | Default |
| --- | --- | --- |
| 1 | Star curriculum before the budget. All 5 star sites, dense star +8. Farmers are not benched. Warm rounds put edge, hunter, v5, and v6 on one table. Full rounds shuffle all 12 seats so those teachers sit with the nets. Nets 0–7 cannot place a bomb during the curriculum. | 50 rounds, then the 10000 |
| 2 | v8.1 center breadcrumb, curriculum only: `+0.5` per Manhattan cell closed toward `(10, 10)`, signed, skipped on a window that contains a death. | `--star-warmup-center 0.5`, off in the full phase |
| 3 | Held score `H = mean_place − 0.05×mean_score − 0.15×mean_kills`. No hard gate on beating v5's score. | every 20 full rounds |
| 4 | Best 3 checkpoints per net, individually. `checkpoints/net_XX/top{1,2,3}.pt`. No shared pack, no `checkpoints/best`. `tip.json` names the one file `best.js` loads. | 8 nets |
| 5 | Seats 8 and 9 are scripted teachers: edge (pierce, clear the ring) and hunter (boost, chase the leader). Not star farmers, not tip candidates. v5 and v6 stay at 10 and 11. | league stays 12 |
| 6 | Adam peak `1e-3`, floor `1e-4` (10×, the same ratio as `3e-4` → `3e-5`). The 50 curriculum rounds are the linear warmup (round 1 is `2e-5`, round 50 is `1e-3`). `--warmup` stays 20 and applies only when `--star-warmup 0`. Entropy stays `0.01` through the curriculum, then anneals to `0.001` across the 10000. | |

Unchanged from PR #40: the full-phase reward (idle, star-denied, tie-shared place), Gaussian init, width 256, the 4 MiB cap, value scale 50, two minibatches, target KL 0.02, and the export / NaN / parity gates.

A gate that required beating v5 on score was rejected. v5 at 20 stars is about 40 points and 6 kills are 18, so the gate would refuse every kill-taking checkpoint that had not also farmed stars. `vs_teacher_place` is logged. It is not a gate.

The center term is signed on purpose. A bonus that only paid for moving inward would be farmed by walking out and back. A one-way trip from a corner is +8, equal to one curriculum star, and the walk back subtracts it. The star pickup does not subtract. The 10000 does not include the term, so the league that ships is still the PR #40 reward.

Time: the PR #40 CUDA run was 2592 s over 105 rounds with a check every 5 (about 24.7 s a round, checks included). This cut checks every 20 rounds and plays 10050 rounds. On the review sandbox that is about 2.1 s a round and 9.5 s a check, about 7 hours. Read `round 1/10000 end`. If that CUDA line is well above 5 s, `--device cpu` is likely faster on that box. Smoke skips the curriculum. Its first step is the peak `1e-3`, so a smoke log can show `kl_stop` above 0. The full run's first step is `2e-5`.

This is the warm-50 + no-warm-bomb revise of v8.2. Twenty curriculum rounds was too short, and nets were dying on their own bombs before the walk and the stars could teach anything. The teacher-only table stays for the warm-up, so the nets get clean star practice. Main rounds mix seats 8–11 in with the nets. They were only fighting each other when that table was used for the full phase too.

# Review 3: Gaussian weight init

Jacky asked for Gaussian weight init with a sensible std (Kaiming or Xavier scaled), a small std on the policy output, and no all-zero weights. He also asked for an audit of every zero-initialized weight or layer. Biases at 0 are fine.

Audit: nothing was zero-initialized, and nothing was Gaussian either. Every `nn.Linear` used PyTorch's default, uniform on `±1/sqrt(fan_in)` for weights and biases. That is a sixth of He's variance for a ReLU layer, and the trunk shrank its input: hidden RMS 0.167 after fc1 and 0.073 after fc2, against feature RMS 0.399. `train.py` builds the nets right after `torch.manual_seed` and writes no weights itself; its only `zero_` is `opt.zero_grad()`. Checkpoint loads, the parity gate's float64 copy, and the export all overwrite the init with saved weights.

| Layer | Init | Std at width 256 |
| --- | --- | ---: |
| fc1, fc2 | He normal `sqrt(2/fan_in)` | 0.0758, 0.0884 |
| move, aim, fire, util, loadout | `N(0, 0.01²)` | 0.01 |
| value | `N(0, 0.01²)` | 0.01 |
| biases | 0 | |

Hidden RMS is now 0.388 and 0.383, and every policy head starts within 0.1% of uniform entropy.

The value head departs from the Kaiming/Xavier example, on measurement. With LeCun normal (`sqrt(1/256)` = 0.0625), the untrained critic added about 10–15 return points of noise per state to every GAE advantage. Explained variance was −0.59 on round 1 and −0.22 on round 10. The value-loss gradient in the trunk was 8.4 times the policy gradient, the Review 1 problem coming back. At 0.01, `ev` stays at −0.06 to +0.02, and the trunk ratio is 1.4, against 1.5 under the old init. Details are in `docs/tank/v8/TRAINING.md` (Weight initialization).

Not done: orthogonal init (the request was Gaussian, and the Gaussian trunk already holds its scale), and an init flag (nothing to tune yet).

## Verification (Review 3)

- `python3 -m unittest tank.v8.tests.test_v8` passes 59 tests. The new `InitTests` cover every `nn.Linear`, the std per layer, Gaussian kurtosis on fc1/fc2, zero biases, no zero weight entries, the trunk scale, near-uniform initial heads, a near-constant initial critic, and seed reproducibility. They fail under the old uniform init and under a LeCun value head.
- `bash tank/v8/run.sh` (CPU smoke) exits 0, with parity `feature=0 forward=1.9e-16`. `best.js` is 3,521,523 bytes (3.36 MiB), under 4 MiB. The untrained width-256 export shrank by 58,365 bytes because more He-scaled weights print one leading zero shorter and zero biases print as `0.0`.
- `python3 -m tank.v8.train --full --rounds 10 --sample-every 10` exits 0, with forward parity 4.4e-16. Rounds take 1.95–2.44 s. KL peaks at 0.014, clip fraction at 0.24, and `kl_stop` and `nonfinite` stay 0. Reward-term means match Review 2's within their round-to-round range. `gnorm` is 1.7–6.2 mean, up from about 1, because the larger trunk activations scale the head gradients. TRAINING.md's `ppo-diag` notes are updated to match.

# Review 2: full budget and reward shaping

## Start the next full run

From the repo root on the 4060 box:

```bash
bash tank/v8/run.sh --full
```

That is 1000 rounds × 1200 ticks at width 256 with the new default reward. It never stops early. The second log line must read `rounds=1000 ticks=1200 hidden=256 … early_stop=off … idle_penalty=0.5 star_denied=0.25`. Do not add `--patience`, `--min-rounds`, or `--frozen-place-ceiling`; they were removed, and passing one exits at startup with a message.

Watch the first `round 1/1000 end` line. The last run averaged 24.7 s a round (2592 s for 105 rounds, held checks included), which projects to about 6.9 hours for 1000 rounds. On the review sandbox CPU the same work is 2.1 s a round plus about 9.5 s per held check, about 67 minutes in total. If CUDA rounds on the 4060 box are well above 5 s, `bash tank/v8/run.sh --full --device cpu` is probably faster there. Rollouts are batch-1 forwards and the tick loop is CPU work either way.

To rerun PR #39's reward with this schedule (no early stop either way): `bash tank/v8/run.sh --full --reward locked`.

## What the 105-round run showed

| Observation | Reading |
| --- | --- |
| `rounds_ran=105 stop=patience best_round=55`, `train_seconds=2592` | Patience 50 fired at 55 + 50. The run used 10.5% of its budget. LR was still 2.93e-4 (peak 3e-4) and the entropy bonus 0.0091 (start 0.01), so neither anneal ran. That stop at 105 also means the run did not have PR #39's `--min-rounds 200` floor in effect. |
| Best checkpoint at round 55, net 3 (cloak), no kill-taking | The shipped weights were an early, passive snapshot. The run kept no later weights. |
| Kill-taking nets (net 3 cloak, 4–6 kills a match) against frozen v5 at 19–23 stars | 20 stars is 40 official points, 6 kills is 18. Kills alone do not beat the star farmer on place. The nets have to contest stars. |
| Many own-bomb suicides | Taken-out already charges up to −50 per death. Left as is (see below). |
| 61% of early matches had a place decided by seat index alone (Review 1, reward point 1) | Up to 110 points of the largest reward term (33 on average) were assigned by seat. The held metric had the same tiebreak, and in scripted tables net `i` always sits in seat 0, so it wins every tie against v5/v6. |

## Changes

| # | Change | Default | Revert or tune |
| --- | --- | --- | --- |
| 1 | No early stop. The run trains every `--rounds` round. | always | none; `--rounds N` for a shorter run |
| 2 | `checkpoints/best` on every held improvement, as before. `checkpoints/last` refreshed at every held check and at the end. | always | none |
| 3 | Held metric uses tie-shared place (a full tie is the mean of the places it covers). | always | none |
| 4 | Place bonus shared across fully tied seats. | `--reward default` | `--reward locked` |
| 5 | Idle: −0.5 per full 50-tick window with no progress and no contact. | `--idle-penalty 0.5` | `--idle-penalty 0` |
| 6 | Star denied: −0.25 per star a rival picks up while this seat has lives. | `--star-denied 0.25` | `--star-denied 0` |
| 7 | `reward-terms` log line every round; idle windows and per-seat return in `round.md`; `since_best` and `vs_v5_v6_place` on held lines. | always | none |
| 8 | `--reward locked` is PR #39's reward, bit for bit. | | |

Unchanged: the dense window, taken-out (`c = 2`, scale 50), the place table values, the match rules, the league, width 256, the LR and entropy schedules, PPO (value scale 50, 2 minibatches, KL stop 0.02), and the export, NaN-to-`wait`, and parity gates.

### 1–3. Full budget, best and last checkpoints

Patience was the only thing that could end a run early, and it could only lose training: the export always loads `checkpoints/best`, so later rounds can never make the shipped net worse than the best held check. Removing the stop costs wall time and nothing else. `since_best` is still logged at each check so a long plateau is visible.

`checkpoints/last` exists because a full run now ends after the anneal. The final weights are the ones trained at the smallest step size and the lowest entropy, and the held metric is noisy (best of 10 nets over 12 fixed matches). Keeping them costs one overwrite every 5 rounds. They are not exported automatically.

At the end, `best` is only restored if this run wrote it, so a stale `checkpoints/best` from an earlier run in the same `--out` is never exported by a `--skip-eval` run.

Tie-shared held place removes the seat-index bias in the selection metric. In the scripted table `[0, v5, v6, 1]`, net 0 always sits in seat 0, so it won every full tie in that table. With tie-sharing, that seat gets the mean place of the tie.

### 4. Tie-shared place bonus

Seats that tie on the whole ranking key (score, kills, stars, lives, deaths) split the bonuses of the places they cover. A four-way tie is −12.5 each instead of +50 / 0 / −40 / −60 by seat. Two seats tied for 3rd and 4th get −50 each. Seats are reshuffled every round, so the expected bonus is unchanged. What goes away is up to 110 points of variance in the largest reward term that the policy could not influence. The printed `P1`…`P4` and `places()` still use the official order with the seat-index tiebreak; only the reward and the held metric share ties.

### 5. Idle penalty: −0.5 per idle window

Jacky asked for a small penalty for doing nothing. The Expert asked that it only apply when the score is flat and the tank is nowhere near a star or a rival. A 50-tick window is idle only if the seat was alive on all 50 ticks, never came within 3 cells (Chebyshev) of a live star or a living rival, and had no star pickup, no kill, and no hull damage dealt. So:

- A tank contesting a star or in a fight is never charged, win or lose.
- A tank that dies, or is respawning, in the window is never charged. Taken-out already priced the death.
- The short last window of a match that ends early is never charged.
- Firing at walls does not clear it. Only contact or progress does.

Magnitude: 0.5 is one hull hit. The ceiling is −12 for a seat that idles all 24 windows of a 1200-tick match. That is under the smallest place step (20, 3rd to 4th) and under a quarter of an early death (−50). On the first 10 full rounds the mean was −6.5 per net seat (5.3 to 7.8), about 6% of the return. In round 10, net 0 camped for 20 idle windows and still finished at −16; net 2 in the same match died twice and finished at −139. Approaching a rival to dodge idle only pays if it adds less than about 1% death risk per window, so it cannot buy aggression at the cost of dying. Its job is to break ties among survivors in favour of the one that goes toward stars and rivals.

Radius 3 is close enough that a tank sitting at the center (10, 10) is engaged by a star on any of the five sites (the ring is at distance 3), and far enough that a tank holding a lane next to a rival counts.

### 6. Star denied: −0.25 per rival star

Jacky asked for a very small penalty for not getting a star. The Expert warned that a large one teaches nets to avoid contested stars. The term charges each other seat that still has lives 0.25 whenever someone picks up a star. It does not depend on where the seat was, so being near a contested star and losing it costs exactly as much as being far away. Nothing is gained by avoiding stars. The only ways to avoid the charge are to take the star first or to take the farmer out.

Magnitude: a star now swings 2.25 between the picker and a rival instead of 2, which is a 12.5% bump to an existing signal. The ceiling is −6 per match (24 stars). On the first 10 full rounds the mean was −2.9 per net seat. At a table where v5 farms 20 stars, each other seat pays −5.

### Rejected or deferred

| Idea | Decision | Why |
| --- | --- | --- |
| Literal "no star this window" penalty | Rejected | With one star per 50 ticks, at least 3 of 4 seats pay it every window, so it is mostly a constant per-window charge plus a small star bonus. The constant part is noise for the critic, and it slightly rewards ending matches early. Charging on a rival's pickup carries the same intent with signal in it. |
| Miss-star penalty tied to proximity ("was near, did not get it") | Rejected | That is what teaches a net to stay away from contested stars, the Expert's concern. |
| Larger magnitudes (idle 1–2, star 0.5–1) | Rejected | Idle at 2 would be up to −48 a match, the size of a death or a place step, and would compete with taken-out. Star at 1 would be −20 at a v5 table. Both are a knob if the logs ask for it. |
| Idle while dead or respawning | Rejected | The death already pays taken-out. Charging idle on top would price the same death twice. |
| Extra own-bomb suicide penalty | Deferred | Taken-out already charges up to −50 per death and is the largest term (mean −80 per seat on untrained nets). Watch the `suicides=` tally: it should fall over the first hundred rounds of the full budget. If it does not, the fix is more likely the util head's prior (bomb is 1 of 3 util actions at init) than a bigger penalty. |
| Bigger kill bonus | Rejected | Kill-taking already appears (net 3, 4–6 kills). The gap to v5 is stars, not kills. |
| Selection on vs-v5/v6 place | Deferred | Still the better selection metric in principle (Review 1). The held line now prints `vs_v5_v6_place` every check so the trend is visible without changing what ships. |
| Resume from `checkpoints/last` | Deferred | Needs Adam state and the RNG streams to be honest. A crash still restarts at round 1, with `best` and `last` on disk. |

## Verification (Review 2)

- `python3 -m unittest tank.v8.tests.test_v8` passes 55 tests. New: the idle rules, corner campers paying idle while `locked` does not, star/rival/hit/death each clearing idle, star-denied charging only rivals with lives, tie-shared place in the reward and in the held metric, `locked` reproducing PR #39's −109.7673 kill split, removed early-stop flags exiting, `save_last`, and a 12-round `main()` whose held metric never improves after round 2 still running all 12 rounds (`best_round=2`, `since_best=10`, `last` at round 12, parity passing).
- `python3 -m tank.v8.calibrate` prints the split for every mode. `default` kill: −110.2673 = taken-out −48.2673 + dense −1.50 + place −60 + idle −0.50. `locked` kill: −109.7673, PR #39's value.
- `bash tank/v8/run.sh` (CPU smoke) exits 0. Parity `feature=0 forward=1.9e-16`. `best.js` is 3,570,725 bytes (3.41 MiB), under 4 MiB.
- `python3 -m tank.v8.train --full --rounds 10 --eval-every 5 --sample-every 10` with frozen v5/v6 exits 0. Rounds took 1.8–2.4 s at 1200 ticks, the same as before the change. Held checks at 5 and 10 (`improved`, then `no improvement … since_best=5`), `best` restored from round 5, `last` at round 10, forward parity 5.6e-16. The reward-term means in TRAINING.md come from this run.

# Review 1 (PR #39)

Review 1 is kept as written, except where marked. Its early-stop floor (#5, `--min-rounds`) and every mention of patience or `--frozen-place-ceiling` are superseded by Review 2: those flags no longer exist. Its start command is replaced by the one above.

## Start the full run (superseded, see Review 2)

From the repo root on the 4060 box:

```bash
bash tank/v8/run.sh --full
```

`--full` matters. Without it, `run.sh` only runs the full loop when `torch.cuda.is_available()` is true. A CPU-only torch wheel would silently turn the slot into a 2-round smoke. With `--full` the run is the full loop on CUDA when it is present, and on CPU otherwise.

The first log line now also prints `value_scale=50 minibatches=2 target_kl=0.02`. Watch the `ppo-diag` line under each round (see [Reading `ppo-diag`](#reading-ppo-diag)). If the first `round 1/1000 end` on CUDA is slower than about 4 s, restart with `--device cpu`: on this 4-core sandbox CPU a 1200-tick round takes 2.1 s, and the CUDA rollout path was not measured here.

To reproduce PR #33's learner (old behaviour on every changed knob, except the early stop, which no longer exists):

```bash
bash tank/v8/run.sh --full --value-scale 1 --minibatches 1 --target-kl 0 --reward locked
```

The loadout-credit fix and the scripted-table speedup have no switch: the first fixes a bug, and the second gives identical results.

## What changed and why

| # | Change | Default | Status | Revert |
| --- | --- | --- | --- | --- |
| 1 | Critic targets are return / 50 | `--value-scale 50` | Recommended, measured | `--value-scale 1` |
| 2 | Two shuffled minibatches per PPO epoch | `--minibatches 2` | Optional, measured on 8 rounds | `--minibatches 1` |
| 3 | Per-net approx-KL stop | `--target-kl 0.02` | Optional guard for #2 | `--target-kl 0` |
| 4 | Loadout credit is the match return minus a pre-choice baseline | always | Bug fix, unit-tested | none |
| 5 | No early stop before round 200 | `--min-rounds 200` | Removed in Review 2: no early stop at all | none |
| 6 | Scripted held tables simulate only the recorded match | always | Speedup, identical report | none |
| 7 | One device-to-host copy per decision | always | Speedup | none |
| 8 | Drop a PPO step whose loss or grad norm is non-finite | always | Safety | none |
| 9 | `ppo-diag` log line and new `summary.json` fields | always | Diagnostics | none |

### 1. Critic target scale (the most important fix)

Problem: returns are tens of points (place +50…−60, taken-out up to −50 per death) and the critic regressed raw returns with a shared trunk. One 1200-tick rollout with untrained nets (`/tmp/gradsplit.py` in the review session, seed 20261015) measured the gradient of each loss separately:

| Net | Raw-return value-loss grad norm | Policy grad norm | Value-loss grad norm at scale 50 |
| ---: | ---: | ---: | ---: |
| 0 | 3.69 | 0.21 | 0.04 |
| 2 | 26.95 | 0.22 | 0.34 |
| 3 | 35.45 | 0.27 | 0.68 |
| 7 | 30.48 | 0.31 | 0.60 |

With raw returns, the value loss was 15–130 times the policy gradient in the shared trunk. After the global 0.5 clip, the trunk was trained almost only for the critic. Adam rescales magnitudes, but not the direction, so the clip does not rescue the policy signal.

Eight fixed-LR rounds at full length (`--lr 3e-4 --lr-end 3e-4 --entropy-end 0.01 --warmup 0 --skip-eval --ticks 1200`), mean over the 10 nets:

| Round | `--value-scale 1` KL / clipfrac / grad norm / EV | `--value-scale 50` KL / clipfrac / grad norm / EV |
| ---: | --- | --- |
| 1 | 0.0007 / 0.000 / 21.2 / 0.000 | 0.0018 / 0.003 / 1.00 / 0.005 |
| 4 | 0.0020 / 0.008 / 43.4 / 0.000 | 0.0011 / 0.001 / 0.82 / −0.006 |
| 8 | 0.0144 / 0.237 / 66.7 / 0.012 | 0.0029 / 0.012 / 1.01 / 0.000 |

With raw returns, the pre-clip grad norm grows from 21 to 67, and KL and clip fraction climb every round. The critic explains essentially nothing (EV is explained variance). The policy moves because the trunk moves under the critic, not because of the policy gradient. With scale 50, both losses are O(1) and the step is stable.

This is not a reward change. Every reward term is divided by the same positive constant only inside `gae` and the value target. The reward the sim emits, `calibrate.py`, the place table, and the logged scores are unchanged. Advantages are normalized per batch either way, so the policy objective is unchanged up to critic quality.

### 2–3. Minibatches and the KL guard (optional)

PR #33 did 4 full-batch steps per net per round. Each net plays one match per round (12 seats, 3 tables), which is about 160–260 decisions. Even with #1 in place, the policy moved only KL ≈ 0.002 per round with almost no clipping, below PPO's usual operating range of 0.01–0.02. Over 1000 rounds that is 4000 small steps per net.

Same 8-round setup, all with `--value-scale 50`:

| `--minibatches` | Mean KL, rounds 1–8 | Mean clipfrac, round 8 | Round time (CPU) |
| ---: | --- | ---: | ---: |
| 1 | 0.0011–0.0029 | 0.012 | 1.8–2.0 s |
| 2 | 0.0038–0.0126 | 0.216 | about 2.0 s |
| 4 | 0.0112–0.0165 | 0.277 | 2.2–2.3 s |

The default is 2. Four minibatches already clipped 20–28% of samples at the 3e-4 peak. `--target-kl 0.02` stops a net's remaining steps for that round once its minibatch approx-KL passes 0.03. In these runs it never fired (`kl_stop=0`), so it is a guard against a bad round, not a regime limiter. The held-league checkpoint is the backstop: a late instability cannot replace the best snapshot that ships.

With every new default (#1–#5), the same 8 rounds gave mean KL 0.004–0.008, clip fraction 0.03–0.12, grad norm about 1, `nonfinite=0`, and `kl_stop=0`. Mean EV went from 0.005 to 0.125 (max 0.51) by round 8. A round took 2.1 s at 1200 ticks.

This is the least-verified change: 8 rounds, not a long run. `--minibatches 1 --target-kl 0` turns it off.

### 4. Loadout credit (bug)

The six free nets sample a loadout once per match. PR #33 trained that pick with `adv_t[i]`, the normalized GAE advantage of the first decision. Two problems:

- The first decision's features already contain the chosen skill one-hot, so its baseline `V(s0)` is conditioned on the pick. With a good critic the advantage averages to zero for every loadout, so it cancels exactly the signal the loadout head needs.
- GAE with λ = 0.95 per decision covers about the first 20 decisions (about 100 ticks). It does not cover the match the loadout is played for.

Now the advantage is the Monte Carlo return of the whole match, minus the critic on the pre-choice features (skill one-hot empty). Both are in critic units. The baseline does not depend on the action, so it is unbiased. It is fitted to the same return through a `0.5 × (V_pre − G)²` term. Unit test: `test_loadout_advantage_is_match_return_minus_pre_choice_value`. Exported JS is unaffected (the value head is not exported into a decision).

### 5. Early-stop floor (removed in Review 2)

The held metric is the best of 10 nets' mean place over 3–5 deterministic matches. That is quantized (steps of 1/3 for nets 4–9) and biased upward by taking the best of 10 noisy estimates. A lucky early check could hold the best key for 10 checks and end the run at round 55. On the CPU timings below that is about 6 minutes of a 1000-round slot. `--min-rounds 200` still tracks patience and the frozen-ceiling streak from round 1. It only refuses to stop before round 200. The cost is about 20 minutes of CPU time at most.

### 6–7. Throughput

Profiled on the sandbox CPU (4 cores, torch 2.14.1+cpu, Node 22) with one uncontended 1200-tick training round:

| Piece | PR #33 | This PR |
| --- | ---: | ---: |
| Training rollout, 1200 ticks, 2080 decisions (A/B, same seed) | 2.14 s | 1.80–1.94 s |
| Training round incl. PPO | about 2.3 s | about 2.1 s |
| Held check (3 partitions + 3 scripted tables) | 16.7 s | 9.3 s |
| Projected 1000 rounds incl. 200 held checks (CPU) | about 94 min | about 66 min |

The projection assumes matches keep their untrained length. As nets learn, matches can end earlier or last longer. Most of the per-decision cost was `torch.distributions` construction and per-head syncs around a 20 µs MLP. The Node v5/v6 RPC was about 2 ms per frozen decision, a small share of the total.

- Scripted tables: each of the 3 scripted tables used to simulate a full 3-table round and record only the first match. Now it plays only that table. Its match seed is the first draw of `Random(seed)`, the same as under `forced_order`. The held report before and after was compared with `json ==` at 1200 ticks and came out identical. `test_scripted_table_alone_matches_forced_partition` locks that equivalence.
- `sample_heads` now does one forward, one `torch.cat`, and one `.cpu()`, then masks and samples on CPU without distribution argument validation. On CUDA that is one sync per decision instead of about 12 (`isfinite`, `item`, and `log_prob` per head). On CPU the sampling ops and RNG stream are the same, and the A/B above produced the same 2080 decisions.

The PR #33 docs said the trainer "stacks decisions into one CUDA policy batch". It did not. `play_round` built an unused `grouped` dict and ran batch-1 forwards. The dead code is removed and the docs now say what happens. Truly batching across nets needs stacked weights (`torch.func` or `bmm`) because each net sits in a different match. That is deferred.

Thread count was checked: `torch.set_num_threads(1)` versus 4 measured 22.3 µs versus 21.5 µs per forward, and 0.986 versus 0.99 ms per decision. No change was made there. Two training processes on 4 cores did slow each other down to about 14 ms per decision, so run one job per box.

### 8–9. Safety and diagnostics

A NaN or Inf loss or grad norm now skips that step (`nonfinite` counts it) instead of poisoning Adam's moments and the weights for the rest of the run. The export's NaN to `wait` gate is untouched. Each round now prints:

```text
  ppo-diag mean/max  kl=0.0065/0.0114 clipfrac=0.0801/0.2000 ev=0.1253/0.5141 v_loss=0.0562/0.1146 gnorm=0.8863/1.7860 H=3.9574/4.0819 kl_stop=0 nonfinite=0
```

`summary.json` adds `value_scale`, `minibatches`, `target_kl`, and `min_rounds`.

#### Reading `ppo-diag`

- `kl` is the KL between the policy that collected the round and the one after the update, over every transition. Sustained values above about 0.03 mean the steps are too big. Values near 0 mean the policy is not moving.
- `clipfrac` is the share of samples outside the 0.2 clip. Sustained values above 0.3 mean the steps are too big.
- `ev` is the critic's explained variance before the update. It should rise above 0 over the first tens of rounds. If it stays negative, the critic is not learning.
- `gnorm` is the pre-clip gradient norm. It was about 1 here. Values in the tens mean the value scale is wrong (that was PR #33). Since the Gaussian init (Review 3), a mean of 2–6 on early rounds is normal.
- `kl_stop` and `nonfinite` should normally be 0.

## Flagged, not changed

### Reward (locked)

1. **Seat index decides place in most early matches.** `places()` breaks a full tie (score, kills, stars, lives, deaths) by lower seat index. In 120 early 1200-tick matches (the 5 eight-round runs above), 73 (61%) had at least one place decided only by seat index. The tied seats' place bonuses differed by 33 points on average. Seats are shuffled every round, so this is pure noise in the largest reward term and is uncorrelated with behaviour. In smoke, all four seats can sit at `6 (k0 s0 L3 d0)` and still receive +50 / 0 / −40 / −60 by seat. Suggested fix for Jacky: average the place bonus over tied seats (a 4-way tie is −12.5 each). It is a reward change, so it is not made here. Done in Review 2 (#3, #4). If the platform itself breaks ties by seat, that should be confirmed first.
2. **Passive play is an attractor.** Survival keeps 6 points, a kill is +3 in the window, and a death costs up to −50 taken-out plus place. Early boards are mostly `k0` with own-bomb suicides. Combined with point 1, "sit still and avoid bombs" is a strong local optimum. Watch the `kills=` tally in the round lines. If it stays near 0 after round 200, the reward, not the learner, is the limit.
3. **The dense term is small next to the sparse terms.** +2 per star and +3 per kill per window, against a place spread of 110 and −50 per early death. In practice the signal is sparse and credit relies on the critic, which is why #1 and #4 matter.
4. The taken-out midpoint is −36.55 for c = 2, not the brief's −31. This was already documented in the README.

### League and eval

- Each net gets exactly one match per round (about 200 decisions, one place outcome) per PPO update. That is high variance. More partitions per round would help, but it multiplies round time and changes what patience counts. Deferred.
- Net-only tables are zero-sum, and the mean place of nets there is fixed at 1.5. The held metric rewards one net dominating the others rather than the league beating v5/v6. The vs-v5/v6 place is printed in `summary.json`. Consider making it the selection metric with more scripted tables. Not changed: the metric is Jacky's.
- The held league is 12 fixed matches (seeded maps included), so checkpoint selection can overfit to those seeds.
- LR and entropy schedules span the 1000-round cap. If patience stops the run at round 250, LR is still about 2.6e-4 and entropy about 0.0078. The anneal only completes if the run goes long. (Moot after Review 2: the run always reaches the cap.)
- There is no resume. A crash means restarting from round 1, although `checkpoints/best` survives. Deferred: optimizer state plus a round counter in a `last/` checkpoint.

## Rejected or deferred

| Idea | Decision | Why |
| --- | --- | --- |
| Change γ 0.999, λ 0.95, clip 0.2, 4 epochs | Kept | No evidence against them once #1 was fixed. λ is per decision (about 5 ticks), so the GAE horizon is about 100 ticks, and γ per tick gives about 1000 ticks. That is sensible for 1200-tick matches. |
| Width above 256 | Rejected | 256 exports as 3,570,620 bytes (3.41 MiB) of JS. 512 is about 9.6 MiB, past the 4 MiB cap. |
| Recurrent trunk, IL from v5/v6, PBT | Deferred | Agree with the AD. Too large to verify before 14:30. |
| Batched multi-net forward or a CPU mirror for acting | Deferred | Not measurable here (no GPU). #7 already removes most CUDA syncs. |
| `torch.set_num_threads(1)` | Rejected | Measured no gain (above). |
| Average tied place bonuses, or any reward edit | Not done | Reward is locked. Flagged as reward point 1. Done in Review 2. |
| Larger default `--minibatches` (4) | Rejected for default | Clip fraction was 0.2–0.28 at the peak LR. 2 is the middle ground. |

## Verification

- `python3 -m unittest tank.v8.tests.test_v8` passes 47 tests: the 41 existing ones plus 6 new ones in `ReviewOpusTests`. Those cover the new defaults, value-scale linearity, the min-rounds floor, the non-finite step drop with diag fields, the loadout advantage, and scripted-table equivalence. Run 12 times in a row: all passed. One earlier run, during editing, reported an error that did not reproduce.
- `bash tank/v8/run.sh` (CPU smoke, 2 × 100 ticks) exits 0. Rounds took 0.44 s and 0.42 s. Parity: `feature=0.000e+00 forward=1.700e-16`. `best.js` is 3,570,620 bytes.
- `python3 -m tank.v8.train --full --rounds 15 --ticks 300 --eval-every 5 --patience 5 --min-rounds 0` exits 0. Held checks ran at rounds 5, 10, and 15. The run checkpointed, restored `checkpoints/best`, exported, and passed parity (forward 3.3e-16). The same command with the default `--min-rounds 200` records `min_rounds=200` and `stop_reason=rounds` in `summary.json`.
