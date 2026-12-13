# Official MAIN v13 Trace Diagnosis (`2026-12-03_08hkt` – `2026-12-13_08hkt`)

- **Role:** Deterministic diagnosis and simulator curriculum evidence only. Live MAIN v13 runs `--mode argmax`, so its traces hold zero counterfactual action probabilities and are never used for actor gradient updates (`docs/tank/V10_FINETUNE_PARADIGM.md`).
- **Live MAIN version:** `v13`, export `code_hash` `3f7fbae51da52d6e656fa150958c026903a53893363adfe63b927062debc9f04` (`--loadout boost --mode argmax`).
- **Actor weights:** `582b829e8d58b86c909a178518059e4f24ff5ec42349c38181dfdaf8b4a9215a` (`trained_decisions = 2,000,194,298`).
- **Binary provenance verification:** `evidence/runs/finetune_official_2026-12-01_adv/weights/latest.bin` matches `582b829e8d58…` (`True`) and rebuilds `487,860`-byte export `3f7fbae51da5…` matching live `code_hash` (`True`).
- **Pooled v13 corpus:** **2,475 unique matches**, **1,192,557 decision rows** (`481.84` rows/match) across **9** daily windows (`117` `excluded/` v12 files skipped, `0` non-v13/duplicate rejects).
- **Pooled live standing:** Places `1st=550`, `2nd=715`, `3rd=607`, `4th=603`; **mean place `2.5103 ± 0.0219`** (`sd = 1.0872`, win rate `0.2222`, 4th-place rate `0.2436`). Termination: `1840` `time_limit`, `635` `last_standing`.

## 1. Per-Window v13 Corpus Accounting

| Window | v13 Matches | Decision Rows | Places (1 / 2 / 3 / 4) | Mean Place ± SE | `time_limit` / `last_standing` | Skipped `excluded/` | Rejects |
|---|---:|---:|---|---:|---|---:|---:|
| `2026-12-03_08hkt` | 171 | 83,145 | `37 / 48 / 45 / 41` | 2.5263 ± 0.0827 | `131 / 40` | 117 | 0 |
| `2026-12-04_08hkt` | 288 | 139,316 | `70 / 77 / 78 / 63` | 2.4653 ± 0.0639 | `215 / 73` | 0 | 0 |
| `2026-12-07_08hkt` | 288 | 138,226 | `56 / 94 / 65 / 73` | 2.5382 ± 0.0631 | `220 / 68` | 0 | 0 |
| `2026-12-08_08hkt` | 288 | 137,989 | `67 / 78 / 76 / 67` | 2.4965 ± 0.0641 | `208 / 80` | 0 | 0 |
| `2026-12-09_08hkt` | 288 | 138,575 | `65 / 78 / 63 / 82` | 2.5625 ± 0.0664 | `215 / 73` | 0 | 0 |
| `2026-12-10_08hkt` | 288 | 137,667 | `63 / 85 / 65 / 75` | 2.5278 ± 0.0649 | `204 / 84` | 0 | 0 |
| `2026-12-11_08hkt` | 288 | 137,883 | `67 / 87 / 68 / 66` | 2.4618 ± 0.0639 | `205 / 83` | 0 | 0 |
| `2026-12-12_08hkt` | 288 | 139,773 | `61 / 83 / 77 / 67` | 2.5208 ± 0.0630 | `220 / 68` | 0 | 0 |
| `2026-12-13_08hkt` | 288 | 139,983 | `64 / 85 / 70 / 69` | 2.5000 ± 0.0639 | `222 / 66` | 0 | 0 |

## 2. Where Places Are Lost: Survival vs. Life-Runout Elimination

Because a living v10 tank emits a single-tick command packet and is called every `DECISION_GAP = 2` ticks (`1, 3, 5, …`), any match ending with `last_lives == 1` and `outcome.steps - last_decision_tick > 2` is an unambiguous pre-end 3rd-death elimination:

