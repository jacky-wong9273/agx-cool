# Softwatch — TEST tip v3 mid-abort net1_h11985000 — fold-every-hand check

**When:** 2026-10-19 ~00:45 HKT (Asia/Hong_Kong)  
**Verdict:** **NORMAL** (not FOLD-EVERY-HAND; not TOO_TIGHT overall)  
**Question:** Does mid-abort v10 TEST tip teach fold-every-hand?  
**Answer:** **No.** Live TEST public replays show ~19.6% VPIP / ~16.3% PFR with frequent opens and some defense. AD greedy “all nets fold preflop” was a **self-play/rank artifact**, not live match behavior.

## Tip under test

| Field | Value |
| --- | --- |
| Account | `testing-jw2` (TEST) |
| Poker version | **3** (TEST tip path) |
| code_hash | `799ebfe66d317495881ebbad9913ed82741c9694e50700c5b775be631d1d1c3e` |
| Net | net1 mid-abort `net1_h11985000_cont` from `latest.pt` ~11.985M |
| Tip SHA / PR | `b86af91b` / [#79](https://github.com/jacky-wong9273/agx-cool/pull/79) |
| Named job | `44b5a9a1-1e09-4a8f-a658-52c0a5af29cb` |
| request_id | `6438ed3e-ade0-556c-a006-ab676a0e65f7` |
| MAIN | stays v9 `c85b255a…` — **not** mixed into this analysis |

## Data sources

### Found
| Source | Path / URL | Notes |
| --- | --- | --- |
| Public job detail | `GET https://agx.cool/api/v1/jobs/{id}` | status `succeeded`, faults 0 |
| Public replay | `GET …/jobs/{id}/replay.json` | `agx.public-replay.v1`; metrics from `streams.public_events` `act` rows |
| Prior tip re-smoke | `docs/poker/RESMOKE_TEST_v10_midabort_799ebfe6.md` | artifact PASS-with-soft |
| Consolidate | PR #81 `data/poker/version_3_799ebfe66d31_consolidated.json` sha256 `70d49c18…` | deep dig companion |

### Jobs (testing-jw2, after tip ~2026-10-18 16:09Z UTC)

| job_id | created_at (UTC) | seat | mbb/hand | rank | faults |
| --- | --- | ---: | ---: | ---: | ---: |
| `44b5a9a1-1e09-4a8f-a658-52c0a5af29cb` | 16:20:02 | 0 | −225.0 | 4 | 0 |
| `926f497e-7fbb-473f-8245-db459e0b3573` | 16:30:03 | 1 | −225.0 | 5 | 0 |
| `3a52fb81-c1d4-4b60-a0be-69b0abc94024` | 16:40:00 | 0 | −200.0 | 3 | 0 |

All 3 **hash-verified** via PR #81 `source_hash` `799ebfe6…`.

## Key metrics (OUR seat = testing-jw2)

### Named job (`44b5a9a1…`)

| Metric | Value |
| --- | --- |
| Hands | 240 |
| **VPIP** | **19.58%** (47/240) |
| **PFR** | **15.83%** (38/240) |
| Preflop fold-out | 74.58% (179/240) |
| Opens | **36** |
| Faced open → fold/call/raise | 70 / 4 / 2 of **76** (FTO **92.1%**) |
| Action mix | fold 191 · raise 38 · bet 8 · call 10 · check 15 · allin 0 |
| `auto=true` / faults | **0 / 0** |
| Score | −225 mbb/hand |

### Aggregate 3 jobs (n=720)

| Metric | Value |
| --- | --- |
| **VPIP** | **19.58%** (141/720) |
| **PFR** | **16.25%** (117/720) |
| Opens | **106** |
| Faced open → fold/call/raise | 239 / 19 / 11 of **269** (FTO **88.8%**) |
| Action mix | fold 595 · raise 118 · bet 31 · call 34 · check 54 · allin 3 |
| auto / faults | **0 / 0** |
| Mean mbb/hand | **−216.7** |

### vs MAIN softwatch v9

| | TEST tip | MAIN v9 |
| --- | --- | --- |
| VPIP | 19.6% | 17.2% |
| PFR | 16.3% | 16.8% |
| FTO | 88.8% | 81.9% |

## Sample hands (named job, seat 0)

Opens: hand 3 UTG AcQs raise 220; hand 8 HJ KsTd raise 220; hand 29 SB 88 raise 220; hand 36 BTN Ah7s raise 220; hand 176 BB KK 3bet 1200.

Face open: hand 4 BB fold; hand 102 BB call 220; hand 85 SB 3bet 463; hand 176 BB 3bet 1200.

## Verdict breakdown

| Label | Fits? |
| --- | --- |
| **FOLD-EVERY-HAND** | **No** |
| **TOO_TIGHT** | **No** (overall) |
| **NORMAL** | **Yes** |

**AD greedy rank (all PF folds):** self-play/rank noise; **contradicted by live TEST traces**.

## Bottom line

**NORMAL** — mid-abort TEST tip `799ebfe6` does **not** fold every hand. Losing EV (−217 mbb) is a separate softwatch concern (see deep note). Deep EV/size/opponent-read: `docs/poker/SOFTWATCH_TESTv3_799ebfe6_deep.md`.
