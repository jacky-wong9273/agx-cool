# Multiplayer Tank Battle — PLAN v6 (low-hp discipline)

> **Numbering corrected 2026-10-14.** This file is tank **v6**. An earlier draft of this same build (PR #23, closed) skipped a number. The live shield star-farm at `a8f39f54` is tank **v5** (agx.cool version 5). Its plan is `PLAN_v5.md`. Trace files for that tip keep the name `2026-10-14_v6_*`.

Tank only. Poker stays in `docs/poker/` and `poker/`. Status: **D1–D4 implemented on branch `tank/v6-low-hp-discipline`, PR #24 into `dev` (never posted). D5 added 2026-10-15 from the overnight export. The shipping v6 is D1–D5 on PR #26** (§6). Not on `main`. Not posted to agx.cool by these branches, so it has no agx version yet. Live gates are judged only after at least 8 live matches.

- **Base:** tank v5 runscript at `a8f39f54` (blob `847ca076`, last code change `4d48862`, "tank: reuse route buffers across calls"). That file is agx version **5**, code_hash `20c1914c63ea`. `dev` (`418d984`) and `cursor/tank-v6-feedback-tip-e377` (`92abf7c`) both still have the cloak H1.0.z script (blob `8d1a8b96`, last touched `8049eb6`). Those two are older. Doc v6 is the v5 file plus D1–D4.
- **Decisions are locked** by the Tank Game Expert from the two trace analyses. This plan does not reopen them.
- **Sources:**
  - `docs/tank/analysis/2026-10-14_v6_and_top_players.md` on PR #21, branch `docs/tank-v7-leads-analysis`. Filename kept. It analyses the first three tank-v5 jobs (agx version 5), Anoxia D n=19, and the 0/7 collector check.
  - `docs/tank/analysis/2026-10-14_penumbra.md` on PR #22, branch `docs/tank-penumbra-analysis`. Tank v5 n=14, Penumbra n=16, Anoxia D n=19 in the same table. Net-hp correction of the earlier damage figures.

## 1. Evidence used for the lock

### 1.1 Tank v5 (agx version 5), n=14 (PR #22 table)

Created at or after 11:50 UTC. The 11:45 job `6b1a5ec3-d280-48d9-9333-26638aa5354f` is excluded there as version-ambiguous.

| job | created | place |
| --- | --- | --- |
| `7a873244-d5c5-44cc-8274-27ce7334c137` | 11:50 | 1 |
| `0fb4a326-a14e-443e-a250-7975a4b1c5fb` | 11:55 | 1 |
| `5763ebf1-4f56-43c0-b438-3e9057a0ca9d` | 12:00 | 1 |
| `94c97f5c-0211-46c3-bfeb-f131ec37f996` | 12:05 | 1 |
| `f176c9ce-73d6-4f11-b2ff-6ef78d4882c2` | 12:10 | 1 |
| `1cc796fd-47e7-4030-9865-c2caef318273` | 12:15 | 1 |
| `8300a62a-cb7b-4599-a938-743e0ccf1d82` | 12:20 | 2 |
| `c20f9b1b-7400-4759-9b8a-4479f2603013` | 12:25 | 2 |
| `5665bd1b-5795-4c86-a372-9433fcf54e3e` | 12:30 | 1 |
| `9e876efa-86d7-42c7-8e22-a9e8a8e9e207` | 12:35 | 1 |
| `3331114b-c887-4f1a-9cc1-dc5e67ce0172` | 12:40 | 1 |
| `8aa593db-51d9-4f57-ad1a-6717f38ccf9f` | 12:45 | 1 |
| `0c7e2535-2f8f-445e-a1d2-93e61cdda7d9` | 12:50 | 1 |
| `a1113fde-b650-4068-8836-bcc574a181eb` | 12:55 | 2 |

Per-match averages: **11/14 wins**, score **31.1**, stars **9.5**, kills **3.6**, deaths **2.43** (early 1.43), time at hp ≤ 1 **27%** of alive ticks and **82%** of that time at Chebyshev ≤ 3 of center, repair pickups **0.7**, idle on open ground **24%** of time, center ≤ 3 **79%**, exposed **33%**.

### 1.2 Comparators

| | Penumbra n=16 | Anoxia D n=19 | tank v5 n=14 |
| --- | ---: | ---: | ---: |
| score | 23.0 | 30.4 | 31.1 |
| stars | 5.0 | 9.2 | 9.5 |
| deaths | 1.56 | 2.00 | 2.43 |
| time at hp ≤ 1 / of that at center | 13% / 52% | 20% / 67% | 27% / 82% |
| repair pickups | 1.4 | 1.4 | 0.7 |
| exposed | 23% | 27% | 33% |
| idle on open | 41% | 29% | 24% |

Penumbra job ids are the 16 rows in the PR #22 doc (target match `a1113fde-b650-4068-8836-bcc574a181eb` through `3e520c98-18f2-4121-b4f5-5a24c262a1ee`). Anoxia D n=19 is the aggregate in both docs; replay ids are in PR #21 `docs/tank/analysis/data/ids.txt` (the 16 newest, plus Anoxia seats in the PLAN_v5 public set, including `b0837ff1-303b-4b67-8852-c5faf71a9aaa`).

Open-ground damage rate is from the smaller sample, not the n=14 table. PR #21, the first three tank-v5 matches (2,201 alive ticks; trace files `2026-10-14_v6_*`): damage while idle was **0.023 hp/tick on `.` vs 0.008 on grass**, about **3×**. That is the "~3× on open vs grass" figure. Do not treat it as an n=14 measurement.

### 1.3 Why the star loop stays

PR #21, loose contest test on the first three tank-v5 jobs (`0fb4a326`, `5763ebf1`, `7a873244`; files still named `2026-10-14_v6_*`): we **won 26 stars and lost 2 contested** (5763 star 3, a distance tie; 5763 star 84, we walked in at 1 hp and died at tick 381). On the n=14 set, favoured spawns were approached and won **94% / 94%** (n=98) and unfavoured **69% / 45%** (n=89). Penumbra's lower contest rate is why they score 23.0 against our 31.1. Same doc, counterfactual "shoot the collector": **7** rival pickups with us alive, **0 of 7** killed by anyone within 20 ticks. Five of the seven had 3 hp; both 2-hp collectors had shield up.

## 2. Decisions

The star-farm loop, the fire rule, the shield cast conditions, and the boost tag are the tank v5 code. D1–D4 are the only policy edits.

### D1 — Low-hp discipline

**Rule.** When `hp ≤ 1` and the shield is not up and not ready (`skillCd > 0`), do not path to or hold a star cell within Chebyshev 3 of center if any visible rival has a clear line (the existing line walk) to that cell, or a clear line to us from within 4 cells. Go to a repair pickup if the route field reaches it within 8 steps, otherwise the nearest covered cell within Chebyshev 5 of center, and wait there until `hp ≥ 2` or the shield is ready. Covered means grass, or a cell no visible rival has a clear line to. The live star cell itself is not a wait cell.

**Exception.** Take the star anyway when our route cost is at least 6 ticks (2 cells, at 3 ticks a cell) ahead of every visible rival's Chebyshev × 3 estimate, and no rival has a clear line onto the star.

Spawn-guarded rivals are ignored by these line checks, same as the v5 `lineOnto`.

**Why.** Tank v5 spends 27% of alive time at hp ≤ 1 and 82% of that slice at the center (n=14), against Penumbra 13% / 52% (n=16) and Anoxia D 20% / 67% (n=19). Deaths are 2.43 / match against 1.56 and 2.00. Repairs are 0.7 against 1.4 and 1.4. In `a1113fde` all three of our deaths were at 1 hp near a star (ticks 330, 645, 877), including a 1-hp star pickup at 309 killed at 330 and another at 869 killed at 877. The exception keeps a star we are clearly first to when nobody can shoot the cell, so the 26-to-2 contest record is not thrown away on a free pickup.

### D2 — Shield-drop sidestep

**Rule.** When the shield is down (the tick it expires, and every later tick until it is up again) and a visible rival within 4 cells has a clear line to us, and we are not firing at that rival this tick, step to a passable neighbour that breaks the line. `stepOff` tries the current hull first, so a straight step wins over a turn. This runs after the star decision and before repair, ammo, cover, and the waiting cell. If the shield is ready, the v5 cast still happens instead of the step: a rival within 4 is inside the existing range-5 shield cast.

**Why.** Penumbra's edge in `a1113fde` was not better shielding (their cast and block rates are no better than ours across n=16 vs n=14). They shot through the gap. Our kills in that match landed on the first tick the shield was down (645, 8 ticks after the shield cast at 578 ran out; 877, 8 ticks after the 1-hp star at 869). Across n=14 we face 23.2 threats a match and 35% of them hit, against Penumbra's 18.3 and 32%.

### D3 — Waiting cell

**Rule.** When no star is live, the wait cell is the passable cell within Chebyshev 3 of center that minimizes, in order: number of visible rivals with a clear line, then grass over open ground, then the turn-weighted distance sum to the five star sites (route-field cost, 3 per cell and 1 per 90° turn, minimum over headings). An equal score keeps the cell we are already on. The 30-tick anti-idle stays: at 30 ticks on one cell the hull must move (next-best cell, or one step). The v5 20-tick patrol between two fixed stage cells is not used, because D3 re-picks the cell from the live lines.

**Why.** Tank v5 is exposed 33% of the time (n=14) against Penumbra 23% (n=16) and Anoxia D 27% (n=19), and 24% of v5 time is idle on open ground (n=14). The n=3 idle-damage split is about 3× on `.` versus grass (0.023 vs 0.008 hp/tick). Ranking by open lines first puts the hull on a cell that is not a free shot; grass is only the tie-break inside the center ring. The star-site sum keeps the farm position when several cells are equally quiet.

### D4 — Repair priority

**Rule.** At `hp ≤ 2`, take a repair whose route costs at most 8 steps when there is no live star we are strictly nearest to. A route step is one straight cell in the route field (3 ticks), so the cap is 24 ticks; v5 was 6 steps / 18 ticks. Strictly nearest means our route cost is less than every visible rival's Chebyshev × 3. The star loop still runs first, including a star we are not nearest to, so this does not cut the contest rate. It stops a failed step toward a star we are winning from peeling off onto a kit, and it lengthens the fetch when we are not on such a star. D1's retreat uses the same 8-step repair even when we are nearest, because that star was refused.

**Why.** Repair pickups are 0.7 / match for tank v5 (n=14) against 1.4 for Penumbra (n=16) and 1.4 for Anoxia D (n=19). In `a1113fde` Penumbra left the center at 1 hp, took a repair at tick 299, and another repair plus ammo at 442 and 451, and came back at full hp. The radius change is the whole of D4; the nearest-star guard is the v5 plan sentence ("no live star nearer") made explicit so a kit cannot cancel a star we are first to.

### D5 — Low-hp covered cell with no live star (added 2026-10-15)

**Rule.** hp ≤ 1, the shield is down and on cooldown (the D1 `low` state), no star is live, at least one rival is in sight, and we have been on this cell under 30 ticks. Then hold a covered cell instead of the D3 waiting cell. The covered-cell test is the same one D1 uses: inside Chebyshev 5 of center, not the star cell, and either grass or a cell that no visible unguarded rival has a clear line to. If we are on one, `wait(2)`. Otherwise path to the nearest one within 90 route ticks. It runs after the D4 repair and the ammo crate, and before D3. A repair within 8 steps and any live star (the star loop and its 6-tick lead exception) still come first. With no rival in sight, once a star is live, or once the 30-tick idle limit is reached, D5 does nothing and D3 and the unstick run.

**Why.** Overnight export, 135 live version-5 matches (`OVERNIGHT_2026-10-15.md`). **265 / 297 deaths (89%) start at 1 hp.** **174** of them are at 1 hp inside Chebyshev 3 and *off* a star cell, against 36 on a star cell. Firsts spend **354** ticks at 1 hp and take **9.6** stars; fourths spend **588** ticks at 1 hp and take **2.4**. The rivals that remove our lives are center shield tanks (小刘鸭 17 kills in 16 matches, XDDCC 16 in 13, COMP7607 Classroom Demo 13 in 15, mean dC 1.5–3.2) and boost hulls (Nate 11 in 10, dC 1.6). D1 covers the 36 on-star deaths and D2 covers the shield gap. Without D5, a 1 hp hull with no live star still goes to the D3 ring cell, which is where those shield tanks sit. D1's covered-cell retreat only runs after a star has been refused.

## 3. What v6 does not change

- **Contest rate.** The star loop still paths to a live star, including one we are not strictly nearest to, unless D1 refuses it. Evidence: 26 stars won vs 2 contested losses (PR #21, n=3, loose test) and 9.5 stars / match against Penumbra's 5.0 (n=14 vs n=16), which is why our score is 31.1 against 23.0.
- **No hold-and-shoot-the-collector.** v5 does not camp to shoot the tank picking up a star, and v6 does not add it. PR #21: 0 of 7 collectors died within 20 ticks.
- **Grass is not a home.** v4's gate miss was a hull living in grass. D3's grass preference is the second key among cells that are already within Chebyshev 3 of center, after the line count. D1's covered cell can be grass, and only inside Chebyshev 5, and only while a threatened center star is being refused at 1 hp. Anoxia D, after a skip, ends on grass 9% of the time and holds center (PR #21). We do not move the home out to the grass ring.
- **Fire rule, shield cast list, boost tag.** Unchanged from v5, including the hit table, ammo floors, and the 0.40 cells/tick tag.
- **Safety.** `try/catch` in `onIdle` queues `wait(1)` and increments `caught`. 14-command cap. Hull turns only `left` / `right`, aim only 0..7. `go` is still refused by the route field onto solid, water, a rival cell, or a bomb. `loadout` only on `o.first` (kit, unchanged). Per-match state resets on `o.first` and when the tick goes backwards.

## 4. Live gates

Judge only after **≥ 8 live matches**. Do not tune on a smaller live sample.

| Gate | Bar | tank v5 reference (n=14 averages unless noted) |
| --- | --- | --- |
| Score | median ≥ 31 | 31.1 average |
| Deaths / match | ≤ 1.8 | 2.43 |
| Time at 1 hp | ≤ 18% of alive ticks | 27% |
| Stars | median ≥ 8 | 9.5 average |
| Faults | 0 | 0 in the traced matches |
| Fire | > 0 commands in every match | 40 shots / match average |

These bars are the live test of D1–D4. They are not a local-engine target. The local engine under-produces stars relative to live tank v5 and is documented in `PLAN_v5.md` §6 as unfit for a placement claim.

## 5. Local check (not a live result)

`node tank/sim/smoke.js` on the four v4 training logs from `a8f39f54` and the three tank-v5 training logs from PR #20 (filenames `2026-10-14_v6_*`): source 29,387 bytes, 1,837 calls, 0 invalid, 0 thrown, 0 caught, fire present, p99 1.489 ms. Eight-map mirror: 0 faults, longest idle 33, every seat fires. Runner, seed 31, 96 matches: 0 faults, longest idle ≤ 34, fire in every match. Against three copies of tank v5, v6's median time at 1 hp is 16.6% against v5's own mirror 26.1%, deaths 2.56 against 2.79, stars median 3 both, score median 15 against 14, place median 2 against 2.5 (31/96 wins against 21/96 in the v5 mirror). Against controller + rusher + ambusher, stars median 6 against 5 and score median 23 against 20; deaths stay about 2.6. Full table in `docs/tank/REPORT.md`. The death rate did not fall to the live 1.8 bar inside this engine.

## 6. D5 check and shipping build (2026-10-15, PR #26)

The shipping v6 is D1–D5 on branch `cursor/overnight-v7-v6-runscripts-3993` (PR #26 into `dev`). PR #24 (`8e3533c`) is the D1–D4 build, which was never posted. The next agx version for tank is v6 = D1–D5. The branch name is a git ref from before the renumbering and is not a version label.

Smoke (`node tank/sim/smoke.js tank/runscript.js docs/tank/traces/2026-10-15_overnight_*_training.jsonl`): **SMOKE PASSED**. 157 overnight traces, 29,407 replayed calls, invalid 0, thrown 0, caught 0, fire in 5,695 decisions, p99 about 1.6 ms, source 29,980 bytes. Mirror ×4: faults 0, longest idle 34, every seat fires (min 17 fire decisions), 87 stars in 8 matches.

Round robin, 96 matches per row, `node tank/sim/run.js`:

| Lobby | Seed | Build | Place mean | Wins | Stars mean | Deaths | Score mean | Idle max | Faults |
| --- | ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 3 × v5 star-farm | 31 | D1–D4 (PR #24) | 2.27 | 31 | 3.11 | 2.56 | 16.29 | 33 | 0 |
| 3 × v5 star-farm | 31 | **v6 D1–D5** | **2.15** | **36** | 3.22 | **2.44** | **17.78** | 34 | 0 |
| 3 × v5 star-farm | 47 | D1–D4 (PR #24) | 2.03 | 42 | 4.04 | 2.55 | 18.57 | 33 | 0 |
| 3 × v5 star-farm | 47 | **v6 D1–D5** | **1.95** | **49** | 3.90 | **2.34** | **19.17** | 34 | 0 |
| controller + rusher + ambusher | 31 | D1–D4 (PR #24) | 1.81 | 45 | 6.43 | 2.67 | 22.61 | 34 | 0 |
| controller + rusher + ambusher | 31 | v6 D1–D5 | 1.85 | 41 | 6.06 | 2.61 | 21.99 | 34 | 0 |
| controller + rusher + ambusher | 47 | D1–D4 (PR #24) | 1.68 | 47 | 7.02 | 2.58 | 23.97 | 34 | 0 |
| controller + rusher + ambusher | 47 | v6 D1–D5 | 1.65 | 48 | 6.43 | 2.57 | 22.90 | 34 | 0 |

The farmer lobby is the closer stand-in for the live table, which is mostly shield farmers in the ring. There D5 adds **+12 wins over 192 matches (73 → 85)** and **−0.17 deaths a match**. Against the scripted bots it is flat (92 → 89 wins, place mean 1.75 → 1.75). The cost is stars: about −0.5 a match against the bots and flat against the farmers (3.58 → 3.56), because a 1 hp hull waits slightly farther from the sites. The local engine under-produces stars against live (3–7 vs 9.5) and over-produces deaths (about 2.5 vs 1.94), so read the table as direction, not size.

**Risk.** Stars are the score ladder (firsts 9.6, fourths 2.4). If D5 sends us too far out, the next star goes to the ring tank.

**Live gates for the shipping v6 (after ≥ 8 live matches, against version 5's 135 overnight).** These replace the §4 bars for judging this build:

- Faults 0 and fire > 0 in every match (hard).
- Deaths mean ≤ 1.80 (version 5: 1.94).
- Deaths at 1 hp inside Chebyshev 3 off a star cell ≤ 50% of deaths (version 5: 174/297 = 59%).
- Ticks at 1 hp median ≤ 420 (version 5: 488).
- Stars median ≥ 6 (version 5: 6). If stars drop below 5 with deaths flat, drop D5 (back to PR #24's D1–D4).
- Place median ≤ 2 and win rate ≥ 40% (version 5: 2 and 54/135).