| End-of-Match Regime | Matches (Share) | Places (1 / 2 / 3 / 4) | Mean Place ± SE | Share of All 4th Places |
|---|---:|---|---:|---:|
| Eliminated `> 40` ticks before end (`last_lives=1, gap>40`) | 666 (`26.91%`) | `9 / 63 / 195 / 399` | `3.4775 ± 0.0280` | `399 / 603` (`66.17%`) |
| Eliminated `3..40` ticks before end (`last_lives=1, 2<gap<=40`) | 77 (`3.11%`) | `5 / 18 / 29 / 25` | `2.9610 ± 0.1037` | `25 / 603` (`4.15%`) |
| Final-tick `last_standing` 1-life duel (`last_lives=1, gap<=2`) | 246 (`9.94%`) | `64 / 95 / 62 / 25` | `2.1951 ± 0.0600` | `25 / 603` (`4.15%`) |
| Confirmed survivor (`time_limit` alive/respawning or `last_standing` `lives>=2`) | 1486 (`60.04%`) | `472 / 539 / 321 / 154` | `2.1057 ± 0.0251` | `154 / 603` (`25.54%`) |
| **All Unambiguous Pre-End Eliminations (`gap > 2`)** | **743 (`30.02%`)** | **`14 / 81 / 224 / 424`** | **`3.4240 ± 0.0278`** | **`424 / 603` (`70.32%`)** |

- **3 Dec review heuristic check** (`not winner of last_standing, or (time_limit and last_lives<=1 and gap>40)`): `911` matches (`36.81%`), places `{'1': 4, '2': 190, '3': 276, '4': 441}`.

### 2.1 Early Losses of Lives & Table Elimination Order

- **First-half life-runout (`last_decision_tick <= 600`):** `54` matches (`2.18%`), **mean place `3.9259`** (`50/54` 4th place; `0` eliminations in `<= 300`).
- **Third-quarter life-runout (`601..900`):** `319` matches (`12.89%`), **mean place `3.5768`** (`212` fourth places).
- **Fourth-quarter pre-end life-runout (`901..1197`):** `370` matches (`14.95%`), **mean place `3.2189`**.
- **Elimination order among the 4 seats (pre-end eliminations):** First seat eliminated (`3` rivals still alive): **`414` matches, mean place `3.7246`** (`323` fourth places = `53.57%` of all 4th places); second out (`2` rivals alive): `326` matches, mean place `3.0521`; third out (`1` rival alive): `3` matches, mean place `2.3333`.
- **Early non-terminal life-loss cascade:**
  - **Life 1 lost by tick 150 / 200 / 300:** `201` (`mean 2.9104`) / `377` (`mean 2.8753`) / **`790` matches (`31.92%`)** with mean place **`2.8380` vs `2.3567` (`Δ = 0.4813` place, 4th-place rate `36.71%` vs `18.58%`)**.
  - **Life 2 lost by tick 400 / 600:** `152` (`mean 3.3158`, 4th-place `59.21%`) / **`548` matches (`22.14%`)** with mean place **`3.1259` vs `2.3352` (`Δ = 0.7907` place, 4th-place rate `48.54%`)**.
- **Point-lead throws:** Built a `>= 4`-pt lead over all 3 rivals in `809` matches yet placed 3rd/4th in `126` (`15.57%`, `71` pre-end eliminated); built a `>= 6`-pt lead in `545` matches yet placed 3rd/4th in `44` (`8.07%`, `27` pre-end eliminated).

## 3. Combat, Self-Damage, Live Loadout Mix, and Survivor Point-Race Failure Modes

