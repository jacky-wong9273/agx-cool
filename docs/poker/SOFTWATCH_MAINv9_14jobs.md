# SOFTWATCH — MAIN tip v9 continuous (net1_h4330000) — 14 jobs

**Status:** Soft-watch complete. Legal **PASS** · VPIP/PFR **PASS** (tight) · continuous sizing **PASS** (with postflop size-too-small **WARN**).  
**Net:** MAIN v9 = continuous poker-v9nn **net1_h4330000**.  
**code_hash:** `c85b255a1ced10482302ba882d857371bf9f118796c42456222a7f0234bf9b36` (prefix `c85b255a`)  
**Do not tip / do not change runscript** from this soft-watch alone — report only.

## Data sources

| Field | Value |
|--------|--------|
| Repo | `jacky-wong9273/agx-cool` |
| File | `data/poker/version_9_c85b255a1ced_consolidated.json` |
| Ref | PR **#62** merged into `dev` |
| Repo-cited file sha256 | `f3f71e5d1010f4b50b57baabb3ca0b103169f1d2c3662c201db9390c677dfbba` |
| Local file sha256 (this analysis) | `8564517ef6a5e925afbf9d56bdde4f21fa70c7b1c91b703e4734e086fdc9dd48` |
| Local path | `/workspace/learn_draft/version_9_c85b255a1ced_consolidated.json` |
| Jobs | **n=14** (all present) |
| `created_at` window | `2026-10-17T02:20:02Z` → `2026-10-17T04:30:00Z` (observed min/max; UTC) |
| Job status | **14/14 succeeded**; `error=null` on all |
| Seat attribution | `training[].participants[].source_hash` match code_hash / `c85b255a*` |
| Attribution failures | **none** (0 jobs failed to attribute our seat) |
| Export shape | `{job, training[]}`; training types: metadata / (untyped decision) / outcome / export_complete |
| Hands | 3,360 total (240×14); decisions on our seat: **3,848** |

> Note: local sha256 ≠ repo-cited sha256 (possible re-serialize / download delta). Metrics below are from the **local** file only.

## Score (mbb/hand)

`result.scores[seat]` ≡ chip net / (hands × bb) × 1000 with bb=100 (same definition as v8 LEARN).

| Metric | Value |
|--------|--------|
| Mean | **-52.7 mbb/hand** |
| Median | **-14.8 mbb/hand** |
| Stdev | 595.2 |
| Min / Max | -1170.7 / +985.0 |
| Quartiles (p0/p25/p50/p75/p100) | -1171 / -333 / -18 / +296 / +985 |
| Jobs +EV / −EV | **6 / 8** |
| Aggregate chips | -17,705 over 3,360 hands → **-52.7 mbb/hand** overall |
| Rank (0=1st) mean / median | 2.50 / 3 |
| 1st% / top-3% | 21.4% / 42.9% |

Small-n losing sample (14×240). High variance; do not whipsaw tip on red jobs alone.

### Per-job scores
| # | job_id | seat | mbb/hand | rank | faults | created_at (UTC) |
|--:|--------|-----:|---------:|-----:|-------:|------------------|
| 0 | `e43044da-8042-4827-af29-00c677e6ae57` | 2 | -919.667 | 5 | 0 | 2026-10-17T02:20:02 |
| 1 | `bb6da103-9439-4d66-9266-4665202bf633` | 5 | +26.625 | 3 | 0 | 2026-10-17T02:30:00 |
| 2 | `1ae6420d-c22f-436b-b924-8d1bffe8d0af` | 5 | -98.375 | 3 | 0 | 2026-10-17T02:40:00 |
| 3 | `655dbbab-4338-4047-8d62-6b317cff3f07` | 4 | +682.167 | 0 | 0 | 2026-10-17T02:50:00 |
| 4 | `d279e4fd-1c78-4ca4-a494-4d200c16fe9d` | 5 | +985.042 | 0 | 0 | 2026-10-17T03:00:03 |
| 5 | `20643db1-7289-4f9d-8b83-78342d0fb434` | 3 | +199.250 | 1 | 0 | 2026-10-17T03:10:00 |
| 6 | `34b4fe83-6b76-458d-b373-425aef960a20` | 4 | -17.917 | 2 | 0 | 2026-10-17T03:20:00 |
| 7 | `5f1c0478-39f1-4ef2-864b-71f417233202` | 3 | -696.500 | 3 | 0 | 2026-10-17T03:30:03 |
| 8 | `72617161-2996-4ba5-b3bf-cd5cb7f3bcc2` | 2 | -1170.667 | 5 | 0 | 2026-10-17T03:40:03 |
| 9 | `23c99372-d248-41bf-9a15-db1ef74a21cf` | 2 | -333.042 | 5 | 0 | 2026-10-17T03:50:00 |
| 10 | `78827149-c313-4a6c-b9ed-ff11ea197596` | 0 | +295.583 | 2 | 0 | 2026-10-17T04:00:00 |
| 11 | `67b45d54-db84-4dda-98de-882c41a7a494` | 4 | -11.750 | 3 | 0 | 2026-10-17T04:10:00 |
| 12 | `8369bc9b-63b5-47ef-9484-deb78195a7db` | 3 | +482.333 | 0 | 0 | 2026-10-17T04:20:00 |
| 13 | `cbc84e81-5802-4fc2-8f25-aac7ba629383` | 4 | -160.792 | 3 | 0 | 2026-10-17T04:30:00 |

