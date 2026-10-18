# Softwatch DEEP — TEST tip v3 mid-abort (`799ebfe6` / `net1_h11985000_cont`)

**When:** 2026-10-19 ~00:50 HKT (Asia/Hong_Kong)  
**Verdict (one line):** **KEEP TEST tip · HOLD MAIN v9 · full ~20M retrain STILL REQUIRED** (legal+freq PASS / not foldbot; EV −217 mbb catastrophic vs MAIN −52.7; mid-abort + export gap).  
**MAIN:** stays v9 `c85b255a…` — **not tipped / not changed**.

## Tip under test

| Field | Value |
| --- | --- |
| Account | `testing-jw2` (TEST) |
| Poker version | **3** |
| code_hash | `799ebfe66d317495881ebbad9913ed82741c9694e50700c5b775be631d1d1c3e` |
| Net | net1 mid-abort `net1_h11985000_cont` (~11.985M table-hands) |
| Tip SHA / PR | `b86af91b` / [#79](https://github.com/jacky-wong9273/agx-cool/pull/79) |
| Consolidate | PR **#81** → `train/poker-v10` @ `2f29cccd` · `data/poker/version_3_799ebfe66d31_consolidated.json` |
| Repo-cited sha256 | `70d49c18adef60e1d417021396c731694c4bbafc2c0607d97e441ca61ea0e6c1` |
| Local sha256 | **exact match** `70d49c18…` |
| Prior fold dig | `docs/poker/SOFTWATCH_TESTv3_799ebfe6_fold.md` (**NORMAL**) |
| MAIN baseline | `docs/poker/SOFTWATCH_MAINv9_14jobs.md` |

## Data sources

### Found

| Source | Path | Notes |
| --- | --- | --- |
| Consolidate (PR #81) | `data/poker/version_3_799ebfe66d31_consolidated.json` | `{job,training}` × **3**; sha256 match |
| Public replays | agx.cool public replay API | `agx.public-replay.v1` — **primary** for VPIP/size/bleed |
| Job detail | `GET /api/v1/jobs/{id}` | scores / faults |

### Seat attribution

All 3 jobs via `training` metadata `participants[].source_hash` prefix `799ebfe6`:

| # | job_id | seat | created_at (UTC) | mbb/hand | rank | faults |
|--:|--------|-----:|------------------|---------:|-----:|-------:|
| 0 | `44b5a9a1-1e09-4a8f-a658-52c0a5af29cb` | 0 | 2026-10-18T16:20:02Z | −225.0 | 4 | 0 |
| 1 | `926f497e-7fbb-473f-8245-db459e0b3573` | 1 | 2026-10-18T16:30:03Z | −225.0 | 5 | 0 |
| 2 | `3a52fb81-c1d4-4b60-a0be-69b0abc94024` | 0 | 2026-10-18T16:40:00Z | −200.0 | 3 | 0 |

Cite: `…json[i].training[0]` (metadata) `participants[seat].source_hash` = full `799ebfe6…`; `job.result.scores[seat]` / `faults[seat]`.

### Missing / caveats

| Item | Status |
| --- | --- |
| **Training decision export completeness** | **BROKEN / incomplete** — consolidate decisions are **fold+check only** (707 rows: 703 fold + 4 check). Replay shows 120 raise + 32 bet + 34 call. **Sizing soft-watch must use public replay**. Contrast MAIN v9 consolidate: 3848 decisions with full raise/call/allin mix. |
| Env `agx_cool_test_api_key` / fresh `training.jsonl` | Used PA-landed PR #81 file instead |

## Key metrics table (3 jobs + aggregate)

Primary frequency/size from **public replay**; scores/faults/hash from **consolidate**.

| Metric | `44b5a9a1` | `926f497e` | `3a52fb81` | **Agg (n=3)** | MAIN v9 (14 jobs) |
| --- | ---: | ---: | ---: | ---: | ---: |
| Hands | 240 | 240 | 240 | **720** | 3360 |
| Seat | 0 | 1 | 0 | — | attributed |
| **mbb/hand** | −225.0 | −225.0 | −200.0 | **−216.7** | **−52.7** |
| Rank | 4 | 5 | 3 | — | mean 2.50 |
| **faults[seat]** | 0 | 0 | 0 | **0** | 0×14 |
| **auto** | 0 | 0 | 0 | **0** | 0 |
| **VPIP** | 19.58% | 23.75% | 15.42% | **19.58%** (141/720) | **17.2%** |
| **PFR** | 15.83% | 21.67% | 11.25% | **16.25%** (117/720) | **16.8%** |
| Opens | 36 | 48 | 22 | **106** | 276 |
| Face-open F/C/R | — | — | — | **261/23/12** (FTO **88.2%**) | 81.9% F / 0.3% C / 17.7% 3bet |
| Mix F/R/B/C/X | — | — | — | **595/120/32/34/54** (+3 allin) | fold-heavy PF |
| Distinct open `to` | 3 | 4 | 16 | **19** (200–600) | 52 |
| Postflop bet put-in/pot median | 0.45 | 0.65 | 0.60 | **0.60** (n=31; **0%** <0.25p) | **0.11** WARN |

**Scores cite:** `data/poker/version_3_799ebfe66d31_consolidated.json[0|1|2].job.result.scores[seat]` (−225 / −225 / −200).

## Soft-watch gates

### 1. Legal / auto — **PASS**
`job.result.faults[our_seat]` **0×3**; `fault=true` on exported decisions **0/707**; `applied_action.auto` **0/707**; public `act.auto` **0**.

### 2. VPIP / PFR / foldbot — **PASS** (NORMAL)
VPIP 19.6% / PFR 16.3% in-band with MAIN 17.2/16.8; 106 opens / 720; face-open call 23 + 3bet 12; FTO 88.2% (soft WARN vs MAIN 81.9%, not FAIL). **Not foldbot.**

Open / 3bet cites (replay):
| job | hand | what |
| --- | ---: | --- |
| `44b5a9a1…` | 3 | open to 220 |
| `44b5a9a1…` | 176 | BB 3bet to 1200 |
| `44b5a9a1…` | 85 | SB 3bet to 463 |
| `44b5a9a1…` | 102 | BB call open 220 |

### 3. Continuous size — **PASS**; size-too-small — **PASS** (unlike MAIN WARN)
Preflop opens n=106: mean ~3.17bb, median ~2.90bb; 19 distinct `to` in {200…600}. Postflop bets n=31: median put-in/pot **0.60** vs MAIN **0.11**; **0%** <0.25p. **No size-too-small WARN.**

Cites: `3a52fb81` hand 82 river pot=650 bet to=390 → 0.60; `926f497e` hand 115 flop pot=1380 to=455 → 0.33; `44b5a9a1` hand 111 flop pot=650 to=813 → 1.25.

Our all-in flags rare (3/720): `926f497e` hand 172 flop jam; `3a52fb81` hand 62 PF jam; `3a52fb81` hand **222** river all-in war **−10000** chips.

### 4. Street mix (our seat, replay aggregate)
| Street | fold | raise | bet | call | check |
| --- | ---: | ---: | ---: | ---: | ---: |
| preflop | 574 | 118 | — | 28 | 3 |
| flop | 16 | 0 | 15 | 5 | 24 |
| turn | 4 | 1 | 12 | 1 | 14 |
| river | 1 | 1 | 5 | 0 | 13 |

Postflop check/bet capable (24 flop checks).

## Opponent-read

Pool excl. us vs open (n=1366): Fold **86.8%**, Call 7.1%, Raise/3bet **6.1%** (cooler than MAIN pool 13.6%). Our FTO 88.2% ≈ field. BB fold-to-steal (BTN/CO/SB): 43 instances. Opp river jams seen ×3.

## Pitfalls vs mid-abort half-train (next train cut)

| Pitfall | Evidence | Train implication |
| --- | --- | --- |
| **Catastrophic EV** | Mean **−216.7** mbb vs MAIN **−52.7** | Finish ~20M / re-export before MAIN tip |
| **All-in war bleed** | `3a52fb81` hand **222**: river stack-off **−10000** | Keep anti-allin-war heat (DESIGN_v10) |
| **Multi-street barrel → die** | `3a52fb81` hand 101 (−6629); `926f497e` 195/155/115 | Thin value / call-down calibration |
| **Overfold vs open (soft)** | FTO 88% vs MAIN 82%; BB steal-folds 43 | Watch if full train widens |
| **Overcall / float bleed** | hands 102/108/182 BB call then lose | Flatting weak BB |
| **PF jam noise** | `3a52fb81` hand 62 open jam | Monitor jam-open |
| **Training.jsonl export gap** | consolidate omits raise/bet/call/allin (186 voluntary missing) | Soft-watch must pair public replay; **flag for PA** |
| **Abs-logit soft WARN** | exporter `--check` exit 1, logit max-abs ~2.3e3 | Expected mid-abort; full train re-check |

**Not a pitfall:** MAIN-style postflop size-too-small — absent here.

## PASS / WARN / FAIL scorecard

| Gate | Verdict |
| --- | --- |
| Legal / auto | **PASS** |
| VPIP/PFR / foldbot | **PASS** |
| Continuous size | **PASS** |
| Size quality (postflop) | **PASS** |
| EV / MAIN-ready | **FAIL** for MAIN tip |
| Export completeness | **WARN** |
| Opponent-read | DONE |
| Retrain | **REQUIRED** |

## Verdict breakdown

| Action | Do? |
| --- | --- |
| **Keep TEST tip** (`799ebfe6` on testing-jw2) | **Yes** |
| **Hold MAIN v9** (`c85b255a`) | **Yes** |
| **Full ~20M retrain still required** | **Yes** |

*Soft-watch only. Frequency/sizing/bleed from public replays; attribution/scores/legal from PR #81 consolidate.*