1. **All-boost live field mismatch (`93.21%` boost rivals):** Out of `7,424 / 7,425` observed rival seat-instances (`131` distinct opponent accounts), **`6,920` (`93.21%`)** activate `boost` while only **`294` (`3.96%`)** activate `shield`. In **`2,014 / 2,475` (`81.37%`)** matches all 3 rivals run `boost` (4-boost melee), where v13 places **`2.5328`** (`30.59%` pre-end elimination), whereas when `>= 1` `shield` rival is present (`258` matches, `10.42%`) v13 places **`2.2907`** (`23.64%` elimination).
2. **1-HP attrition & multi-rival crossfire (`4,946` deaths = `4,203` non-terminal + `743` pre-end terminal):** **`4,650` (`94.02%`)** occur from `hp == 1` (`2` HP: `286`, `3` HP: `10`). **`1,999` (`40.42%`)** occur with `2+` visible rivals (`1` rival: `2,451`, `0` visible rivals / unseen trajectory: `496` = `10.03%`), and `253 / 2559` (`9.89%`) follow within `<= 100` ticks of a respawn. v13 spends `160,274` decisions (`13.44%`) at `1 HP` and fires on `12.40%` of them.
3. **Self-inflicted ricochet & bomb damage:** v13 takes **`1,064` self-hits** (`1,014` own ricocheted-shell 1-HP hits + `50` own-bomb 2-HP hits) across **`828` (`33.45%`)** matches (`mean_place = 2.5592` vs `2.4857` without self-hits), causing **`180` confirmed non-terminal self-kills** (`['died', -1]`) in `177` matches.
4. **Survivor point-race deficits:** Among `1,486` confirmed survivors, **`1,014` (`68.24%`)** lose 1st place (`1st`: `27.99` pts = `2.85` kills + `7.97` stars; `2nd`: `21.84` pts, deficit `7.18`; `3rd`: `16.85` pts, deficit `11.51`; `4th`: `12.14` pts, deficit `15.12`). In `124` `last_standing` matches where v13 was unambiguously sole survivor (`last_lives >= 2`), **`37` (`29.84%`)** still lost 1st place on points to an eliminated rival.
5. **Close-quarters tank-collision rejections:** `3,396` `['rejected', 'go', 'blocked_tank']` events (`0` illegal commands or cooldown rejections).

## 4. Concrete Match & Decision Citations

- **Early pre-end elimination:** `2026-12-03_08hkt` job `17075bde-b582-4ced-8470-f496179e399e` (line `201`, last decision tick `490` of `947` `last_standing`): eliminated at `9` pts with `3` rivals still alive → **place `4`**.
- **Early pre-end elimination:** `2026-12-04_08hkt` job `7087dd98-3155-441f-9f76-83fddd149637` (line `181`, last decision tick `447` of `1200` `time_limit`): eliminated at `4` pts with `3` rivals still alive → **place `4`**.
- **Early pre-end elimination:** `2026-12-04_08hkt` job `8aba6756-70e9-4d57-b8c1-62452aa8dd70` (line `168`, last decision tick `413` of `993` `last_standing`): eliminated at `7` pts with `3` rivals still alive → **place `4`**.
- **Point-lead throw via life run-out:** `2026-12-03_08hkt` job `3b0cfd76-42e6-445d-a722-38bc866526cc`: led `15` to `[6, 6, 4]` (`+9` pts) at line `75` tick `166`, later ran out of lives after line `400` tick `923` (`17` pts) → **place `4`**.
- **Point-lead throw via life run-out:** `2026-12-07_08hkt` job `451ec525-2ac6-48a1-8198-0b9f579209dd`: led `16` to `[8, 4, 8]` (`+8` pts) at line `176` tick `365`, later ran out of lives after line `448` tick `1001` (`16` pts) → **place `4`**.
- **Point-lead throw via life run-out:** `2026-12-08_08hkt` job `5af03dcb-cafd-498c-85de-f66990b19505`: led `13` to `[4, 6, 6]` (`+7` pts) at line `65` tick `133`, later ran out of lives after line `474` tick `1050` (`17` pts) → **place `4`**.
- **Confirmed self-kill (`['died', -1]`):** `2026-12-03_08hkt` job `0ea1ea80-c57b-4c13-97a3-c08207cd29eb` (event logged at line `231` tick `561`, after decision tick `530`, `own_ricochet_shell`, match place `1`).
- **Confirmed self-kill (`['died', -1]`):** `2026-12-03_08hkt` job `2b16f4cd-01a6-4b23-9d24-d85cbb9eee84` (event logged at line `134` tick `329`, after decision tick `298`, `own_bomb`, match place `1`).
- **Confirmed self-kill (`['died', -1]`):** `2026-12-03_08hkt` job `40a75a2a-8dfc-4949-a0c3-101400046a7d` (event logged at line `333` tick `785`, after decision tick `753`, `own_ricochet_shell`, match place `2`).
- **Sole-survivor `last_standing` point loss:** `2026-12-03_08hkt` job `a2b0ee2a-8974-4619-8a66-15a0c3203798` (line `406`, tick `878`/`879`): survived with `2` lives and `22` pts, out-scored by eliminated rival at `31` pts → **place `2`**.
- **Sole-survivor `last_standing` point loss:** `2026-12-04_08hkt` job `44e0adcd-d2b1-421d-8a50-7626e235bfa7` (line `455`, tick `992`/`993`): survived with `2` lives and `15` pts, out-scored by eliminated rival at `27` pts → **place `3`**.
- **Sole-survivor `last_standing` point loss:** `2026-12-04_08hkt` job `710ee903-b012-4bb5-9567-be5ae5a397cd` (line `435`, tick `1005`/`1006`): survived with `2` lives and `10` pts, out-scored by eliminated rival at `27` pts → **place `4`**.
- **Passive `time_limit` survivor 4th place:** `2026-12-03_08hkt` job `1565bcc8-dbe9-45b0-81af-4e645ab6c484` (line `521`, tick `1200`): survived to time limit with `0` kills, `3` stars, `1` life (`8` pts vs leader `29` pts) → **place `4`**.
- **Passive `time_limit` survivor 4th place:** `2026-12-03_08hkt` job `1b588b6f-3fa8-4eb2-ac00-26d910e94f49` (line `540`, tick `1200`): survived to time limit with `2` kills, `2` stars, `1` life (`12` pts vs leader `23` pts) → **place `4`**.