## Soft-watch gates

### 1. Legal sanity — **PASS**

| Check | Result |
|--------|--------|
| `fault=true` on decisions | **0 / 3,848** |
| `result.faults[our_seat]` | all 0 across 14 jobs |
| `applied_action.auto` (passive fallback) | **0** |
| Illegal / throw spikes | **none observed** |
| Action↔applied mismatches | 29 — **all** are requested `allin` mapped to legal `raise` (25) or `call` (4); not faults (same classification as v8) |
| Bad mismatches (non-allin) | **0** |

**Requested action mix:** fold 2,757 · raise 1,008 · call 48 · allin 29 · check 6  
**Applied mix:** fold 2,757 · raise 1,033 · call 52 · check 6 (allins absorbed).

### 2. VPIP / PFR — **PASS** (sane 6-max; tight vs v8)

Hands with ≥1 preflop decision: **3,291**.

| Metric | Rate | Notes |
|--------|------|--------|
| **VPIP** | **17.2%** (567/3,291) | Sane 6-max band; tighter than v8 (26.6%) |
| **PFR** | **16.8%** (553/3,291) | VPIP−PFR ≈ 0.4pp — almost pure raise-or-fold (almost no cold-call) |
| Postflop AF (bet\|raise / call) | **26.7** (401 / 15) | Not meaningful as “good aggression” — almost never calls (same pathology shape as v8) |

#### VPIP / PFR by position

| Pos | VPIP | PFR | n hands |
|-----|------|-----|---------|
| UTG | 6.1% | 6.1% | 560 |
| HJ | 9.1% | 8.4% | 560 |
| CO | 11.2% | 10.4% | 560 |
| BTN | 14.8% | 14.1% | 560 |
| SB | 31.2% | 31.1% | 560 |
| BB | 32.8% | 32.8% | 491 |

Position structure looks intentional (tight early, widen SB/BB via 3bet). BB VPIP≈PFR ⇒ fold-or-3bet when facing opens (confirmed below).

#### Our response vs open (from hand `actions` histories)

| Response | n | % of 1,484 faced opens |
|----------|---|-------------------------------------|
| Fold | 1,216 | **81.9%** |
| Call | 5 | **0.3%** |
| 3bet | 263 | **17.7%** |

Near-zero cold-call (5 calls). 3bet% of faced opens ≈ 17.7% (vs field ~13.6% below).

### 3. Continuous size — **PASS** continuous alive; **WARN** size-too-small postflop
Continuous sizing is **alive** (not min/jam only):

| Signal | Value |
|--------|--------|
| Sized raises (applied raise with `to`) | **1,033** |
| Distinct `raise_to` values | **361** |
| Near minRaiseTo (|to−min|≤1) | 411 (39.8%) |
| Interior (min, max) | **694 (67.2%)** |
| Jam / near maxRaiseTo | 25 (2.4%) |
| put-in / pot (all raises) mean / median | 1.28 / 0.79 |
| put-in / pot p10 / p90 | 0.09 / 1.50 |

#### Preflop opens (first raise, our seat)

| | |
|--|--|
| n | 276 |
| open_to / bb | mean **4.29**, median **2.04**, p10–p90 **2.00–2.56** |
| Distinct `to` | 52 (range 200–10000 chips @ bb=100) |
| Bucket | **85.9% in 2.0–2.5bb** (237/276) |

Median ~2.05bb open continuum (mean skewed by rare jam opens to 10000). Continuous micro-variation alive; band still narrow like v8.

#### Preflop 3bets

