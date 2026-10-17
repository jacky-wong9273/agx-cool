# LEARN — MAIN tip v8 continuous (net1) — 87 jobs

**Status:** Soft-watch complete. Legal PASS · VPIP PASS · continuous sizing PASS (with postflop size-too-small WARN).  
**Net:** MAIN v8 = continuous poker-v9nn **net1_h1440000** (2M train, +39.6 greedy).  
**code_hash:** `98f0bbd2c6d1e5953878260330da778a8d3e27dc8382431177e61b5d2a10f0c5` (prefix `98f0bbd2`)  
**Do not tip / do not change runscript** from this LEARN alone — report only.

## Data sources

| Field | Value |
|--------|--------|
| Repo | `jacky-wong9273/agx-cool` |
| File | `data/poker/version_8_98f0bbd2c6d1_consolidated.json` |
| Ref | Draft PR **#45**, SHA **`9385bd8`**, branch `cursor/consolidated-match-export-8ae9` |
| Jobs | **n=87** (PA-confirmed; all present) |
| `created_at` window | `2026-10-16T11:00:00Z` → `2026-10-17T01:20:00Z` (observed min/max inclusive) |
| Job status | **87/87 succeeded**; `error=null` on all |
| Seat attribution | `training[].participants[].source_hash` match code_hash / `98f0bbd2*` |
| Attribution failures | **none** (0 jobs failed to attribute our seat) |
| Export shape | `{job, training[]}`; training types: metadata / decision / outcome / export_complete |
| Hands | 20,880 total (240×87); decisions on our seat: **29,689** |

## Score (mbb/hand)

`result.scores[seat]` ≡ chip net / (hands × bb) × 1000 with bb=100 (verified vs aggregate chips).

| Metric | Value |
|--------|--------|
| Mean | **+107.3 mbb/hand** |
| Median | **+152.0 mbb/hand** |
| Stdev | 873.0 |
| Min / Max | −1895.2 / +3261.1 |
| Quartiles (p0/p25/p50/p75/p100) | −1895 / −470 / +152 / +551 / +3261 |
| Jobs +EV / −EV | **48 / 39** |
| Aggregate chips | +224,135 over 20,880 hands → **+107.3 mbb/hand** overall |
| Rank (0=1st) mean / median | 2.25 / 2 |
| 1st% / top-3% | 26.4% / 56.3% |

Crushing sample EV with high variance (typical short 240-hand blocks).

## 1. Legal sanity — **PASS**

| Check | Result |
|--------|--------|
| `fault=true` on decisions | **0 / 29,689** |
| `result.faults[our_seat]` | all 0 across jobs |
| `applied_action.auto` (passive fallback) | **0** |
| Illegal / throw spikes | **none observed** |
| Action↔applied mismatches | 361 — **all** are requested `allin` mapped to legal `raise` (152) or `call` (209); not faults |

**Requested action mix:** fold 15,905 · raise 10,149 · call 3,061 · allin 361 · check 213  
**Applied mix:** fold 15,905 · raise 10,301 · call 3,270 · check 213 (allins absorbed).

## 2. VPIP / PFR / AF-ish — **PASS** (VPIP/PFR); AF pathological

Hands with ≥1 preflop decision: **20,508**.

| Metric | Rate | Notes |
|--------|------|--------|
| **VPIP** | **26.6%** (5,455/20,508) | Sane 6-max |
| **PFR** | **15.4%** (3,161/20,508) | Sane; VPIP−PFR ≈ 11pp cold-call/limp-call band |
| Postflop AF (bet\|raise / call) | **54.0** (6,486 / 120) | **Not meaningful as “good aggression”** — almost never calls |

### VPIP / PFR by position

| Pos | VPIP | PFR | n hands |
|-----|------|-----|---------|
| UTG | 10.4% | 8.5% | 3,480 |
| HJ | 14.2% | 11.0% | 3,480 |
| CO | 22.2% | 13.9% | 3,480 |
| BTN | 33.6% | 16.1% | 3,480 |
| SB | 48.4% | 28.9% | 3,480 |
| BB | 31.3% | 13.9% | 3,108 |

Position structure looks intentional (tight early, widen BTN/SB).

### Our response vs open (from hand `actions` histories)

| Response | n | % of 2,991 faced opens |
|----------|---|------------------------|
| Fold | 2,067 | **69.1%** |
| Call | 566 | **18.9%** |
| 3bet | 716 | **23.9%** |

3bet% is high vs this pool (field 3bet ≈ 12.7% — see opponent-read).

## 3. Raise-size mix — **PASS continuous alive**; WARN small postflop

