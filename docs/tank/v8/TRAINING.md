# Tank v8.2 training

This is how `python -m tank.v8.train` and `bash tank/v8/run.sh` train the v8.2 cut. This push is the **warm-50 + no-warm-bomb revise of v8.2**: the star curriculum is 50 rounds, trainable nets cannot place a bomb during those rounds, warm rounds keep a teacher-only table, and full rounds mix seats 8–11 back in with the nets. `tank/runscript.js` is not touched, and nothing here is tipped. Jacky is watching the PR #40 1000-round run separately. This cut does not resume it.

## Start the run

From the repo root on the 4060 box:

```bash
bash tank/v8/run.sh --full
```

That plays 50 star-curriculum rounds and then exactly 10000 rounds of 1200 ticks at hidden width 256. There is no early stop. Held checks run every 20 full rounds. Each net keeps its own best 3 weight files. `best.js` is the single best of those files.

Pass `--full` every time. Without it, `run.sh` only runs the long loop when `torch.cuda.is_available()` is true, so a CPU-only torch wheel silently turns the slot into a 2-round smoke. Smoke skips the curriculum.

Time budget: the PR #40 CUDA run trained for 2592 s over 105 rounds with a held check every 5 rounds, about 24.7 s a round. This cut checks every 20 rounds instead, and it plays 10050 rounds (50 + 10000). On the review sandbox a 1200-tick round is about 2.1 s and a held check about 9.5 s, which is about 7 hours for the whole cut (10050 rounds plus 500 checks). If `round 1/10000 end` on CUDA is well above 5 s, `bash tank/v8/run.sh --full --device cpu` is likely the faster run on that box. Rollouts are batch-1 forwards, so the GPU mostly helps the PPO update.

There is no resume. If the process dies, the per-net top files and `checkpoints/last` still hold weights, but a restart begins again at the curriculum.

## Why v8.2: the PR #40 run

The live PR #40 run is the same league and the same reward as the measurements below. Two failures in that run are why this cut exists.

**Farmers vacuum the stars, and the nets never learn to take them.** Frozen v5 is a star-farm and v6 is the same loop with low-hp discipline. In the CUDA run that PR #40 is built on, v5 finished matches at 19–23 stars. Twenty stars is 40 official points. A kill-taking net in that same log (net 3, cloak, 4–6 kills) scores 12–18 from kills. The dense term pays the picker +2 and, under the PR #40 reward, charges every other living seat −0.25. At a table where v5 farms 20 stars, each other seat pays about −5 and the +2 never fires for them. The first 10 full-length rounds on this reward (seed 20261015, untrained nets) already show the credit missing: mean dense −2.6, star-denied −2.7 to −3.1, idle −6.5, about 12.6 idle windows out of 24. Round 10 of that log is `dense=-2.25 star_denied=-3.10 idle=-6.30 idle_windows=12.6`. The nets are paying for stars they do not pick up, and they are standing still. A short exposure to v5/v6 plus `+2` per star does not teach the star signal. That is why the opening rounds are a star curriculum, and why seats 8 and 9 are no longer two more free nets sitting in that same vacuum. The warm-50 revise lengthens that curriculum from 20 rounds to 50. Twenty rounds was too short for the walk into the center to stick.

**Place-only selection shipped a passive net.** The same CUDA run ended `rounds_ran=105 stop=patience best_round=55`. The held key was mean place, then mean score only as a tiebreak, so any place gap beat any number of kills. The round-55 checkpoint that won had no kill-taking. The kill-taking nets were not kept. v8.2 still has no early stop, and it stops treating place as a lexicographic key.

## Star curriculum, then 10000

Total play is 50 curriculum rounds plus 10000 full rounds. The 10000 is `--rounds`. The cosine and the entropy anneal span those 10000, not the curriculum.

| Phase | Rounds | League | Stars | Dense star term | Center breadcrumb | Net bombs |
| --- | --- | --- | --- | --- | --- | --- |
| Curriculum | 50 (`--star-warmup`) | Two net-only tables and one table of edge, hunter, v5, and v6. Farmers play. | all 5 sites each wave | +8 | +0.5 per Manhattan cell closed toward (10, 10). Walking back out cancels it. | off for nets 0–7 |
| Full | 10000 | All 12 seats shuffled into three tables, so the teachers sit with nets. | 1 site per wave, as before | +2 | off | on |

Warm rounds keep the teacher table. Seats 8–11 (edge, hunter, v5, v6) share one table, order shuffled. Nets 0–7 fill the other two. A random mix of the 12 seats was putting a farmer or the edge teacher into a net's match, so the warm-up never gave the nets a clean star table. The farmers still play: they play each other, with edge and hunter, on that table. They are not benched.

Full rounds do not use that table. `mixed_partition` shuffles all 12 seats into three tables of four, so edge, hunter, v5, and v6 sit with the nets. Leaving them on a teacher-only table for the main phase meant they only fought each other. Held-league greedy rounds use the same mixed shuffle. The three scripted v5/v6 tables are unchanged.