## 5. Curriculum Translation for Simulator Continuation from v13

- **Measured:** 93.21% of seen live rival seats use boost and 81.37% of live matches are 4-boost tables (mean place 2.5328, 30.59% pre-end elimination) vs 2.2907 (23.64% elimination) when >=1 shield rival is present.
  - **Curriculum action:** Keep learner_loadouts at {boost: 1.0}; raise past_loadouts boost share from 0.60 to 0.88 ({boost: 0.88, shield: 0.06, pierce: 0.02, cloak: 0.02, repair: 0.02}); shift table shares to self 0.35, frozen 0.25, past 0.25, anchors 0.12, farm 0.03 (~78.4% 4-boost tables vs ~57.2% in config.continue_boost.json).
- **Measured:** Pre-end life-runout eliminations occur in 743/2475 matches (30.02%, mean place 3.424) and account for 424/603 (70.32%) of all 4th places; 94.02% of analyzed deaths occur from 1 HP, 40.42% with 2+ visible rivals, and 33.45% of matches include own-ricochet/bomb self-hits (1064 self-hits, 180 confirmed self-kills).
  - **Curriculum action:** Increase peer 4-boost v10 melee exposure (self 0.35 + frozen v13 0.25 + boost-heavy past 0.25 = 0.85) and upweight aggressive boost/pierce anchors (hunter 3.0, rusher 2.5, sniper 2.0 alongside sc45 3.0, sc51 3.0, sc35 2.0, sc1 2.0) to penalize early life loss, 1-HP over-extension, and close-wall ricochet self-damage.
- **Measured:** Among 1486 confirmed survivors, 1014 (68.24%) finish 2nd-4th on kill+star point deficits (27.99 pts at 1st vs 12.14 pts at 4th), including 37/124 (29.84%) last_standing sole-survivor matches lost on points to an eliminated rival.
  - **Curriculum action:** Higher peer boost-racer density (self/frozen/past 0.85) plus championship star-racer anchors (sc45/sc51/sc35/sc1) trains active star+kill tempo rather than passive survival.