Continuous sizing is **clearly alive** (not min/jam only):

| Signal | Value |
|--------|--------|
| Sized raises (applied raise with `to`) | **10,301** |
| Distinct `raise_to` values | **1,757** |
| Near minRaiseTo | 1,880 (18.3%) |
| Interior (min, max) | **8,340 (81.0%)** |
| Jam / maxRaiseTo | 81 (0.8%) |
| put-in / pot (all raises) mean / median | 0.56 / 0.40 |
| put-in / pot p10 / p90 | 0.08 / 1.37 |
| Fraction along [minRaiseTo, maxRaiseTo] median | ~0.001 (biased small, but continuous) |

### Preflop opens (first raise, our seat)

| | |
|--|--|
| n | 1,688 |
| open_to / bb | mean **2.09**, median **2.07**, p10–p90 **2.01–2.19** |
| Distinct `to` | 33 (range 200–244 chips @ bb=100) |
| Bucket | **100% in 2.0–2.5bb** |

Continuous micro-variation around ~2.05–2.1bb opens — alive, but **narrow band** (not exploring 2.5–3.5bb opens).

### Preflop 3bets

| | |
|--|--|
| n | 1,373 |
| 3bet_to / bb | mean **5.72**, median **5.11**, p10–p90 **3.48–9.36** |

Reasonable continuous 3bet continuum.

### Postflop bets (toCall=0)

| | |
|--|--|
| n | 5,317 |
| bet_to / bb | mean 1.43, **median 1.05** |
| put-in / pot | mean 0.17, **median 0.13** |
| Buckets | **&lt;0.25p: 4,443 (83.6%)**; 0.25–0.4p: 325; 0.4–0.6p: 529; ≥0.6p: 20 |

→ **Size-too-small** is the dominant postflop bet pattern (min-ish stabs).

### Postflop raises (toCall&gt;0)

n=1,169; raise_to/bb mean 22.8 / median 9.4 (wide, includes jams).

### Requested all-in

361 / 29,689 = **1.2%** of decisions (PF 155 · flop 77 · turn 59 · river 70). Not over-shove by frequency.

## 4. Street mix (requested → applied)

### Preflop (n=22,323 decisions)

| Action | Requested | Applied |
|--------|-----------|---------|
| fold | 68.1% | 68.1% |
| raise | 16.8% | 17.1% |
| call | 13.7% | 14.1% |
| check | 0.7% | 0.7% |
| allin | 0.7% | (→ raise/call) |

### Flop / turn / river (requested)

| Street | n | fold | raise | call | check | allin |
|--------|---|------|-------|------|-------|-------|
| flop | 4,047 | 11.3% | 85.8% | 0.2% | 0.8% | 1.9% |
| turn | 1,901 | 9.6% | 86.6% | 0.1% | 0.7% | 3.1% |
| river | 1,418 | 5.2% | 89.5% | 0.2% | 0.1% | 4.9% |

### Postflop facing a bet (toCall&gt;0, applied)

| fold | call | raise |
|------|------|-------|
| **35.6%** | **6.0%** | **58.4%** |

When checked to: bet/raise **5,317** vs check-back **48** → **~99% bet frequency** when given option.

## 5. Opponent-read (required — informs v9/v10)

Mined from deduped per-hand `observation.actions` across 20,508 hands. **89** unique opponent display names. Pool aggregates exclude our seat.

### Pool vs open

| Response | n | % of 15,007 faced opens |
|----------|---|-------------------------|
| Fold-to-open | 10,259 | **68.4%** |
| Call | 2,836 | **18.9%** |
| 3bet | 1,912 | **12.7%** |

Field open_to/bb (all openers): mean 3.34 / median **2.5** (we open smaller ~2.07).  
Field 3bet_to/bb: mean 10.4 / median **6.75**.

### Pool vs 3bet

Among fold+call+4bet responses (n=2,501): **fold 59.0% · call 23.4% · 4bet 17.6%**.  
Notable: 4bet rate is **high** in this field — light 3bets get punished.

### High-frequency opponents (≥200 faced opens) — tendencies