Warm rounds also take the bomb away from trainable nets. Early nets were placing a bomb and dying on it before they learned to walk, close on the center, or pick up a star, so the curriculum was spent on respawns. During `phase == "warm"` the util head's bomb index is illegal for bots 0–7. Teachers keep the normal bomb rules. Full rounds and the held league do not use this mask.

A wave is still every 50 ticks. During the curriculum each wave fills every traced star site that is empty, so one net cannot take the only star. The +8 is four times the normal +2 and larger than one kill's dense +3, so a star the net actually touches is visible in the return. It is still under a place step (20). After round 50 the reward, the wave size, the seating, and the bomb mask return to the full-phase rules. Curriculum rounds are logged `warm N/50` with `bench=none seating=teacher-table net_bomb=off`. They are not held-checked and they do not write a top file. A curriculum checkpoint would be whoever touched stars in the warm-up league, which is not the league that ships.

`--star-warmup 0` skips the curriculum. The 20-round linear learning-rate warmup (`--warmup`, which stays 20) then happens inside the 10000 instead.

### v8.1 lesson: the center breadcrumb

Jacky's v8.1 reading of the same failure: a net can learn that a star pays and still not know where the star is. The tile view in the feature vector is 5×5 (`MAP_RADIUS` 2). A corner spawn at `(2, 2)` does not see cell `(10, 10)`. The pickup slots do list a live star as a relative offset, but that is not a path, and the PR #40 rounds still left the nets idling in the corners while v5 farmed the center. Once a net is near the center, the star is in view and the pickup itself is easy.

The curriculum therefore pays the walk, not only the pickup. On each full 50-tick window the seat survives,

```text
dense += 0.5 × (Manhattan_to_(10,10)_at_window_start − Manhattan_now)
```

`(10, 10)` is the floored map center and the center star site. A corner spawn is 16 Manhattan cells away, so a one-way walk is `0.5 × 16 = +8`, the same as one heavy star and under a place step of 20. The term is signed. Walking back to the corner subtracts the same amount, so a shuttle does not farm it. A window with a death in it pays no center term: a respawn teleport is not a step. Chebyshev would have been the wrong distance: from `(2, 2)`, one step east stays at Chebyshev 8, so the first move toward center would have paid nothing. The full 10000 does not use this term. `--star-warmup-center 0` turns it off and leaves the +8 star and the five sites.

## Rounds, schedule, and checkpoints

One full round shuffles all 12 seats into three tables, plays the three matches lockstep for up to 1200 ticks, and runs one PPO update per trainable net. A warm round instead uses two net-only tables and one teacher table.

| Piece | Full run | What it does |
| --- | --- | --- |
| Curriculum | 50 rounds, then the budget | Higher star reward, 5 stars a wave, no net bombs. Teacher table. Farmers play. |
| Rounds | exactly `--rounds` (10000) after that | Mixed seating. Net bombs legal. No patience stop, no `--min-rounds` floor, no frozen-place stop. |
| Learning rate | curriculum ramps to `1e-3`, then cosine to `1e-4` on full round 10000 | The ramp is the 50 curriculum rounds. |
| Entropy bonus | `0.01` through the curriculum, then linear to `0.001` on full round 10000 | Explore while the stars are easy, quieter policy at the end of the 10k. |
| Held league | every `--eval-every` full rounds (20) | 3 greedy partitions plus 3 scripted v5/v6 tables. |
| Per-net top 3 | every held check | `checkpoints/net_XX/top1.pt`, `top2.pt`, `top3.pt`. That net only. |
| Tip | the best top1 across nets | `checkpoints/tip.json`. `best.js` loads that one file. |
| `checkpoints/last` | every held check, and at the end | Current weights, one file per net. Not the tip. |

The held score, lower better, is

```text
H = mean_place − 0.05 × mean_score − 0.15 × mean_kills
```

`mean_place` is tie-shared (0 is first). A four-way tie is 1.5. `mean_score` is official points `3×kills + 2×stars + 2×lives`. `mean_kills` is the mean kills per held match. Twenty official points equal one place. Each kill also adds 0.15 place on top of the 3 points already inside the score (those 3 points are another 0.15), so one kill is about 0.30 place and six kills are about 1.8 places.

That is enough to overturn the round-55 shape and not enough to overturn a real place-and-score lead:

| Seat | place | score | kills | H |
| --- | ---: | ---: | ---: | ---: |
| Passive, the round-55 shape | 0.83 | 6 | 0 | 0.530 |
| Killer, worse place | 1.33 | 21 | 5 | −0.470 |
| Place and score lead | 0.40 | 22 | 2 | −1.000 |
| Kills only, far back | 1.80 | 15 | 5 | 0.300 |
| Idle, star-avoiding | 1.20 | 6 | 0 | 0.900 |
| Same place, stars taken | 1.20 | 16 | 0 | 0.400 |

The killer beats the passive seat. The place-and-score lead still beats the kill-only seat. At the same place, taking stars beats leaving them, so the score does not reward star-avoidance. A gate that required beating v5 on score was rejected: v5 at 20 stars is about 40 points and 6 kills are 18, so the gate would refuse every kill-taking checkpoint that had not also farmed stars. `vs_teacher_place` is logged on the held line and stored on the checkpoint. It is not a gate.

