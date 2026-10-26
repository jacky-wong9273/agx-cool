# Tank v8 — neural self-play

This tree is a separate path from the live rule bot. `tank/runscript.js` is untouched and nothing here is tipped to agx.cool.

v8.2 is a lockstep simulator of rsi-tank-3.1, a factored decision network, and an exporter that writes one AGX `act(o)` file with the weights inlined. Training is self-play in a league of 8 networks, two scripted teachers, and two frozen rule bots. The policy is the only decision maker. A NaN or a throw becomes `{commands:[{type:'wait'}]}`.

v8.3 changes the training reward to `--reward rank` and adds a 200-round warm-to-full bridge.

- Every term is in official points.
- A death costs its life plus `ρ × ticks out of play / 50`: the respawn trip, or every tick left for the final death.
- Place is `+9 / +3 / −3 / −9` on the official standings.
- The simulator plays the platform's one-live-star rules in that mode.
- Each round logs every seat's reward by term.

v8.4 keeps the rank reward and fixes what the live tip did on rsi-tank-3.1:

- The simulator plays the platform's game (`--engine platform`, `--map platform`). The executor, call cadence, vision, shell flight and hits, reload, skills, bombs, kill credit, spawns, observation schema, and maps are fitted rule by rule to 32 platform matches in `docs/tank/traces/` (the tip's two TEST matches of 2026-10-16 plus 13 TEST and 17 MAIN jobs of the same day). `python3 -m tank.v8.platform_check` and `python3 -m tank.v8.replay_check` report no mismatch on any of them.
- Shells: only a diagonal shell that meets steel reflects, twice at most, and the third steel contact ends it. A reflected shell can hit its owner. A straight shell stops on steel. Brick and mounds never reflect: they absorb the shell and lose 1, so a brick breaks on its second hit. Pierce is the next shell only, at 2 damage, and it destroys the one block it breaks through.
- Bombs deal 2 damage to every tank in the blast, the owner included, as the rules page says. The suicide bomb is a real platform rule and stays.
- Fire is masked when the shot is a steel dud or can bounce back onto the shooter (`--fire-guard`). The same guard is in the exported JS.
- Each shell that touches no rival costs 0.05 (`--wasted-shot`).
- The trunk is 348 → 128 → 128 (64,151 parameters, 40% of v8.3's 161,047). "384" was the 348 input features; no layer is 384 wide. The JS forward pass skips zero inputs. On the 313 calls the tip answered in the TEST traces, a CPU smoke `best.js` (794,203 bytes) projects to 2.31 s of the 10 s seat CPU budget with the 1.5× load headroom, and any trained weights of that shape to at most 2.99 s. The shipped tip projects to 63 s. `python3 -m tank.v8.budget` measures any export.
- `tank/v8/viewer/index.html` replays an AGX Cool match and its simulator shadow side by side on a canvas (`python3 -m http.server -d tank/v8/viewer 8000`).

v8.12 is the `--full` run: 40000 rounds, 4000 path-warm, 28000 nets-only, 8000 late with v5 and v6. Break is +0.01 and an extra −0.02 when a living enemy is in sight. Star pickup, active star, and the move share are +6 / +6 / +3. Path α and β follow `0.04·exp(1−u)` and `0.06·exp(u)` with `u = clip(d/40, 0, 1)` and `d` the open-walk length after the step. The learning rate re-warms every 4000 rounds. Weights and Adam moments are not reset. The architecture is the v8.11 parallel trunks (57,394 parameters, ability-on at index 348, three advantage streams, repair force). The tip is still only the late block, and it is a TEST tip. This cut does not write a MAIN tip and does not start a live `--full`. The dig is the v8.11 TEST tip: mean score 0.208, places 4ths×5, break farm 129/387 shots, stars us 1 vs opp 99. `--curriculum v811` is the previous `--full`.

v8.11 (`--curriculum v811`) was the `--full` run: 80000 rounds on the same warm / nets-only / late blocks as v8.10. Each bot is a shared encoder plus three parallel trunks (57,394 parameters). Move and shoot read ability-on at index 348 (1 while shield, cloak, boost, or pierce is up). The ability trunk does not run on cooldown and is not sampled from a stale logit. Three advantage streams, one value head each. Repair seats with `hp < 3` and the skill ready are forced to cast by the env. Rewards stay on one trunk: stepped life −0.25/−0.75/−1, invalid steel or edge −0.5, kit `+(2.5−hp)` on a pickup only, grass `+0.5−0.5·e^{t/50}`, open idle −0.05 except grass or a closer path step, empty wave −1 per 50 ticks if alive with no kill, star, or kit, path +0.04/−0.06 with no mid-zero and no wave cap, shoot kill +3, break +0.05, own ricochet −3, no rival-hit chip, ability idle `−0.2·e^{t/50}` on that trunk only, and active −2 once on the cast that turns an effect on plus +2 per star and +3 per kill while it stays up. Move also gets half of those additives (+1 / +1.5) and not half of the −2. The dig is `r43000`, `r44000`, and `r45000`: farm about 45% of spawns, first star late, path paid without a pickup, pierce and cloak idle, about 90% wasted shots, own-bomb about 19% of deaths, and about two thirds of matches ending early. The tip is still only the late block, and it is a TEST tip. This cut does not write a MAIN tip and does not start a live `--full`. `--curriculum v810` is the previous `--full`: 80000 rounds, three sequential trunks per bot (~64k, about 60/30/10). Rounds 1–10000 are warm on the live one-star rule (not a multi-star populate): path α/β start at 0.20/0.08 and anneal to 0.05/0.02, the wave cap stays ±1, and Adam peaks at 5e-3 with a re-warm every 5000. Rounds 10001–70000 are four nets and one match at the v8.9 path dial, on a separate learning-rate schedule (`--lr` 1e-3). Rounds 70001–80000 seat 4 of 6 from v5, v6, and those four nets, one match, no edge-cleaner and no kill-focus. The tip is taken only from that last block. β (path farther) is 0 inside the centered near-middle box `[5, 15] × [5, 15]` (Chebyshev ≤ 5 from cell (10, 10)) and rises to the full annealed knob on the map edge. α is unchanged. One wave of path stays at most +1, under a −2 life and a +2 star. Mid samples `r44760`, `r44800`, and `r44820` are why: path paid without a convert. Do not interrupt a live `--full` for this dial. Cold-restart onto the tip only if Jacky asks. The tip stays that late block, and it is a TEST tip. This cut does not write a MAIN tip. The v8.9 samples under `tank/v8/exports/samples/` are why: pre-late nets share a few stars (`r39000`, `r39540`, `r39800`) while `move_path` is +4 to +5 and `move_life` is −5.50; late v5/v6 take 10–15 stars (`r49880` match 1 tick 317 kill, tick 318 v6 star) and edge/kill sit on 0 stars (`r40660` match 1, `r49880` match 3). `--curriculum v89` is the previous plan: 50000 rounds, no warm, then a 4→8 copy with edge, kill-focus, v5, and v6. `--curriculum v88` is the plan before that: 50000 rounds on the same 348 → 128 → 128 trunk. The first 2000 drop the star wave 5 → 4 → 3 → 2, four learning nets, and write no checkpoint. Rounds 2001–40000 are the platform's one star. The last 10000 true-copy those four nets to eight (a separate Adam each), shuffle in the edge clearer (`edge.js`), kill-focus (`hunter.js`), v5, and v6, and play three matches a round. The learning rate re-warms to the full peak at each warm boundary and every 5000 rounds after that. The tip is taken only from that last block. A warm trace is not a tip: `docs/tank/traces/2026-10-18_v3_e2a26cd7c0db_*` averaged score 0.30, about 67% wallish shots, and 2 stars against about 88. Shaping adds idle-with-star −1 (grass 0), wall fire −0.15, blocked move −0.10, self-bomb −0.5, ability success +2, ability waste −3, and keeps an ordinary miss at −0.05. A typical pile of those is −5.5, under one place step of 6 (the place span is 18). `--curriculum v87` (or `stages`) is the v8.7 plan below. `tank/runscript.js` is untouched.

v8.7 keeps that league and replaces the 50-round warm-up and the 200-round bridge with three star stages over the 10000 rounds: 1000 at 5 stars, 5000 at 3 (center, north, south), 4000 at the platform's one star. Jacky reported the live v8.6 run: early multi-star rounds contest stars, and by about full round 1000, after the bridge, stars collapse to about 5 league-wide. That run is not a tip. Learning rate and entropy re-warm between stages. Weights and Adam moments continue. Each stage writes `checkpoints/stageA` (and B, and C), one weight file and one Adam file per net. `--curriculum v86` is the v8.6 schedule. `--curriculum v87` runs this plan from the v8.8 tree.

v8.6 keeps v8.5's reward and takes the teachers out of the training tables. Jacky reported the live v8.5 run at about full round 800: nets about 0 stars, v5 and v6 about 46. The committed 300-round A/B is the same shape at a smaller count (nets 0.16–0.20 stars a seat, farmers 18.6–20.1).

- Twelve locked nets, three of each loadout. Seat `i` plays shield, boost, pierce, cloak, shield, … (`LOADOUTS[i % 4]`). Each table is one of each. The free loadout head is not used.
- `--farmers 0` (the default) seats no v5, no v6, no edge, and no hunter. `--farmers 1` replaces one rotating shield net with v5. Scripted v5/v6 tables stay eval probes (ids 14 and 15) and still enter H.
- `--league v85` is the v8.5 roster exactly: eight nets, teachers at 8–11, teacher-table warm rounds, mixed full rounds.
- Reward defaults are unchanged: `--breadcrumb star`, `--breadcrumb-full 0.1`, `--place-key points`, fire guard on, wasted shot 0.05.

v8.5 keeps v8.4's game and changes two reward terms. In the v8.4 run at round 2836 the nets took no stars, idled most windows, and lost every star to v5 and v6.

- The breadcrumb (`--breadcrumb star`) pays each cell closed on the shortest open path, on the current terrain, to the nearest live star, else the nearest star site. It is paid on the tick the distance changes, and it stays on at 0.1 a cell after the bridge (`--breadcrumb-full`). v8.4's Manhattan breadcrumb to (10, 10) dead-ends from 208 of the 256 platform spawns; the path never does.
- The place reward (`--place-key points`) ranks on official points alone, and seats tied on points share. A hull chip in a 6-point tie no longer swings 12 points of place. The printed `P`, round samples, and the held league keep the official standings.
- `--breadcrumb center --breadcrumb-full 0 --place-key standings` is v8.4 bit for bit.
- In a 300-round A/B on two seeds, the v8.5 nets took about three times v8.4's stars after the bridge (0.16 and 0.20 a seat against 0.06), and the held league preferred v8.5 on both seeds. Both cuts' tips still take 0.00–0.07 stars a match at a v5/v6 table, where each farmer takes about 11.

The rules review, the parity table, the formulas, the why for each change, and the A/B are in `docs/tank/v8/TRAINING.md`. The [Reward](#reward) section below is the v8.2 reward, still available as `--reward default`.

## One command

From the repo root, on the 4060 box:

```bash
bash tank/v8/run.sh --full
```

That installs `torch` and `quickjs` and runs `python3 -m tank.v8.train --full`: 40000 rounds of 1200 ticks, parallel trunks, on the platform engine and the 32 recorded maps, with no early stop. Path-warm is 4000 one-star rounds. Nets-only is the next 28000. The last 8000 seat 4 of v5, v6, and the four nets. The learning rate re-warms every 4000 rounds. The tip is chosen only in that late block. A live `--full` is not interrupted for the path-farther dial; cold-restart onto the tip only if Jacky wants that mid-run file. No MAIN tip. `tank/v8/train.sbatch` is the same `--full` run for Slurm. Jacky 2026-10-21: keep that file materialized in `tank/v8` on train branches (a real file, not a symlink). Samples use the staged default below, not a dump every 20 rounds. `--curriculum v89` is the previous 50000-round plan. `--curriculum v87` is the 10000-round stage plan: stage A (1000) pays +8 per star and fills all five sites, stage B (5000) pays +5 on `(10, 10)`, `(10, 7)`, and `(10, 13)`, and stage C (4000) is the platform one-star game at +2. That breadcrumb is Jacky's v8.1 lesson, retargeted in v8.5 onto the star path: under the 5×5 tile view a corner spawn cannot see the star, so the star term never fires until the walk is paid. Always pass `--full`: without it, a CPU-only torch silently runs the 2-round, 100-tick smoke (`bash tank/v8/run.sh` with no flags is that smoke). How to read the log, the reward, the 348 inputs, and every knob are in `docs/tank/v8/TRAINING.md`. Why the earlier cuts exist, on top of the PR #40 reward, is in `docs/tank/v8/REVIEW_OPUS.md` (Review 4).

The notebook `tank/v8/train_v8.ipynb` is the same full run. Run All from the repo root trains the 50 + 10000 budget. Set `SMOKE = True` in its train cell for a 2-round check. Jacky is watching the PR #40 1000-round run separately. This cut does not resume it.

Useful flags:

```bash
bash tank/v8/run.sh --full                 # v8.12: 40000 x 1200, 4k path-warm, 28k nets, 8k teachers, tip only after round 32000
bash tank/v8/run.sh --full --curriculum v811  # v8.11: 80000 x 1200, flat path, parallel trunks
bash tank/v8/run.sh --full --curriculum v810  # v8.10: 80000 x 1200, warm then nets-only then late, tip only after round 70000
bash tank/v8/run.sh --full --curriculum v89  # v8.9: 50000 x 1200, no warm, three trunks, tip only after round 40000
bash tank/v8/run.sh --full --curriculum v88  # v8.8: warm 5→4→3→2, then one star, then eight nets
bash tank/v8/run.sh --full --curriculum v87  # v8.7: 10000 x 1200 in stages A/B/C
bash tank/v8/run.sh --full --curriculum v86  # v8.6: 50 curriculum + 10000 (first 200 are the bridge)
bash tank/v8/run.sh --full --league v85    # v8.5 exactly: eight nets, teachers at 8–11, same reward
bash tank/v8/run.sh --full --device cpu    # same v8.10 run, forced onto the CPU
bash tank/v8/run.sh --full --league v85 --breadcrumb center --breadcrumb-full 0 --place-key standings  # v8.4 exactly
bash tank/v8/run.sh --full --league v85 --shell-rules v8.2 --fire-guard off --wasted-shot 0 --hidden 256 \
  --breadcrumb center --breadcrumb-full 0 --place-key standings  # v8.3 exactly
python3 -m tank.v8.budget --module tank/v8/exports/best.js  # seat CPU budget of an export
bash tank/v8/run.sh --full --reward default --hidden 256  # the v8.2 reward and simulator, as trained on 952d907
bash tank/v8/run.sh --full --forfeit-ema 0 # rank reward with the forfeit rate held at --forfeit-rate (1.0)
bash tank/v8/run.sh --full --reward locked # PR #39 reward (no idle, no star-denied, seat tiebreak)
bash tank/v8/run.sh --full --idle-penalty 0 --star-denied 0   # default reward without the two shaping terms
bash tank/v8/run.sh --reward place_only    # ablation
bash tank/v8/run.sh --reward place_jacky   # ablation
python3 -m tank.v8.calibrate               # reward numbers, no training
python3 -m tank.v8.platform_check docs/tank/traces  # platform engine vs 32 replays and 28 training files
python3 -m tank.v8.replay_check docs/tank/traces    # every shell step vs the 32 replays
python3 -m tank.v8.viewer_export pair docs/tank/traces/<...>_replay.json  # a replay and its shadow for the viewer
python3 -m http.server -d tank/v8/viewer 8000       # the viewer, at http://localhost:8000/
python3 -m unittest tank.v8.tests.test_v8
```

Seed is `20261015` (`--seed` overrides it).

## Training strategy

A run trains 50 curriculum rounds and then every one of its `--rounds` (10000 on `--full`). There is no patience stop, no minimum-round floor, and no frozen-place stop; those flags were removed. The held league picks which file ships, one net at a time. Trunk width, the learning rate, and the entropy bonus are below. Formulas, the full knob list, and the source-size budget are in `docs/tank/v8/TRAINING.md`.

- The trunk defaults to 348 → 128 → 128 (`--hidden 128`). `--hidden 256` is the v8.3 square trunk, 348 → 256 → 256, and `--hidden H1,H2` any other. A random-init export is 0.755 MiB of JS at 128 → 128 and 1.867 MiB at 256 → 256. The binding limit is the 10 CPU seconds per seat, not the 4 MiB source (`docs/tank/v8/TRAINING.md`, v8.4 size cut).
- Adam's peak is `1e-3`. The 50 curriculum rounds ramp linearly up to that peak (round 1 is `2e-5`, round 50 is `1e-3`). The 10000 then cosine-decays to `1e-4`. The floor is 10× under the peak, the same ratio as the old `3e-4` to `3e-5`. `--warmup` stays 20 and is the ramp only when `--star-warmup 0`. Smoke's cap is 2, so it skips warmup: round 1 is `1e-3` and round 2 is `1e-4`. Each round logs `lr=` and `entropy=`.
- Entropy stays `0.01` through the curriculum, then anneals linearly to `0.001` on full round 10000. Both anneals finish because the run always reaches that round.
- Held league: every 20 full rounds, 3 greedy skill tables plus 3 scripted v5/v6 tables (eval only; ids 14 and 15). The log prints `scripted table i/3`. Smoke still plays one scripted table, `[0, 14, 15, 4]`. Each net writes its own `checkpoints/net_XX/top{1,2,3}.pt`. `checkpoints/last` is the current weights, one file per net, refreshed on every check. `--league v85` greedy rounds shuffle the teachers back in, and its scripted ids are 10 and 11.
- Readable round dumps go to `tank/v8/exports/samples/rNNNN/round.md` and `round.json`. Jacky 2026-10-21: the default is staged, not every 20 rounds. Rounds 1–1000 write at most one sample per 100 rounds (on 100, 200, …, 1000). After that, one sample per 1000 rounds. `--sample-every 0` writes nothing. A positive `--sample-every N` is a flat override. The leaderboard cell is `1/boost P1 6 (k0 s0 L3 d0)`, with a per-match tally of kills, deaths, and own-bomb suicides. The same console lines are appended to `tank/v8/exports/logs/train_YYYYMMDD_HHMMSSZ.txt` (UTC; `--log` overrides the file). See `docs/tank/v8/TRAINING.md`.

- Review changes (`docs/tank/v8/REVIEW_OPUS.md`): critic targets are return / 50 (`--value-scale`; the v8.3 rank reward uses 10 because its returns are about a fifth as large), two PPO minibatches per epoch (`--minibatches`) with a per-net KL stop (`--target-kl 0.02`), and (Review 2) no early stop at all. Each free net's loadout pick is credited with the match return minus a pre-choice baseline. Scripted held tables simulate only their own match. Non-finite PPO steps are dropped. Each round prints a `ppo-diag` line (KL, clip fraction, explained variance, value loss, grad norm) and a `reward-terms` line (mean return per net seat by reward term). Review 2 adds the idle and star-denied terms and tie-shared place to the default reward. Review 4 is this cut: the star curriculum (including the v8.1 center breadcrumb), the H checkpoint score, per-net top 3, the edge and hunter teachers, and the `1e-3` schedule.

These are capacity, a smaller step size later in the run, and less late policy noise. Deeper nets, recurrence, imitation of the frozen bots, and population-based training are not in this cut. A wider export changes `best.js` size and CPU, so run `python3 -m tank.v8.budget --module` on the real export before shipping it.

## Reward

This section is the v8.2 reward (`--reward default`). The v8.3 training default, `--reward rank`, is in `docs/tank/v8/TRAINING.md` (The rank reward).

v8.2 training reward for the 10000 full rounds, match length `T` (1200 in a full run, 100 in smoke). The 50 curriculum rounds use the same terms with the dense star coefficient at +8, five stars a wave, and `+0.5` per Manhattan cell closed toward `(10, 10)` (signed, so a trip back out cancels it). Farmers play on the teacher table, and nets cannot place a bomb. That center term is the v8.1 lesson in `docs/tank/v8/TRAINING.md`. It is off after the curriculum:

**Dense**, every `W = 50` ticks, on the windows that close at ticks 50, 100, … and on the tick the match ends if that tick is not already a window boundary:

```text
+2 × Δstars + 3 × Δkills − 0.5 × hp_lost
```

`hp_lost` is hull points removed inside that window. Shield absorbs add nothing. The killing blow's hull points stay in `hp_lost` (a 3 hp tank that dies in one hit contributes −1.5; a 1 hp tank contributes −0.5). The life counter is a different term.

**Taken-out**, once per death at tick `t`:

```text
−50 × (1 − exp(c × (t/T − 1))) / (1 − exp(−c))    with c = 2
```

`t = 0` is −50. `t = T` is 0. At `t = T/2` the closed form is about **−36.55**. An earlier note said the middle was about −31. That figure does not match `c = 2` (`c ≈ 1` would). Training keeps `c = 2` and the closed form.

**Place**, on the tick the match ends, by the official score `3×kills + 2×stars + 2×lives`. The match ends when fewer than two seats still have lives (one survivor, or a same-tick wipe) or when tick `T` is reached. Taken-out still divides by the scheduled `T`, not by the tick an early finish happens on:

| Place | Default | `place_jacky` ablation |
| --- | ---: | ---: |
| 1st | +50 | +100 |
| 2nd | 0 | −20 |
| 3rd | −40 | −80 |
| 4th | −60 | −100 |

The official order breaks ties by kills, then stars, then lives, then fewer deaths, then lower seat index. The default reward does not use that last step: seats tied on score, kills, stars, lives, and deaths share the mean of their places' bonuses (a four-way tie is −12.5 each). `--reward locked` keeps the seat-index tiebreak.

**Idle**, default reward only, −0.5 (`--idle-penalty`) for each full 50-tick window in which the seat was alive on every tick, never came within 3 cells (Chebyshev) of a live star or a living rival, and had no star, no kill, and no hull damage dealt. At most −12 per 1200-tick match.

**Star denied**, default reward only, −0.25 (`--star-denied`) for each star a rival picks up while this seat still has lives, paid when the window closes. At most −6 per 1200-tick match.

Why those magnitudes, and what was rejected, is in `docs/tank/v8/REVIEW_OPUS.md` (Review 2). Measured sizes on full-length rounds are in `docs/tank/v8/TRAINING.md`.

Lives still move the official score, so they still move place. They are not subtracted again inside the dense window. A scripted check (`python3 -m tank.v8.calibrate`) kills seat 0 for 3 hull points at tick 10 of a 100-tick match:

| Mode | Seat 0 total | Split |
| --- | ---: | --- |
| default | −110.2673 | taken-out −48.2673 + dense −1.50 + place −60 + idle −0.50 (window 2) |
| default, 1 hp chip, no death | −14.00 | dense −0.50 + place −12.50 (four-way tie) + idle −1.00 (two windows) |
| `locked` | −109.7673 | taken-out −48.2673 + dense −1.50 + place −60 |
| `place_only` | −60 | place only |
| `place_jacky` | −100 | place only |

Charging the lost life a second time (the official 2 life-points, or 1 life) would move the default kill total off that split. The unit test `test_kill_does_not_charge_the_life_in_the_dense_window` locks the split. Hull loss is applied once: the window that closes at tick 50 consumes it, and the window at tick 100 does not replay it.

Ablations, `--reward`:

- `locked` — the PR #39 reward: dense, taken-out, and the place table with the seat-index tiebreak
- `place_only` — the +50 / 0 / −40 / −60 table only
- `place_jacky` — the +100 / −20 / −80 / −100 table only

## League

Twelve seats, all locked nets. Warm rounds, full rounds, and held-league greedy rounds each play three skill tables: one shield, one boost, one pierce, one cloak. Teachers are not in those tables.

| Slot | Who | Loadout |
| --- | --- | --- |
| 0, 4, 8 | networks, locked | shield |
| 1, 5, 9 | networks, locked | boost |
| 2, 6, 10 | networks, locked | pierce |
| 3, 7, 11 | networks, locked | cloak |
| 12 | scripted `tank/v8/frozen/edge.js`, not seated | pierce |
| 13 | scripted `tank/v8/frozen/hunter.js`, not seated | boost |
| 14 | frozen `tank/v8/frozen/v5.js`, not seated (`--farmers 1` replaces one shield) | shield |
| 15 | frozen `tank/v8/frozen/v6.js`, not seated | shield |

The copies of a skill are shuffled, table `t` takes copy `t`, and the order inside the table is shuffled. `--farmers 0` is the default. `--farmers 1` drops shield seat 0, 4, or 8 by `(round − 1) % 3` and puts v5 there. v6, edge, and hunter stay out. Scripted held-league probes are the only training-time matches against v5 and v6: `[0, 14, 15, 1]`, `[1, 14, 15, 2]`, `[2, 14, 15, 3]`. They are not training tables.

`--league v85` restores the previous roster. Nets 0–3 are locked (shield, boost, pierce, cloak), nets 4–7 sample the loadout head, and the teachers sit at 8–11 inside the 12-seat shuffle. Warm rounds put the four teachers on one table. Full rounds and held-league greedy rounds shuffle all twelve.

v5 is blob `847ca076f91201ce2d027fda0edeefc7f5dca1af` from commit `a8f39f54b89b13abf9d84cfbb7949ffca04092fa`. v6 is blob `11fd023abc580c6b5b2f3596857c3ea98fdc1484` from commit `3c5a8fb880395a6585b9bbd3fec49919831a62a6`. File hashes and the check commands are in `docs/tank/v8/frozen.md`. `tank/runscript.js` on this branch is not those files and is not modified. Edge and hunter are not copies of a tipped blob.

Locked nets ignore the loadout head. Under `--league v85` the free nets see a feature vector with the skill one-hot empty, sample once, then play that skill for the match. Export bakes one legal string into each JS file (the locked skill, or, for a v8.5 free net, the greedy loadout head on a zero vector).

## Net inputs

The policy input is the 348-float `encode_obs` vector. It is documented by purpose in `docs/tank/v8/TRAINING.md`, one range per group: clock, loadout, own position and status, nearest rivals, stars and other pickups, shells, bombs, the 5×5 tile view, the table scoreboard, and this step's events. Star and rival coordinates live inside those object slots. Masks (move, aim, fire, util) are separate 0/1 vectors. Warm rounds turn the bomb bit off for every net. Heads are move, aim, fire, util, loadout, and value. v8.6 does not train the loadout head.

## Training log

Every line is flushed. A round prints when it starts and when PPO finishes, then a compact board. `P1` is first place. The score on each seat is the official points `3×kills + 2×stars + 2×lives`, followed by `(k kills, s stars, L lives, d deaths)`. The next line is that match's kill / death / suicide tally. A net with fewer than two transitions is `skip` on the PPO line. The block below is the line shape.

```text
round 1/10000 start  lr=1.000e-03  entropy=0.0100  star_coef=2 stars_per_wave=1 center_coef=0 bench=none seating=mixed net_bomb=on
round 1/10000 end  2.1s  transitions=221  lr=1.000e-03  entropy=0.0100
  m1  0/shield P2 6 (k0 s0 L3 d0) | 10/shield P1 8 (k0 s1 L3 d0) | 4/cloak P4 4 (k0 s2 L0 d3) | 11/shield P3 6 (k0 s0 L3 d0)
  m1 tally  kills=0 deaths=3 suicides=3
  m2  1/boost P1 8 (k0 s1 L3 d0) | 2/pierce P3 4 (k0 s2 L0 d3) | 5/shield P2 6 (k0 s0 L3 d0) | 8/pierce P4 2 (k0 s1 L0 d3)
  m2 tally  kills=0 deaths=6 suicides=6
  m3  3/cloak P1 9 (k1 s0 L3 d0) | 7/boost P2 6 (k0 s0 L3 d0) | 6/pierce P3 4 (k0 s2 L0 d3) | 9/boost P4 2 (k0 s1 L0 d3)
  m3 tally  kills=1 deaths=6 suicides=5
  ppo  0:1.234 1:skip 2:0.812 3:0.440 4:0.220 5:skip 6:0.105 7:0.331
```

The block above is the v8.5 line shape (teachers on the board, eight PPO cells, `bench=none seating=mixed`). A v8.6 round prints `farmers=none seating=skill-tables`, twelve PPO cells, and `who` as `net N shield` (or boost, pierce, cloak). Teachers 12–15 are not on a training board. Curriculum rounds use the prefix `warm N/50` and log `star_coef=8 stars_per_wave=5 center_coef=0.5 farmers=none seating=skill-tables net_bomb=off`. Full rounds keep `seating=skill-tables` and log `net_bomb=on` after the bridge.

After training, the post-train eval prints `eval round i/n` and `scripted table i/3` (smoke prints one scripted table, `i/1`). Export prints `export net i/12` (`i/8` under `--league v85`). Parity prints `parity start` and `parity done feature=… forward=…`.

## Checkpoints (no early stop)

The full default is 50 curriculum rounds plus `--rounds 10000`, and the run trains every one of them. Smoke stays 2 rounds × 100 ticks and skips the curriculum. `--full` and `--smoke` still select those defaults. Passing `--rounds` yourself sets the full-phase budget.

Every `--eval-every` full rounds (default 20) the trainer rebuilds `Random(seed + 10007)` and plays a fixed greedy league: `--eval-rounds` skill-table rounds (3 when not smoking, 1 when smoking; `--league v85` shuffles teachers in) plus `--scripted-tables` scripted tables against frozen v5 and v6 (default 3; smoke's default is 1). The three v8.6 tables are `[0, 14, 15, 1]`, `[1, 14, 15, 2]`, and `[2, 14, 15, 3]`. The v8.5 tables are `[0, 10, 11, 1]`, `[1, 10, 11, 2]`, and `[2, 10, 11, 3]`. The log prints `scripted table i/3`. Curriculum rounds are not checked.

The score, lower better, is `H = mean_place − 0.05×mean_score − 0.15×mean_kills`. Place is tie-shared: seats tied on score, kills, stars, lives, and deaths share the mean of their places, so seat index does not decide it. The old key was place first and score only as a tiebreak, which is how round 55 of the CUDA run shipped a no-kill net. The formula and the numeric table are in `docs/tank/v8/TRAINING.md`. `vs_teacher_place` is logged. It is not a gate.

Each check keeps that net's own best three held rounds. One file is one net:

```text
tank/v8/exports/checkpoints/net_00/top1.pt
tank/v8/exports/checkpoints/net_00/top1.json
tank/v8/exports/checkpoints/net_00/top2.pt
tank/v8/exports/checkpoints/net_00/top3.pt
…
tank/v8/exports/checkpoints/net_11/top1.pt
tank/v8/exports/checkpoints/tip.json
tank/v8/exports/checkpoints/nets_index.json
tank/v8/exports/checkpoints/last/net_00.pt
```

There is no `checkpoints/best` directory and no `rNNNN` pack of every net. A file under `net_03/` is net 3's `state_dict` only. Teachers (ids 12–15, or 8–11 under `--league v85`) are scripts and have no checkpoint. `tip.json` names the rank-1 file with the lowest H. That is the only file `best.js` loads. Equal H keeps the earlier round. Every check, and the end of training, also overwrites `checkpoints/last/` with the current weights, one file per net. `last/` is not ranked and is not the tip. Adam moments are not stored, so there is no resume. A check whose global tip does not improve logs `since_best=N` and still updates each net's own top 3. Nothing stops the run before its last full round. `--patience`, `--min-rounds`, and `--frozen-place-ceiling` were removed and exit at startup if passed.

`--skip-eval` skips both the periodic checks and the final league, so no top file is written. `--eval-every 0` turns off only the periodic checks.

Before the final eval and the JS export, the run loads each net from its own `checkpoints/net_XX/top1.pt` when this run wrote a tip. Those twelve files (eight under `--league v85`) can come from different rounds. `best.js` is the stored tip net, not whoever wins the re-eval. A smoke run is shorter than `eval_every`, so it exports the last training weights and says so.

`summary.json` records `cut` (`v8.6`), `league`, `farmers`, `skill_map`, `teacher_ids`, `teachers_in_training`, `breadcrumb`, `breadcrumb_full`, `place_key`, `engine`, `map`, `shell_rules`, `fire_guard`, `wasted_shot`, `star_warmup`, `star_warmup_ran`, `rounds_cap`, `rounds_ran`, `best_round`, `rounds_since_best`, `stop_reason` (always `rounds`), `early_stop` (false), `checkpoint_formula`, `tip`, `reward`, `idle_penalty`, `star_denied`, `last_checkpoint`, `value_scale`, `minibatches`, `target_kl`, `eval_every`, `eval_rounds`, and `scripted_tables`. The field `rounds` is the full-phase budget.

## Network and actions

Trunk: two ReLU layers, 128 then 128 units by default (`--hidden 128`). Every weight matrix starts Gaussian, and every bias starts at 0. The trunk uses He normal `N(0, 2/fan_in)`, and the six output heads use `N(0, 0.01²)`, so the policy starts near uniform and the critic near constant. Std values and the audit are in `docs/tank/v8/TRAINING.md` (Weight initialization). Factored categorical heads:

| Head | Values |
| --- | --- |
| move | wait, face north, east, south, west, then one `go` when the cell is legal |
| aim | turret 0..7, emitted when it changes |
| fire | no, yes (only with ammo and `fireCd` clear; with `--fire-guard`, not a steel dud or a shot that can bounce back onto the shooter, given the drawn move and aim) |
| util | none, skill, bomb |
| loadout | shield, boost, pierce, cloak (free nets, once per match) |
| value | critic |

Illegal logits are set to −1e9. Training samples, in the order move, aim, fire, util, so the fire mask can depend on the move and aim. Export is greedy argmax in the same order. Log probability is the sum of the four decision heads under the masks that were applied. PPO, γ = 0.999 per tick inside a decision interval, λ = 0.95, clip 0.2. The place bonus lands on the tick the match ends, inside whichever decision interval covers that tick.

Commands are `go`, `turn` (`left`/`right`), `aim` (`dir` 0..7), `fire`, `skill`, `bomb`, `wait`. At most 16. A move the mask forbids becomes `wait`: onto steel, brick, mound, or water, onto a rival's cell, or onto either end of a rival's move (on the v8.2 engine, a rival's destination or a bomb). An empty plan becomes one `wait`.

### `act(o)` and `onIdle`

The platform calls `act(o)` and takes `{commands, speech, loadout?}`.

- `commands` is a non-empty list of at most 16 of the command types above.
- `speech` is a list. The exported net sends `[]`. The frozen kit sends at most one string, trimmed to 40 characters.
- `loadout` is one of `shield`, `boost`, `pierce`, `cloak`, and it is present only when `o.first` is true. Later decisions omit it. If a first observation omits the field, the kit fallback is shield. The exporter always sends one of the four names.
- In the exported net, a NaN feature, a non-finite pre-activation, hidden unit, or logit, a layer shape that does not match its weight, or a throw becomes `{commands:[{type:'wait'}], speech:[]}`. ReLU does not turn NaN or −Infinity into 0.

Frozen v5 and v6 do not hand-write `act`. Their entry is `act(o) = TankKit.step(o, onIdle)`. The kit calls `onIdle(me, rivals, game)` once per decision. `onIdle` queues with `me.go(n)`, `me.turn('left'|'right')`, `me.face(0..3)`, `me.aim(0..7)`, `me.aimAt(x, y)`, `me.fire()`, `me.useSkill()`, `me.bomb()`, `me.wait(n)`, and `me.speak(text)`. The kit throws if that queue would pass 16; both tipped scripts cap their own plans at 14, and an empty plan becomes one `wait`. `o.first` is not an argument of `onIdle`. Each frozen file wraps `TankKit.step` and clears its match state when `o.first` is set, because that flag never reaches `onIdle`.

`game` is the kit view of the same observation: `tick`, `size`, `center`, the cached `map`, `tile(x, y)` (out of bounds reads as steel), `passable`, `headings` (dir 0..7), `dirTo`, `pickups`, `shells`, `bombs`, and `scoreboard`. The kit turns the tuple rows below into `{kind,x,y}`, `{x,y,dir,owner}`, `{x,y,fuse,owner}`, `{seat,score,lives,alive}`, and events `{type,a,b}` before `onIdle` sees them.

### Observation fields

`Match.observation` in `tank/v8/sim.py` is the object both `encode_obs` and the frozen `act(o)` receive. Rows are tuples, which is the shape the kit indexes. The Python encoder also accepts the dict form of those rows.

| Field | Contents |
| --- | --- |
| `tick` | int, the decision tick |
| `first` | true only on that seat's first consumed observation of the match. Respawn does not set it again |
| `size` | 21 |
| `center` | `[x, y]` |
| `map` | 21 strings, row `y`, characters `. g w s b m`. On the platform engine, as on the platform, only on the first call and on the next call after terrain changes. The kit and the exported net cache it between calls |
| `me` | `seat`, `x`, `y`, `cell` `[x, y]`, `moving`, `hull` 0..3, `turret` 0..7, `hp`, `ammo`, `fireCd`, `reload`, `skill`, `skillCd`, `effects` (`shield`, `cloak`, `boost`, `spawn_guard`, `pierce`, ticks left), `shieldHp`, `pierce`, `bombCd`, `bombActive`, `lives`, `score`, `kills`, `deaths`, `stars` |
| `rivals` | visible seats only, nearest not yet sorted: `seat`, `x`, `y`, `cell`, `moving`, `hull`, `turret`, `hp`, `effects` |
| `board` | four rows `[seat, score, lives, alive]` with `alive` 0 or 1 |
| `shells` | `[x, y, dir, owner]` |
| `pickups` | `[kind, x, y]`, `kind` one of `star`, `repair`, `ammo` |
| `bombs` | `[x, y, fuse, owner]` |
| `events` | `[type, a, b]`, consumed on read. `hit_taken` (`a` hull points removed, `b` shooter or −1), `hit_dealt` (`a` hull points, `b` victim), `pickup` (`a` kind), `died` (`a` lives left), `respawn` (`a`, `b` cell), `kill` (`a` victim), `rejected`. A shield absorb that removes no hull writes no hit event |

Rivals are filtered with the visibility rule before this object is built: line of sight (water does not block; a diagonal is blocked when both side cells are solid), grass hides past Chebyshev 1 unless the target fired within 5 ticks, cloak hides past Chebyshev 1. The platform engine also limits sight to 8 cells (Euclidean), shows rival shells and bombs only in range and sight, and sends `me.skill` as null on the first call, all as traced. The v8.2 engine sends `map` on every call and has no range limit.

## Features

`encode_obs` in `tank/v8/features.py` is the training encoder. The JS file reimplements the same layout. `feature_names()` is the schema (348 floats).

| Block | Width | Scaling |
| --- | ---: | --- |
| tick | 1 | `/ 1200` |
| loadout | 4 | one-hot, empty until a skill is chosen |
| self | 25 | position `/ size`, hull `/ 3`, turret `/ 7`, hp `/ 3`, ammo `/ 4`, cooldowns over their maxima, effects over their durations, kills `/ 10`, stars `/ 10`, deaths `/ 3`, score `/ 60` |
| rivals | 3 × 13 | nearest visible rivals, Chebyshev |
| pickups | 8 × 6 | nearest star / repair / ammo |
| shells | 6 × 7 | nearest, plus a closing scalar |
| bombs | 4 × 4 | fuse `/ 20` |
| tiles | 5 × 5 × 6 | one-hot `. g w s b m`, out of bounds as steel |
| board | 4 × 4 | score `/ 60`, lives `/ 3`, alive, self |
| events | 7 | hit_taken, hit_dealt, pickup, died, respawn, kill, rejected |

The encoder reads the observation fields above. Partial observability is the rival list. Training and export call the same Python encoder; the shipped file is the JS copy, checked to 1e-9 on holdout observations. The JS bot caches `o.map` the way the kit does.

## Simulator

`tank/v8/sim.py` steps one match. The trainer runs three matches lockstep. Each net's forward runs on CUDA when it is present, one decision at a time, because the eight nets sit in different matches. Movement, shots, and the four teachers stay in Python / Node. That is the honest 4060 split: the MLP and PPO update are the GPU part; the tick loop is not a CUDA kernel.

Trace-backed (see `docs/tank/v8/data_manifest.json`, blobs on `main`):

- Map 21×21, tiles exactly `. g w s b m`, tick cap 1200 (the match also ends when fewer than two seats still have lives), 3 lives, hp 3, ammo 4, fire cooldown 5, reload 12 (on the platform engine a shot does not restart a running reload)
- Skill cooldowns on the platform engine: shield 120, boost 100, pierce 110, cloak 140, repair 150, counting while dead; skill durations shield 30, boost 40, cloak 40, pierce 60. The v8.2 engine keeps 120 and 30 for every skill
- Normal speed 1/3 cell per tick, boost 1/2, stored as 2 and 3 cell-sixths
- Shells move one Chebyshev cell per tick and deal 1 hull damage, 2 for a pierce shell on the platform engine
- Shield 30 ticks, absorbs 2 damage, and that absorb is not hull `hp_lost`
- Bombs: fuse 20, cross of reach 2, 2 damage to every tank in it including the owner (1 on the v8.2 engine), cooldown 40
- Spawn guard 20, first observation after respawn reads 19; respawn delay 30
- Stars at tick % 50 == 0, one live star in the full league, one of the five sites (center plus the axial ring). The 50-round curriculum fills every empty site
- Supplies at tick % 150 == 75, ammo then repair, and a kind does not respawn while that kind is still on the map
- Repair pickup is +1 hp
- Score field is `2×lives + 3×kills + 2×stars`. Three lives and an empty board is 6. A kill is +3 for the shooter. A star is +2. Zero lives is taken out
- Spawns: seat `s` uses index `(s+k)%4` of `(2.5,2.5), (18.5,2.5), (18.5,18.5), (2.5,18.5)`, with `k` drawn per match on the platform engine and 2 on the v8.2 engine; hull `(index+1)%4`; turret `hull*2+1`
- No spawn guard on the opening spawn, only after a death
- Decision observations are the start of the tick, which is the end of the previous tick (a skill cast this tick is already counted down once on the next decision)

`--map platform`, the default on the platform engine, draws one of the 32 maps recorded in the platform replays (`tank/v8/platform_maps.json`), transposed half the time. `IRON_RING_21` is the static map from replay `8f76e226` (铁环-21). It is 4-fold symmetric, and so is `generate_arena(seed)`, the `--map arena` generator. The official Arena RNG is not in this repo, so a generated map will not match a live seed cell for cell, and the generator places no interior steel. `python3 -m tank.v8.calibrate` prints the reward split. `python3 -m unittest tank.v8.tests.test_v8` checks speeds, the illegal `go`, the star wave, reload, respawn, the platform engine and shells against the 32 replays, the seat CPU budget, and the JS parity.

## Weights hash

After a run, `tank/v8/exports/summary.json` lists each net. The hash is SHA-256 over `state_dict` order of the parameter name (UTF-8) followed by the little-endian float32 bytes of that tensor. The same function is `tank.v8.model.weights_sha256`. A smoke hash and a full-run hash differ; both use this procedure. The JS file embeds the same float32 values, each as the shortest decimal that parses back to it, so the forward pass can be checked without loading a sidecar at match time.

On its first call, `act` builds every layer into a `Float64Array` and checks its shape and that every weight is finite. After that it checks only each pre-activation, hidden unit, and logit. A NaN or an infinity in `fc1` / `fc2` (including a bias of NaN or −Infinity) and a layer shape that does not match its weight, bias, and input all return `{commands:[{type:'wait'}]}` before any aim or move is decoded. ReLU does not map those values to 0. After that, each linear layer multiplies only the nonzero entries of its input. A skipped term is `w × 0` with a finite `w`, so the sums and the actions are the dense ones. Loading the default 128 → 128 file takes about 9 ms on Node and 35 ms on QuickJS. The slowest call, the first, which builds the layers, is about 7.4 ms on QuickJS and under 30 ms on Node. Later calls average about 0.46 ms on Node, 1.1 ms with `--jitless`, and 0.75 ms on QuickJS (`python3 -m tank.v8.budget`, 313 recorded platform calls).

Parity gate, fail the process on a miss:

- JS `encodeObs` vs `encode_obs`, max abs ≤ 1e-9
- JS `forwardNet` vs a float64 PyTorch forward, max abs ≤ 1e-5, including the loadout head

## What a 4060 run costs

The 348 → 128 → 128 policy is small next to the tick loop. Rollout forwards are batch 1 per decision; there is no cross-net policy batch. Each decision makes one device-to-host copy. CUDA mainly speeds the PPO update.

Measured on the review sandbox (4 CPU cores, no GPU, torch 2.14.1+cpu), one 1200-tick training round on the platform engine including PPO takes about 2.5 s (2.49 to 2.65 s over three v8.4 rounds), and one full held check takes about 6.5 s. This cut plays 10000 rounds and 500 held checks, about 8 hours of that CPU time, assuming matches keep their untrained length. The three matches stay on CPU. With `--farmers 0` the training tables do not start the teacher Node processes.

A full run is 50 curriculum rounds plus 10000 rounds, each 1200 ticks × 3 matches, and it always runs all of them. A held check every 20 full rounds plays `--eval-rounds` greedy partitions (3 in the full setting) and 3 scripted tables. A greedy partition simulates 3 matches. A scripted table simulates only its own match. The PR #40 CUDA run measured 2592 s for 105 rounds with a check every 5 rounds (24.7 s a round, checks included). This cut checks every 20 rounds, so that blend does not transfer. Read `round 1/10000 end`. If that CUDA round is well above 5 s, `bash tank/v8/run.sh --full --device cpu` is likely faster on that box. Smoke is still 2 rounds × 100 ticks, one greedy round, and one scripted table, and with the default `eval_every` of 20 it does not run a periodic check.

On this CPU sandbox (no CUDA, torch 2.14) a v8.4 run of 1 curriculum round and 2 full 1200-tick rounds on the platform engine (`OMP_NUM_THREADS=1 python3 -m tank.v8.train --full --star-warmup 1 --rounds 2 --eval-every 0 --device cpu`) took 2.42 s and 2.64 s for the two full rounds. Feature parity was 0. Forward parity was 2.8e-16. The best net was `net_05` (shield). Its parameter hash is `95e4ba178535d3ff6e8438a09c9f1c4243c3152880cd7324f4620a08767848bc`. The exported `best.js` hashed to `fb12d18910f320a46c77b7c5e071442bdd795d9c9cc769fb6d3ba228c03a2651` and was 794,203 bytes (0.757 MiB). `python3 -m tank.v8.budget --module` on it gives 0.75 ms a call on QuickJS, 1.54 s of the 10 s seat budget, and 2.31 s with load. Those digests need `OMP_NUM_THREADS=1`; another thread count changes the PPO sums and the weights. They are that short run, not a 10000-round one. The 4060 runs the same tick loop on CPU and moves the MLP and the PPO update onto CUDA. The network is 128 → 128 on a 348-vector, so the GPU share is the small part of the wall clock.

## Assumptions still open

v8.4 replaced most of the old `ASSUME` list with platform rules, each with its source in `tank/v8/constants.py` (DOCS for the rules page, TRACE for the replays) and in `docs/tank/v8/TRAINING.md` (Simulator parity):

- Skill durations (40 / 40 / 60), per-skill cooldowns, bomb cooldown 40, bomb damage 2 to the owner too, and spawn-guard immunity (12 of 12 traced hits on a guarded tank absorbed) are now DOCS and TRACE.
- Platform shells are checked against all 32 replays, not assumed: 21,823 shell steps, 2,333 blocks, and 1,263 terrain events with no mismatch (`python3 -m tank.v8.replay_check docs/tank/traces`). That includes the one pierce shell squeezed between two breakable sides (`cf343b16` tick 39), which destroyed both and flew on.
- v8.2 shells and the v8.2 engine (`--shell-rules v8.2`) are kept only to reproduce v8.3. The replays contradict each of their shell rules: pierce through tanks, brick and mounds reversing a shell, own shells passing their owner, a 24-cell range.

Still open, implemented and tested but not pinned by a trace (the full list is UNVERIFIED in `docs/tank/v8/TRAINING.md`):

- Supply waves: the ammo and repair sites and timing are the v3 model. The viewer's shadow takes pickups from the replay instead of predicting them
- A boosted turn does not use the hull (the page says so; no trace separates it)
- The local arena generator is symmetric and seeded, and it is not the official Arena RNG. Only `--map arena` uses it

## PA checklist

- Sim, train, export, and `tank/v8/train_v8.ipynb`
- Feature and action schema above, plus the `act(o)` / `onIdle(me, rivals, game)` contract and the raw observation fields
- Loadouts: shield, boost, pierce, cloak
- Default reward (dense, taken-out, tie-shared place, idle, star denied), the PR #39 `locked` reward, and the two place-only ablations
- League: 12 locked nets, three of each loadout, skill tables, teachers benched (`--league v85` is 8 nets, 4 locked and 4 free, plus edge, hunter, v5, and v6)
- Data manifest with JSONL hashes: `docs/tank/v8/data_manifest.json`
- Seed `20261015`
- Weights hash procedure above; the run writes the digests
- Holdout parity and league eval against v5 and v6, printed in `summary.json`
- Per-round leaderboard with kills, stars, lives, and deaths on each seat, plus an own-bomb suicide tally (`FLAG` if a death has no killer and no suicide). A match ends at the tick cap or when fewer than two seats still have lives. v8.2 budget: 50 star-curriculum rounds, then 10000 full rounds, no early stop, held league every 20 full rounds, each net's own top 3, `tip.json` for `best.js`, width 256 (v8.4: 128), learning rate `1e-3` to `1e-4`, entropy anneal (`docs/tank/v8/TRAINING.md`)
- Arena 21×21, tiles `. g w s b m`, the five star sites, the four spawns, 4-fold symmetry, and the 348-float encoder (`docs/tank/v8/TRAINING.md`)
- AGX drop-in: `tank/v8/exports/best.js` and `net_00.js` … `net_11.js` (`net_07.js` under `--league v85`), weights inline, legal commands only
- v8.4: the platform engine and maps checked against 32 platform replays and 28 training files (`platform_check`, `replay_check`), the fire guard in Python and JS, the wasted-shot term, the 348 → 128 → 128 trunk with the zero-skipping JS forward pass, `python3 -m tank.v8.budget` against the seat CPU, init, per-call, and source limits on the recorded platform calls, and the side-by-side viewer `tank/v8/viewer/index.html` (`docs/tank/v8/TRAINING.md`)
- v8.5: the star-path breadcrumb (no dead end on any of the 256 platform spawns, a potential under random play with deaths, broken walls, and pickups) and the points-only place reward, ties shared, with the official standings kept for logs and the held league (`StarContestTests`)
- v8.6: teachers out of the training tables (`--farmers 0`), three locked seats of each loadout, skill tables on warm, full, and held-league greedy rounds, scripted v5/v6 tables kept as eval probes (`--league v85` restores the v8.5 roster)