| Opponent | faced | FTO | call | 3bet |
|----------|------:|----:|-----:|-----:|
| Anoxia D | 406 | 73.2% | 11.3% | 15.5% |
| dshnb | 392 | 64.5% | 19.1% | 16.3% |
| Huang Haocong | 383 | 72.8% | 17.0% | 10.2% |
| Wade Gentry I | 375 | 65.3% | 16.3% | **18.4%** |
| liuhe | 351 | 67.8% | 22.2% | 10.0% |
| 銅鑼灣德州王 | 321 | 67.6% | 16.8% | 15.6% |
| Yuchen CAO | 316 | 68.4% | 16.8% | 14.9% |
| XIONGHAHA | 312 | 72.4% | 19.2% | 8.3% |
| 重生之KENNY | 311 | 65.6% | 19.9% | 14.5% |
| xixi | 311 | 72.7% | 21.5% | **5.8%** |
| **zq g** | 310 | **55.8%** | 24.2% | **20.0%** |
| 開司AI #賭博默示錄 | 299 | 74.2% | 18.4% | 7.4% |
| hyz | 295 | 66.8% | 18.0% | 15.3% |
| **zijian chen** | 294 | 57.8% | 17.7% | **24.5%** |
| Kenny && DSH | 290 | 69.7% | 21.0% | 9.3% |

**Cut implications (v9/v10):**

1. **Steal EV is real** — pool FTO ≈ 68%; our ~2.1bb opens + BTN/SB wideners are well-matched. Do not tighten steals blindly.
2. **Respect 3bettors** — `zijian chen` (~24.5% 3bet), `zq g` (~20%), `Wade Gentry I` (~18%) ; our own 3bet% (23.9%) is above pool average — expect more 4bet heat (field 4bet ≈ 18% vs 3bet).
3. **Passive/stations exist** — `xixi`, `開司AI`, `XIONGHAHA` low 3bet + decent call% → value thinner, bluff 3bet less vs them.
4. **Field opens larger than us** (median 2.5bb vs our 2.07) — our tiny open may under-deny equity / under-build pots IP; consider allowing slightly larger open continuum in next cut.
5. **No jam-tagged 3bets** in high-freq table (`jam3b` column 0% via `type==allin` on 3bet) — all-in 3bets are rare in this sample; stack-off pressure more often comes as large `raise_to` / later 4bets.

## 6. Pitfalls (bleeding / broken)

| Priority | Pitfall | Evidence |
|----------|---------|----------|
| **P0** | **Postflop bet size too small** | Median put-in/pot **0.13**; 83.6% of bets &lt;0.25 pot. Continuous but hugging min. Bleeds value & fails to charge draws. |
| **P0** | **Never check-back / hyper stab** | 5,317 bets vs **48** checks when toCall=0 (~99% bet). Over-bluff/over-stab lines; AF 54 is a symptom. |
| **P1** | **Almost never call down** | Facing bet: call **6%** vs raise 58% / fold 36%. Missing thin showdown value; turn/river call rates &lt;0.3% of street decisions. |
| **P1** | **3bet too hot vs this pool** | Our 3bet 23.9% vs field 12.7%; field 4bets 17.6% of vs-3bet — light 3bets punished. |
| **P2** | **PF open band too narrow** | All opens 2.00–2.19bb essentially; continuous alive but not exploring larger opens the field uses (~2.5bb median). |
| **P2** | High score variance | 39/87 jobs −EV despite +107 mean — sample noise, not a bug; don't whipsaw tip on single red jobs. |
| OK | Illegal / auto / fault | Clean — no legal pitfall. |
| OK | Over-shove frequency | Allin request 1.2% — not a shove-bot. |

## PASS / MISS scorecard

| Gate | Verdict | One-liner |
|------|---------|-----------|
| Legal | **PASS** | 0 faults, 0 auto fallbacks, 29,689 decisions |
| VPIP/PFR | **PASS** | 26.6% / 15.4%, sane by position |
| Continuous size | **PASS** | 1,757 distinct sizes; 81% interior to [min,max] |
| Size *quality* | **WARN** | Postflop bets min-biased (median 0.13 pot) |
| Opponent-read | **DONE** | Pool FTO 68.4%, 3bet 12.7%, 4bet-vs-3bet 17.6%; named whales |

## Next-cut hints (non-prescriptive)

- Prioritize **postflop bet-size calibration** (target larger fractions of pot; reduce min-stab spam) over tip/runscript changes.
- Slightly **cool 3bet frequency** or widen 3bet size vs known heat (zijian chen, zq g).
- Allow **PF open continuum** to reach field-like ~2.3–2.7bb more often.
- Keep steal width — field folds enough.
- Retain legal/export pipeline as-is for v9/v10 LEARN loops.

## Jobs — seat attribution

**All 87 jobs attributed** via `source_hash` prefix `98f0bbd2`. Failed list: *(empty)*.

---

*Generated from consolidated JSON at SHA `9385bd8`. Analysis seat = training export seat matching MAIN v8 code_hash. No runscript/tip changes made.*