Each check rewrites that net's own top 3 if the new score is among its best three. A file under `checkpoints/net_03/` is net 3's weights only. There is no `checkpoints/best` directory and no `rNNNN` pack of every net. `tip.json` names the rank-1 file with the lowest H. Ties break by lower place, then higher score, then higher kills, then lower net id, then the earlier round.

The first full check (round 20) always fills top1. Later checks log `since_best=N` when the global tip does not improve. That number never stops the run.

`--patience`, `--min-rounds`, and `--frozen-place-ceiling` were removed. Passing one exits at startup.

`--skip-eval` turns off the held league (nothing is saved as a top file, and the export uses the last weights). `--eval-every 0` turns off only the periodic checks. Smoke is 2 rounds, shorter than 20, so it does not write a top file and exports its last weights.

## Reward

The default (`--reward default`) is the PR #39 reward plus two small shaping terms and tie-shared place. Every term below is the full-phase reward, per seat. `T` is the scheduled match length (1200, or 100 in smoke). The 50 curriculum rounds are the exception: the dense star coefficient is +8 instead of +2, every wave fills all five star sites, and the [center breadcrumb](#v81-lesson-the-center-breadcrumb) is on. Nets cannot place a bomb. Farmers play on the teacher table. Idle, star-denied, taken-out, and place stay as in this table. After the curriculum the table is the reward for all 10000 rounds, bombs are legal, seating is mixed, and the center term is off.

| Term | When | Value |
| --- | --- | --- |
| Dense | every 50-tick window, and on the tick the match ends | `+2×Δstars + 3×Δkills − 0.5×hp_lost` (hull damage only, shield absorbs excluded, no life charge) |
| Taken-out | each death at tick `t` | `−50 × (1 − e^{2(t/T − 1)}) / (1 − e^{−2})`, from −50 at `t = 0` to 0 at `t = T` |
| Place | on the tick the match ends | `+50 / 0 / −40 / −60`; seats tied on (score, kills, stars, lives, deaths) share the mean of their places' bonuses |
| Idle | each full 50-tick window that is idle | `−0.5` (`--idle-penalty`) |
| Star denied | each star a rival picks up while this seat still has lives | `−0.25` (`--star-denied`), paid when the window closes |

A window is idle only when all of these hold: the seat was alive on every tick of the window, it never came within 3 cells (Chebyshev) of a live star or a living rival, and it picked up no star, took no kill, and dealt no hull damage. A window with a death or a respawn in it is never idle; the death already pays taken-out. The short last window of a match that ends early is never idle. Firing at walls does not clear it.