| | |
|--|--|
| n | 262 |
| 3bet_to / bb | mean **6.94**, median **4.26**, p10–p90 **3.41–8.96** |

Reasonable continuous 3bet continuum.

#### Postflop bets (toCall=0) — **WARN size-too-small**

| | |
|--|--|
| n | 332 |
| bet_to / bb | mean 1.92, **median 1.00** |
| put-in / pot | mean 0.14, **median 0.11** |
| Buckets | **<0.25p: 298 (89.8%)**; 0.25–0.4p: 22; 0.4–0.6p: 10; ≥0.6p: 2 |

→ **Size-too-small** is the dominant postflop bet pattern (median put-in/pot **0.11**, like v8’s 0.13). Flag as **WARN** (not FAIL): continuous is alive, but hugging min stabs.

**WARN cites (Jacky citation rule):**

1. Extreme small stab — job `20643db1-7289-4f9d-8b83-78342d0fb434`, hand 170, river: pot=20062, raise `to`=127 → put-in/pot=0.0063; cards ['As', '8d']; path `data/poker/version_9_c85b255a1ced_consolidated.json[5].training[183]`.
2. Extreme small stab — job `34b4fe83-6b76-458d-b373-425aef960a20`, hand 3, turn: pot=19698, raise `to`=178 → put-in/pot=0.0090; cards ['Tc', 'Th']; path `data/poker/version_9_c85b255a1ced_consolidated.json[6].training[7]`.
3. Near-median example — job `8369bc9b-63b5-47ef-9484-deb78195a7db`, hand 143, flop: pot=904, raise `to`=100 → put-in/pot=0.1106; cards ['Qh', 'Js']; path `data/poker/version_9_c85b255a1ced_consolidated.json[12].training[172]`.

#### Postflop raises (toCall>0)

n=69; raise_to/bb mean 27.2 / median 14.5 (wide, includes jams).

#### Requested all-in

29 / 3,848 = **0.8%** of decisions (PF 25 · flop 0 · turn 3 · river 1). Not over-shove by frequency.

## Street mix (requested)

### Preflop (n=3,413)

| Action | Requested |
|--------|-----------|
| fold | 80.3% |
| raise | 17.8% |
| call | 1.1% |
| check | 0.1% |
| allin | 0.7% |

### Flop / turn / river (requested)

| Street | n | fold | raise | call | check | allin |
|--------|---|------|-------|------|-------|-------|
| flop | 231 | 5.6% | 92.2% | 1.3% | 0.9% | 0.0% |
| turn | 112 | 0.9% | 92.0% | 3.6% | 0.9% | 2.7% |
| river | 92 | 2.2% | 91.3% | 5.4% | 0.0% | 1.1% |

### Postflop facing a bet (toCall>0, applied)

| fold | call | raise |
|------|------|-------|
| **16.0%** (16) | **15.0%** (15) | **69.0%** (69) |

When checked to: bet/raise **332** vs check-back **3** → **~99% bet frequency** when given option (same hyper-stab shape as v8; not a separate gate here).

## Opponent-read (light — soft-watch priority is gates)

Mined from per-hand preflop `observation.actions` (pool excludes our seat).

### Pool vs open

| Response | n | % of 1,945 faced opens |
|----------|---|--------------------------------------|
| Fold-to-open | 1,475 | **75.8%** |
| Call | 205 | **10.5%** |
| 3bet | 265 | **13.6%** |

Field FTO ≈ 76% supports steal EV; our fold-to-open is higher (82%) with almost no flatting.

## PASS / WARN / FAIL scorecard

| Gate | Verdict | Counts / one-liner |
|------|---------|---------------------|
| Legal | **PASS** | fault=0/3,848; faults[seat]=0×14; auto=0; mismatches=29 allin→raise/call only |
| VPIP/PFR | **PASS** | VPIP 17.2% / PFR 16.8%; sane 6-max; tight + raise-or-fold |
| Continuous size | **PASS** | 361 distinct `to`; 67% interior |
| Size *quality* | **WARN** | Postflop bets min-biased (median put-in/pot **0.11**; 90% <0.25p) — cites above |
| Opponent-read | light DONE | Pool FTO 75.8%, 3bet 13.6% |

## Jobs — seat attribution

**All 14 jobs attributed** via `source_hash` prefix `c85b255a`. Failed list: *(empty)*.

---

*Generated from local consolidated JSON. Analysis seat = training export seat matching MAIN v9 code_hash. Soft-watch only — tip stays MAIN v9. No runscript/tip changes made.*