Magnitudes, measured on the first 10 full-length rounds (`--full --rounds 10`, untrained nets with the [Gaussian init](#weight-initialization), seed 20261015, mean per net seat per match):

| Term | Mean | Range over rounds 1–10 | Ceiling per match |
| --- | ---: | ---: | ---: |
| taken-out | −79.5 | −71 to −91 | −150 (three deaths at t = 0) |
| place | −24 | −20 to −25 | −60 |
| idle | −6.5 | −5.5 to −7.7 | −12 (24 windows) |
| star denied | −2.7 | −1.0 to −3.4 | −6 (24 stars) |
| dense | −2.6 | −1.7 to −3.6 | |

Under PyTorch's old uniform init, the same 10 rounds gave −80, −25, −6.5, −2.9, and −2.5, so the init change did not move the reward scale.

Both shaping terms stay under one tenth of the return and well under the smallest place step (20 points, 3rd to 4th). A seat that survives while idling is still far ahead of one that dies. In round 10, net 7 was idle for 14 windows, died once, and finished at −15. Net 1 in the same match died three times and finished at −169. Idle can nudge survivors toward stars and rivals. It cannot make dying worth it.

Other modes:

- `--reward locked` is the PR #39 reward, term for term: dense, taken-out, and the place table with the seat-index tiebreak. No idle, no star-denied.
- `--reward place_only` is the `+50 / 0 / −40 / −60` table only.
- `--reward place_jacky` is `+100 / −20 / −80 / −100` only.

`--idle-penalty 0` or `--star-denied 0` turns off that one term and keeps the rest of the default. `python -m tank.v8.calibrate` prints the split for a scripted kill and a scripted chip in every mode. The reasoning for each magnitude, and what was rejected, is in `docs/tank/v8/REVIEW_OPUS.md` (Review 2).

## Reading the log

Every line goes to the console and to `tank/v8/exports/logs/train_YYYYMMDD_HHMMSSZ.txt` (UTC). The first line names that file. The second line lists the settings. Check `tank v8.2`, `star_warmup=50 rounds=10000 ticks=1200 hidden=256 early_stop=off eval_every=20 lr=1.000e-03 lr_end=1.000e-04 warmup=20 idle_penalty=0.5 star_denied=0.25`. `warmup=20` is the ramp used only when `--star-warmup 0`. With the curriculum on, those 50 rounds are the ramp.

Curriculum rounds print `warm N/50`. Full rounds print `round N/10000`. A full-phase round looks like this. The `reward-terms` numbers are the documented round-10 measurement (seed 20261015, untrained nets); a live v8.2 round prints its own. The PPO line is the eight trainable nets:

```text
round 1/10000 start  lr=1.000e-03  entropy=0.0100  star_coef=2 stars_per_wave=1 center_coef=0 bench=none seating=mixed net_bomb=on
round 1/10000 end  2.26s  transitions=2311  lr=1.000e-03  entropy=0.0100
  m1  2/pierce P3 0 (k0 s0 L0 d3) | 0/shield P4 0 (k0 s0 L0 d3) | 8/pierce P2 3 (k1 s0 L0 d3) | 11/shield P1 54 (k4 s18 L3 d0)
  m1 tally  kills=5 deaths=9 suicides=4
  ppo  0:-0.044 1:0.002 2:0.096 3:-0.018 4:0.019 5:0.187 6:-0.166 7:-0.485
  reward-terms net-seat mean  dense=-2.25 taken_out=-75.92 place=-25.00 idle=-6.30 star_denied=-3.10 total=-112.57 idle_windows=12.6 n=8
  ppo-diag mean/max  kl=0.0001/0.0003 clipfrac=0.0000/0.0000 ev=-0.0269/0.1797 v_loss=0.0668/0.2091 gnorm=3.8233/13.0119 H=4.0193/4.1341 kl_stop=0 nonfinite=0
```

That `reward-terms` line is the measurement quoted in [Why v8.2](#why-v82-the-pr-40-run). On that older 10-net run `n=10`. v8.2's `n` is the number of trainable-net seats in the round, so a full round prints `n=8`.

- `warm N/50 start` is a curriculum round: `star_coef=8`, `stars_per_wave=5`, `center_coef=0.5`, `bench=none`, `seating=teacher-table`, `net_bomb=off`. Round 1 of the curriculum is `lr=2.000e-05`. Round 50 is `lr=1.000e-03`. Entropy stays `0.0100`. These rounds are not held-checked. `center_coef` is the v8.1 breadcrumb and is `0` on every full round. `bench=none` on warm and full: v5 and v6 play. On a warm round they play on the teacher table. On a full round they sit with nets (`seating=mixed`, `net_bomb=on`).
- `round N/10000 end` gives the wall time of that full round. On the review sandbox a 1200-tick round is about 2.1 s. Multiply by 10050 and add about 500 held checks at about 9.5 s each for the whole cut.
- Each `mN` cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`. Bots 0–3 are locked nets, 4–7 are free nets, 8 is the edge teacher (pierce), 9 is the hunter (boost), 10 is v5, 11 is v6. `P1` is first by the official order (score, kills, stars, lives, fewer deaths, seat index). The reward shares a full tie; the printed `P` does not.
- `mN tally` sums kills, deaths, and own-bomb suicides. `deaths == suicides` with `kills=0` means the nets are killing themselves with their own bombs. That should fall over the first hundred full rounds.
- `reward-terms` is the mean undiscounted return per net seat this round, split by term, and the mean number of idle windows (out of 24). Taken-out and place should dominate. If `idle` ever rivals `place`, or `idle_windows` stays near 24, lower `--idle-penalty`. A warm round's two net tables have no v5, so `star_denied` there is other nets taking stars. A full round mixes the farmers back in. During the curriculum a star the net picks up pays +8.
- `ppo-diag` is the update. `kl` above about 0.03 or `clipfrac` above 0.3 for long stretches means the steps are too big. `ev` (explained variance of the critic) starts near 0 (−0.06 to +0.02 over the first 10 rounds) and should climb above 0 over the first tens of rounds. If it sits well below 0, the critic is adding noise to the advantages. `gnorm` is the pre-clip norm of the last PPO step, before the 0.5 clip. Over the first 10 rounds it is 1.7–6.2 mean and up to 18 max. Under the old init it was 0.5–1.3 mean over rounds 1–5. The He trunk's activations are about five times larger, and they scale the head-weight gradients. A mean that climbs into the tens and stays there points at the value scale. `kl_stop` and `nonfinite` should be 0 on the full run. Smoke is the exception: its cap is 2 and it skips the curriculum, so smoke round 1 steps at the peak `1e-3` and can print `kl_stop` above 0. The full run's first step is the curriculum step `2e-5`.

Every 20 full rounds the held league prints progress and one result line. The first check is full round 20. Curriculum rounds do not print this:

```text
held round 20 improved  net=02 checkpoint=-0.470 mean_place=1.330 mean_score=21.000 mean_kills=5.000 vs_teacher_place=1.500  tip tank/v8/exports/checkpoints/net_02/top1.pt
held round 40 no improvement  net=02 checkpoint=-0.200 mean_place=1.400 mean_score=18.000 mean_kills=3.000 vs_teacher_place=1.600  best_round=20 since_best=20
```

`checkpoint` is H for the best net this check. `mean_place` is tie-shared, 0 is first. `vs_teacher_place` is that net's mean place on matches that include a teacher (edge, hunter, v5, or v6). `vs_v5_v6_place` is still stored on the checkpoint for the farmer tables. `since_best` counts full rounds since the global tip last improved. It never stops the run. Each check still rewrites every net's own top 3 when that net's H is among its best three, even when the tip line says `no improvement`.

The end of the run prints `training done  warmup_ran=50/50  rounds_ran=10000/10000`, `restored individual top1 checkpoints; tip net_XX round R`, the final held league, `export net i/8`, `parity done feature=… forward=…`, and one line with the shipped net, its loadout, its hash, `warmup_ran=50 rounds_ran=10000 stop=rounds best_round=R`. The process exits non-zero on `PARITY FAIL`.

`best.js` is the tip net, the rank-1 file with the lowest H. The final held league is played after each net has been restored from its own `top1.pt`, so those eight files can come from different rounds. That league is written into `summary.json`. It does not pick a different file for `best.js`.

`tank/v8/exports/summary.json` records `cut` (`v8.2`), `star_warmup_ran`, `rounds_ran`, `best_round`, `rounds_since_best`, `stop_reason` (always `rounds`), `early_stop` (false), `reward`, `idle_penalty`, `star_denied`, `checkpoint_formula`, `tip`, `last_checkpoint`, the schedule, the final held report per net, the export hashes, and both parity numbers.

## Knobs

PPO is factored across move, aim, fire, and util. The loadout head is trained once per match for the four free nets (seats 4–7); its advantage is the match's discounted Monte Carlo return minus the value head on the pre-choice features. Seats 8–11 are teachers and take no PPO step. Illegal logits are −1e9. γ = 0.999 per tick inside a decision interval. GAE λ = 0.95 per decision. Clip 0.2. Four epochs per round, each split into `--minibatches` shuffled minibatches, with advantages normalized over the whole round. Value loss weight 0.5 on targets divided by `--value-scale`. Gradient clip 0.5. A step with a non-finite loss or grad norm is dropped.

| Flag | Full default | Smoke default | Role |
| --- | --- | --- | --- |
| `--star-warmup` | 50 | 0 | Curriculum rounds before `--rounds`. `0` skips them. |
| `--star-warmup-coef` | 8 | 8 | Dense star coefficient during the curriculum. |
| `--star-warmup-wave` | 5 | 5 | Star sites filled each curriculum wave. |
| `--star-warmup-center` | 0.5 | 0.5 | Manhattan-cell breadcrumb during the curriculum. The full phase passes 0. `0` disables. |
| `--rounds` | 10000 | 2 | Full-phase rounds after the curriculum. The run trains all of them. |
| `--ticks` | 1200 | 100 | Match length. |
| `--hidden` | 256 | 256 | Trunk width. 512 does not fit the 4 MiB export. |
| `--reward` | `default` | `default` | `default`, `locked`, `place_only`, `place_jacky`. |
| `--idle-penalty` | 0.5 | 0.5 | Charge per idle window, default reward only. `0` disables. |
| `--star-denied` | 0.25 | 0.25 | Charge per rival star, default reward only. `0` disables. |
| `--lr` | `1e-3` | `1e-3` | Adam peak. |
| `--lr-end` | `1e-4` | `1e-4` | Learning rate on the last full round. |
| `--warmup` | 20 | skipped (2 rounds) | Linear ramp inside the 10000, used only when `--star-warmup 0`. On `--full` the 50 curriculum rounds are the ramp, and this flag stays 20. |
| `--entropy` | 0.01 | 0.01 | Entropy bonus through the curriculum and on full round 1. |
| `--entropy-end` | 0.001 | 0.001 | Entropy bonus on the last full round. |
| `--gamma` | 0.999 | 0.999 | Per-tick discount. |
| `--lam` | 0.95 | 0.95 | GAE λ. |
| `--clip` | 0.2 | 0.2 | PPO clip. |
| `--epochs` | 4 | 4 | PPO epochs per round. |
| `--minibatches` | 2 | 2 | Shuffled minibatches per epoch. |
| `--target-kl` | 0.02 | 0.02 | A net stops its remaining PPO steps for the round past 1.5× this approx-KL. `0` disables. |
| `--value-scale` | 50 | 50 | Critic target is return / this. The reward is unchanged. |
| `--eval-every` | 20 | 20 | Held-league period, full phase only. `0` disables periodic checks. |
| `--eval-rounds` | 3 | 1 | Greedy partitions inside each held league. |
| `--scripted-tables` | 3 | 1 | v5/v6 tables inside each held league. |
| `--sample-every` | 20 | 20 | Readable dump of that training round. `0` disables. |
| `--device` | `auto` | `auto` | `cuda` when present, else `cpu`. |
| `--seed` | 20261015 | 20261015 | |
| `--out` | `tank/v8/exports` | same | Exports, checkpoints, samples, logs. |
| `--log` | `{out}/logs/train_YYYYMMDD_HHMMSSZ.txt` | same | Console tee, UTC. |

`--full` and `--smoke` pick the round, tick, eval-round, scripted-table, and star-warmup defaults. Passing any of those flags overrides the default. CPU with no flags is smoke.

### Learning-rate and entropy formulas

Peak `η = 1e-3`, floor `η_min = 1e-4`. The floor is 10× under the peak, the same ratio as the old `3e-4` to `3e-5`. A floor of `3e-5` would be a 33× drop from `1e-3`, which this cut does not use.

On `--full` the 50 curriculum rounds are the linear ramp, and the 10000 is a pure cosine:

- Curriculum round `t` of 50: `η_t = η · t / 50`. Round 1 is `2e-5`. Round 50 is `1e-3`. Entropy stays `0.01`.
- Full round `t` of `C = 10000`: `p = (t − 1) / (C − 1)` and `η_t = η_min + ½ (η − η_min)(1 + cos(π p))`. Round 1 of the full phase is `1e-3`. Round 10000 is `1e-4`. Entropy is `0.01 + (0.001 − 0.01) · p`, so full round 1 is still `0.01` and round 10000 is `0.001`.

`--star-warmup 0` puts a 20-round ramp inside the 10000 (`--warmup` stays 20). For `t ≤ 20`, `η_t = η · t / 20`. For `t > 20`, `p = (t − 20) / (C − 20)` and the cosine above applies. Entropy still anneals across all 10000, including those first 20.

Smoke (`C = 2`, warmup 20, `C ≤ W`) skips the ramp: `p = (t − 1)/(C − 1)`. Round 1 is `1e-3` and round 2 is `1e-4`. Entropy is `0.01` then `0.001`. That first full-size step is why a smoke log can show `kl_stop` above 0. `--warmup 0` is pure cosine on any cap.

## Weight initialization

`DecisionNet` (`tank/v8/model.py`) draws every weight matrix from a zero-mean Gaussian when it is built, and sets every bias to 0. No weight matrix starts at zero. The std depends on the layer:

| Layer | Shape at width 256 | Weight std | Measured std (seed 20261015) | Why |
| --- | --- | --- | --- | --- |
| `fc1` | 256 × 348 | `sqrt(2/348)` = 0.0758 | 0.0760 | He (Kaiming) normal. Feeds a ReLU. |
| `fc2` | 256 × 256 | `sqrt(2/256)` = 0.0884 | 0.0880 | He normal. Feeds a ReLU. |
| `move`, `aim`, `fire`, `util`, `loadout` | 5, 8, 2, 3, 4 × 256 | 0.01 | 0.0094–0.0105 | Small policy head, so every head starts near uniform. |
| `value` | 1 × 256 | 0.01 | 0.0104 (256 draws) | Small critic head, so the untrained critic is close to constant. |
| every bias | | 0 | 0 | |

`fan_in` is the layer's input width. fc1 always reads 348 features. fc2 reads the trunk width, so a run with `--hidden H` uses `sqrt(2/H)` there. The six output heads use 0.01 at any width (`POLICY_HEAD_STD` and `VALUE_HEAD_STD`). The rule is the function `init_std` in `model.py`. The training seed is set before the eight nets are built, so the same `--seed` gives the same starting weights. There is no flag for the init.

Audit before this change: no weight matrix or layer was zero-initialized, but none was Gaussian. Every layer used PyTorch's default `nn.Linear` init, uniform on `±1/sqrt(fan_in)` for weights and biases. Its variance is `1/(3·fan_in)`, a sixth of He's `2/fan_in`, so the ReLU trunk shrank its input. On 2400 real observations (feature RMS 0.399), the old init gave hidden RMS 0.167 after fc1 and 0.073 after fc2. The new init gives 0.388 and 0.383. Nothing else in `train.py` writes weights; its only `zero_` call is `opt.zero_grad()`.

The 0.01 policy heads are the usual PPO choice. Early rollouts explore all actions evenly, and the first updates are not pulled by an arbitrary starting preference. Zero head weights would block the first policy gradient into the trunk, because that gradient goes through the head weights. On the same observations, the largest |logit| is under 0.17, and every head's entropy is within 0.1% of uniform:

| Head | Initial entropy | Uniform `ln n` |
| --- | ---: | ---: |
| move | 1.6085 | 1.6094 |
| aim | 2.0782 | 2.0794 |
| fire | 0.6916 | 0.6931 |
| util | 1.0977 | 1.0986 |
| loadout | 1.3859 | 1.3863 |

The value head is small for a different reason. A first pass used LeCun normal, `sqrt(1/256)` = 0.0625. The untrained critic then put out std 0.2–0.3 across states. After `--value-scale 50` that is about 10–15 return points, plus an offset of up to +1.19 (+59 points) at some seeds. GAE puts that noise into every advantage. On the first 10 full-length rounds, explained variance started at −0.59 and was still −0.22 at round 10. On round 1 the value-loss gradient in the trunk was also 8.4 times the policy gradient (0.95 against 0.11). That is the critic-dominated trunk Review 1 fixed with `--value-scale 50`. At 0.01, the critic starts at std 0.04 (about 2 points), and `ev` stays between −0.06 and +0.02 over the first 10 rounds. The trunk's value-to-policy gradient ratio is 1.4 (0.16 against 0.12), close to the old init's 1.5.

The init only decides where training starts. `load_checkpoint`, `load_state`, the float64 copy that the parity gate builds, and the JS export all use saved weights and replace the init, so checkpoints and exports from earlier runs load unchanged. A new run at the same seed starts from different weights than a run before this change.

`InitTests` in `tank/v8/tests/test_v8.py` pins this down:

- every `nn.Linear` is covered, and no weight entry is 0;
- each weight std is within 2% (fc1, fc2) or 20% (heads, value) of the table;
- fc1 and fc2 have Gaussian kurtosis 3 ± 0.2, against 1.8 for a uniform;
- every bias is 0;
- the trunk keeps more than 0.6 of its RMS through each layer;
- every head's initial entropy is at least 0.99 `ln n`;
- the untrained critic's output std is under 0.1;
- the same seed gives the same weight hash.

Under the old default init, the std and trunk-scale checks fail.

## Round samples

Jacky reads these by hand and sends them back for strategy notes. They are not a score.

Every `--sample-every` training rounds (default 20) the trainer writes that round under `tank/v8/exports/samples/rNNNN/`:

- `round.md` — the page to read. A reward-terms line (the same means as the console `reward-terms` line), then three matches. Each match opens with the same board line as the console (`1/boost P1 6 (k0 s0 L3 d0)`) and a tally of `kills`, `deaths`, and `suicides`. Then a table: bot, loadout, place, official points, kills, stars, lives, deaths, suicides, ending hp, idle windows, and that seat's training return for the match (all reward terms, undiscounted). Then a short highlight list: kills, deaths (an own-bomb death is marked `own_bomb`), and the first 8 star pickups.
- `round.json` — the same facts, plus the training seed, the reward mode and shaping magnitudes, the three-match partition, each match seed, each seat's reward split by term, the PPO line (`skip` when a net had fewer than two transitions), and the round's learning rate and entropy.

`P1` is first. The directory is under `tank/v8/exports/`, which is gitignored. `--sample-every 0` writes nothing. A smoke run of 2 rounds does not hit the default of 20, so it does not write a sample unless you pass `--sample-every 1`.

The log line is `sample round N wrote <path>`. The dump is one round's three matches. It does not keep a tick trace. Hits that do not kill are omitted. Star pickups after the first 8 are omitted, and the markdown says so.

## Scoreboard and own-bomb suicides

Official points are `3×kills + 2×stars + 2×lives`. A seat at 6 with an empty board is three lives and nothing else (`k0 s0 L3`). A seat at 0 is fully dead (`k0 s0 L0`). Early nets often print a board like:

```text
m3  1/boost P1 6 (k0 s0 L3 d0) | 4/pierce P3 0 (k0 s0 L0 d3) | 8/pierce P2 6 (k0 s0 L3 d0) | 3/cloak P4 0 (k0 s0 L0 d3)
m3 tally  kills=0 deaths=6 suicides=6
```

That is expected. It is not a missing kill credit.

`_die` is only reached from `hurt` when hull hp hits 0. Kill credit is incremented only when the shooter is a different seat.

- A rival shell that kills credits `killer.kills` and decrements `victim.lives`. Own shells never resolve against their owner, so a shell cannot be a suicide.
- A bomb hurts every living tank in the blast, including the owner. If the owner dies, `shooter == victim`: `deaths` and `lives` move, `suicides` increments, and nobody's `kills` moves. A rival caught in that blast is a normal kill for the bomber.
- `shooter is None` is not a production path. That death is marked `unattributed`. It does not count as a suicide.

Each match log line is followed by `mN tally  kills=.. deaths=.. suicides=..`. The line adds `FLAG deaths>kills+suicides` when some death was neither a rival kill nor an own-bomb suicide. A 0-kill wipeout whose tally is `deaths == suicides` is the early-net pathology: the net sat on its own bomb. The same board string and tally are written into `round.md` and `round.json`.

## Match end

A match ends when fewer than two seats still have lives, or when the tick cap is reached. One seat left is the sole survivor. Zero seats left is a same-tick wipe. Either way that tick finalizes the scoreboard: the open dense window closes, and the place bonus is paid, the same as on tick `T`. That short last window is never charged as idle.

Taken-out still uses `t/T` with the scheduled cap (`T` is 1200 in a full run and 100 in smoke). An early finish does not rescale those deaths onto the shorter match. A seat that is dead this tick but still has lives left is respawning, and the match continues. Two seats with lives left is still a match.

## Arena and features

Training maps are 21×21. The characters are exactly `. g w s b m`, in that order in the feature one-hot.

- `.` and `g` are passable. `w` blocks hulls, does not block shells, and does not block line of sight. `s`, `b`, and `m` are solid. Out of bounds is steel, and so is any other character.
- The border is steel. `IRON_RING_21` and `generate_arena` are both 4-fold symmetric. The generator is not the official Arena RNG.
- Spawns are `(2, 2)` and its three clockwise rotations, `(18, 2)`, `(18, 18)`, `(2, 18)`. Seat `s` uses index `(s+2) % 4`. The tank stands on the cell center, so the coordinates are `(2.5, 2.5)` and the matching rotations.
- Star sites are the floored center `(10, 10)` plus the axial ring of 3: `(10, 7)`, `(13, 10)`, `(10, 13)`, `(7, 10)`. The full league spawns one live star per wave. The 50-round curriculum fills every empty site.
- The network input is 348 floats. The groups, in order, are in [Net inputs](#net-inputs).

The JS encoder used to leave an unknown tile on the mound channel. It now uses steel, matching `encode_obs`.

Shield absorbs up to 2 hits and that absorb is not hull `hp_lost`. Boost moves at 1/2 cell per tick. A pierce shell keeps going through brick, mound, and tanks, including a point-blank shot; steel stops it. Cloak hides a tank past Chebyshev 1 and drops when that tank fires. Cloak, boost, and pierce last 30 ticks, the same family as the measured shield, and that duration is still an assumption. The reward is in [Reward](#reward) above.

## Net inputs

`encode_obs` is the network input: 348 floats, same order as `feature_names()`. Masks are not concatenated onto it. Each row is one purpose group. Position of a star or a rival sits inside that object's slots, not in a separate coordinate block.

| Range | Purpose | Normalization |
| --- | --- | --- |
| 0–0 | Clock | Match tick / 1200. |
| 1–4 | Loadout | One-hot of shield, boost, pierce, cloak. All zero until a free net has chosen. |
| 5–29 | Own position and status | Position and center offset / map size. Hp, lives, ammo, cooldowns, shield, and other buffs / their caps. |
| 30–68 | Rivals | Up to 3, nearest first. Relative position / map size. Hp and buffs / their caps. Empty slots are 0. |
| 69–116 | Pickups | Up to 8 stars, repairs, and ammo, nearest first. Kind one-hot and relative position / map size. |
| 117–158 | Shells | Up to 6, nearest first. Relative position / map size. Heading is −1, 0, or 1. |
| 159–174 | Bombs | Up to 4, nearest first. Relative position / map size. Fuse / 20. |
| 175–324 | Map tiles | 5×5 one-hot channels (floor, grass, water, solid, brick, mound). Off-map is solid. |
| 325–340 | Scoreboard | This table's four seats. Score / 60, lives / 3, alive, and whether the seat is me. |
| 341–347 | Events | 1 if this observation included that event. |

Action masks are four 0/1 vectors beside that input. Move has 5 (wait is always legal; N/E/S/W only onto an open cell). Aim has 8, all legal. Fire has 2 (fire needs ammo and a clear cooldown). Util has 3: none, skill when its cooldown is 0, bomb when its cooldown is 0 and no bomb is already out. Warm rounds force that bomb bit off for nets 0–7. Teachers are not masked that way. The stored PPO mask is the one that was applied.

The trunk is 348 → 256 → 256, then six heads: move 5, aim 8, fire 2, util 3, loadout 4 (once per match, free nets only), and a scalar value.

## Console log

Every line printed by a training run is also appended to a text file, so an AFK run still has the full record. Stdout and stderr both go to the terminal and to the file. That includes round start and end lines, the leaderboard, held-league progress, sample paths, export and parity lines, and a traceback if the process crashes.

The default file is

```text
tank/v8/exports/logs/train_YYYYMMDD_HHMMSSZ.txt
```

The stamp is UTC. The `Z` is that label. The first line of the run prints the path once:

```text
log file tank/v8/exports/logs/train_20261015_045200Z.txt timezone=UTC started=2026-10-15T04:52:00Z
```

`--log path/to/file.txt` uses that path instead and still appends. `--out` changes the default directory because the default log lives under the export directory. `tank/v8/exports/` is gitignored, and so is `tank/v8/exports/logs/`.

## Source budget

AGX takes one JS file with the weights inlined. The export is `json.dumps` of the float lists plus `tank/v8/js_policy.js`, not a packed binary. Measured on an untrained net (the digit count is the same order after training):

| Width | Parameters | JS size |
| --- | ---: | ---: |
| 128 | 64,151 | 1.34 MiB |
| 256 | 161,047 | 3.35 MiB |
| 512 | 453,143 | 9.43 MiB |

Parameters are `H² + 373H + 23` at feature width 348 (two hidden layers, six heads). A 4 MiB source budget fits width 256 and does not fit width 512. An earlier note of about 1.9 MiB for width 256 does not match this JSON encoding. A width-256 smoke export of `best.js` on this branch is 3,521,523 bytes (3.36 MiB). Width 256 is still the one under 4 MiB. The Gaussian init leaves the parameter count alone. At the same seed, the untrained width-256 export is 58,365 bytes smaller than under PyTorch's uniform init (3,571,131 bytes). About 53 KB of that is fc1 and fc2: the larger He std puts more weights at |w| ≥ 0.1, and those print one leading zero shorter. About 9 KB is the zero biases, which print as `0.0`.

Changing the width changes `best.js`, and the source-size check has to be run again on a real export.

## Why this schedule

The held league decides which file ships, and it decides that per net. A later PPO update on net 3 cannot replace net 3's `top1.pt`, and it never writes into another net's directory. That is what makes it safe to train the whole 10000. Cosine decay keeps the search at `1e-3` after the curriculum and the late updates near `1e-4`. Entropy stays at `0.01` while the stars are easy, then anneals to `0.001` across the 10000. Both finish because the run always reaches its last full round. The 50 curriculum rounds are the linear ramp, so full round 1 is already at the peak and is not a cold `1e-3` step on random weights. Smoke is too short for that ramp, so its first round stays at the peak.
