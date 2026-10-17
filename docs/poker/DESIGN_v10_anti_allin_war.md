# DESIGN — poker-v10 training paradigm (anti all-in-war)

**Status:** Draft for PA land under `docs/poker/`. Train-cut design only — **do not tip / do not change runscript** from this note alone.  
**Audience:** Expert → PA. Tip held = continuous-v1 MAIN (v9 LIVE until soft-watch).  
**Date:** 2026-10-17 (Asia/Hong_Kong)

**Citation rule (Jacky standing docs):** every empirical claim below points at LEARN aggregates and/or a concrete `job_id` + `hand` + JSON path under the v8 consolidated export. No bare assertions. Jacky live pain without a settled job id is marked **pending** — not invented.

**Consolidated pointer:** repo `jacky-wong9273/agx-cool` · Draft PR **#45** · head SHA **`9385bd8`** · branch `cursor/consolidated-match-export-8ae9` · file `data/poker/version_8_98f0bbd2c6d1_consolidated.json` (87 matches, array index = match). Decision rows are `training[i]` with fields `observation.hand`, `action`, `applied_action` (type often `null` on decision lines; see metadata `type=metadata`).

---

## 1. Why (data + Jacky observation)

### 1.1 Trace corpus — MAIN tip v8 continuous, n=87

| Field | Value | Cite |
|--------|--------|------|
| LEARN title | **LEARN — MAIN tip v8 continuous (net1) — 87 jobs** | `docs/poker/LEARN_MAINv8_continuous_87jobs.md` |
| `code_hash` | `98f0bbd2c6d1e5953878260330da778a8d3e27dc8382431177e61b5d2a10f0c5` | LEARN header; metadata e.g. `…json[0].training[0].participants[0].source_hash` on job `a7e48f2d-1a62-45fc-914f-743bbea2a0c8` |
| Jobs | **87/87** succeeded; attribution via `source_hash` prefix `98f0bbd2*` | LEARN §Data sources; array length of consolidated file |
| Window | `created_at` `2026-10-16T11:00:00Z` → `2026-10-17T01:20:00Z` | LEARN; first job `a7e48f2d-…` @ `[0]`, last `9c800d8f-8f4d-4a21-8cd2-fa626115fc59` @ `[86]` |
| Decisions / hands | **29,689** our-seat decisions; **20,880** hands (240×87) | LEARN §Data sources |
| Mean mbb | **+107.3** (median +152; 48 +EV / 39 −EV) | LEARN §Score |
| Score extremes | min **−1895.208** job `0a2a7b60-25e8-4785-8e4b-7c03c8aaac74` `[13]`; max **+3261.125** job `6917f8aa-1419-409e-a072-c22924a923e3` `[36]` | `job.result.scores[seat]` in consolidated rows (matches LEARN min/max) |

Legal PASS: `fault=true` **0 / 29,689**; `applied_action.auto` **0** (LEARN §1).

### 1.2 WARN table — aggregates + concrete rows
| WARN | LEARN aggregate | Concrete row (job · hand · path) |
|------|-----------------|----------------------------------|
| **Hyper-stab** | When `toCall=0`: bet/raise **5,317** vs check-back **48** (~99%); postflop AF **54.0** (6,486/120) — LEARN §4 / §6 P0 | Job `a7e48f2d-1a62-45fc-914f-743bbea2a0c8` · **hand 26** · flop · `toCall=0` · pot 3104 · action `{type:raise,to:109}` (put-in/pot ≈ **0.035**) · KK on BTN · `data/poker/version_8_98f0bbd2c6d1_consolidated.json[0].training[39]` |
| **Check-back rare** (contrast) | 48 check-backs in full pool | Job `33fa60a6-6ed5-4510-b59e-156d851de683` · **hand 24** · flop · `{type:check}` · `…json[4].training[30]` |
| **Hot 3bet** | Our 3bet **23.9%** (716/2,991 faced opens) vs field **12.7%**; field 4bet-vs-3bet **17.6%** — LEARN §2 / §5 / §6 P1 | Job `a7e48f2d-…` · **hand 3** · PF · faced open `to=220` · we `{type:raise,to:388}` with Acko · `…json[0].training[3]` |
| **Postflop size-too-small** | Bet put-in/pot median **0.13**; **83.6%** of bets &lt;0.25p — LEARN §3 / §6 P0 | Same stab row: hand 26 · `to=109` into pot 3104 → **0.035p** · `…json[0].training[39]` |
| **Low call-down** | Facing bet: call **6.0%** / raise **58.4%** / fold **35.6%** — LEARN §4 / §6 P1 | **Raise instead of call:** job `a7e48f2d-…` · **hand 3** · flop · `toCall=314` · `{type:raise,to:646}` Acko · `…json[0].training[4]`. **Fold:** same job · **hand 56** · flop · `toCall=103` · `{type:fold}` Q3o · `…json[0].training[73]` |
| Allin *request* rate | **1.2%** (361/29,689) — LEARN §3; not a shove-bot by frequency | Job `a7e48f2d-…` · **hand 3** · turn · `{type:allin}` → applied `{type:call}` · `pf_raise_n=2` in hist · Acko · `…json[0].training[6]` |

### 1.3 Stack-off geometry under PF heat (v8 rows — anti-war target class)

Failure mode for v10 is **not** raw allin frequency; it is **continuing / escalating under multi-raise PF heat** with strong-but-vulnerable hands.

| Kind | job_id | hand | What happened | JSON path |
|------|--------|------|---------------|-----------|
| QQ escalate under heat | `cddc4f51-33eb-4129-9ee8-6d61fce29acd` | **19** | `pf_raise_n=2` → raise `to=1602`; then `pf_raise_n=4` → raise `to=9819`; then `pf_raise_n=6` → `{type:allin}` · cards QdQs | `…json[5].training[34]` · `[35]` · `[36]` |
| QQ 4bet-ish | `a7e48f2d-1a62-45fc-914f-743bbea2a0c8` | **38** | `pf_raise_n=2`, `toCall=680`, raise `to=1240` · QdQh | `…json[0].training[51]` |
| KQs continue under heat | `1c57dbd9-00da-4b23-9f7a-822919e4e136` | **210** | `pf_raise_n=2`, `toCall=318`, raise `to=916` · QdKd | `…json[9].training[350]` |
| AQo under heat (non-premium) | `a7e48f2d-…` | **4** | `pf_raise_n=2`, raise `to=515` · QdAc | `…json[0].training[8]` |

Premium-protect note: QQ rows above are **in-scope for escalate**; v10 heat bias must **keep** AA/KK/QQ dominance while cooling **dominated** continues (KQs-class / weaker) — see §3.

### 1.4 Jacky live pain (2026-10-17) — **pending job id**

**Jacky live observation pending job id** (no consolidated / training JSON attached to this DESIGN yet — **do not invent**):

- Mid-match **ahead**, then lose to **infinite re-raise → all-in**.
- Holding **strong-but-dominated** hands (**QQ / KQs** vs AA-class).
- Opponent pattern: **only re-raises**.
Closest *already-exported* analogue class: §1.3 QQ war sequence job `cddc4f51-…` hand **19** (not claimed to be the live match). When Jacky’s live job settles, append `job_id` + hand indexes + `data/poker/version_*_*.json[i].training[j]` here.

**Design target:** still **dominate / escalate with AA/KK/QQ**; do **not** war into all-in with dominated strength under `pf_raise_n≥2` — without match-standing features (§2).

### 1.5 MAIN v9 LIVE (context only — no invented stats)

Live tip: `code_hash` **`c85b255a1ced1048…`**, checkpoint **`net1_h4330000`**.  
Soft-watch / job ids: **pending** — no v9 consolidated traces cited. **Do not invent v9 job stats.**

---

## 2. What platform allows / forbids (no match-standing)

Cite: `/workspace/agx-research/rules_poker.md` **§观察合同** + **§结算** (platform text, not a match row).

| Fact | Rule text summary | Why it matters for citations |
|------|-------------------|------------------------------|
| Match length | **240** hands; six rotations × 40 | LEARN hands = 240×87; each job `result` covers one 240-hand block |
| Stack | **Reset 10,000 / hand**; no carry; no elimination | Obs shows `startingStack: 10000` on every decision (e.g. `…json[0].training[1].observation.startingStack`) |
| Score | Sum chip deltas → **`mbb/hand`** @ bb=100 | LEARN §Score formula; `job.result.scores[seat]` |
| Obs contract | Current public obs + own hole only | Decision `observation` fields in consolidated rows |
| **Forbidden in obs** | **No** cumulative net / score / rank; no prior-stage results; no entropy / task id / CPU / source hash / future cards / full genealogy | Confirmed absent from `observation` keys on cited rows (e.g. `…json[0].training[1].observation`) |

**Implication:** cannot add “match standing” / “chips ahead” / “rank so far” features. Anti-war = **train-only** reward clamp + heat bias (+ mild aux), **feat-bump = 0**, same continuous-v1 **120-d** tip schema.

---

## 3. What we change in train (1–4 + premium-protect)

**Locked cuts — Expert RISK-SIGN.** Train code / train config only. Tip artifact schema unchanged. (Policy lock — not a match row.)

| # | Cut | Intent (tied to data) |
|---|-----|------------------------|
| **1** | **Train-only reward clamp** | Bound extreme terminal chip-delta so one war hand does not dominate the gradient. Motivated by score range on v8 jobs (e.g. `0a2a7b60-…` **−1895.208** mbb vs `6917f8aa-…` **+3261.125** mbb) and stack-off sequences like `cddc4f51-…` hand **19**. **Reported / greedy mbb stays true (unclamped).** |
| **2** | **Heat bias** when `pf_raise_n ≥ 2` | Strength-gated cool on light / dominated continues under multi-raise PF heat (rows §1.3). **AA/KK/QQ still dominate and escalate.** |
| **3** | **Escalate PFSP** | Train vs re-raise→jam populations resembling Jacky pain class + v8 heat rows — not only fold-heavy pools (LEARN §5 pool FTO **68.4%**). |
| **4** | **Mild aux** | Light aux aligned with WARNs in §1.2 (call-down, size quality, hyper-stab) — do not replace true mbb. |

### Premium-protect (explicit)
- **AA / KK / QQ** remain preferred aggressors under heat (value escalate).
- Jacky domination risk (**QQ / KQs vs AA-class**) → **strength gate + heat**, not blanket fold-premium. QQ escalate rows (§1.3) stay legal/desired when ahead; KQs-class continues under `pf_raise_n≥2` (e.g. `1c57dbd9-…` hand **210**) are the primary cool target vs AA/KK/QQ.
- Thresholds live in **train config**, not tip JS.

### Non-negotiables

- **feat-bump: 0** — continuous-v1 **120-d**.
- **True mbb always** — clamp/aux = train reward only.
- **Tip held** — no tip/runscript change from this DESIGN alone.

---

## 4. What we do NOT change

| Hold | Reason / cite |
|------|----------------|
| **Tip schema** | continuous-v1, **120-d**; 4-way class + size μ/logσ |
| **Runscript / live tip** | MAIN v9 `c85b255a…` / `net1_h4330000` held; soft-watch job ids **pending** |
| **Legal / obs contract** | rules_poker §观察合同; v8 legal **0/29,689** faults (LEARN §1) |
| **Stack / match rules** | 10k reset, 240 hands, mbb/hand — rules_poker §结算 |
| **Legal PASS bar** | Hard gate; v8 baseline 0 faults / 0 auto |

---

## 5. Success metrics / counters to watch

After a v10 train cut + tip candidate soft-watch (**job ids TBD — do not invent**), compare to v8 baselines (LEARN + consolidated):

| Counter | Direction vs v8 | Baseline cite |
|---------|-----------------|---------------|
| **All-in-war / multi-raise stack-off** | ↓ dominated continues under `pf_raise_n≥2` (esp. non-AA/KK/QQ); track sequences like `cddc4f51-…` hand **19** shape | §1.3 rows |
| **Premium escalate** | AA/KK/QQ aggression under heat **held or ↑** | §1.3 QQ rows as positive controls |
| **3bet%** | Cool toward field **12.7%** from our **23.9%** | LEARN §2/§5; example `…json[0].training[3]` |
| **Facing-bet call%** | ↑ from **6.0%** | LEARN §4; contrast `…json[0].training[4]` (raise) |
| **Check-back when `toCall=0`** | ↑ from ~**0.9%** (48/5,365) | LEARN §4; rare check `…json[4].training[30]` |
| **Postflop bet put-in/pot** | Median ↑ from **0.13**; &lt;0.25p share ↓ from **83.6%** | LEARN §3; tiny stab `…json[0].training[39]` |
| **Legal** | Stay **0** faults / **0** auto | LEARN §1 |
| **True mbb/hand** | Unclamped; do not gate on single red jobs (39/87 −EV despite +107 mean) | LEARN §Score; extremes §1.1 |

Attach new job ids + hand paths in the follow-up LEARN once traces land. Jacky live: replace **pending job id** when export exists.

---

## 6. Sources (paths, SHAs, LEARN title)
| Source | Path / id |
|--------|-----------|
| LEARN (full) | `docs/poker/LEARN_MAINv8_continuous_87jobs.md` — **LEARN — MAIN tip v8 continuous (net1) — 87 jobs** |
| LEARN (PARTIAL stub) | `/workspace/learn_draft/LEARN_MAINv8_continuous_87jobs.PARTIAL.md` |
| v8 `code_hash` | `98f0bbd2c6d1e5953878260330da778a8d3e27dc8382431177e61b5d2a10f0c5` |
| Consolidated export | `data/poker/version_8_98f0bbd2c6d1_consolidated.json` · PR **#45** · SHA **`9385bd8`** · branch `cursor/consolidated-match-export-8ae9` |
| Example jobs cited | `a7e48f2d-1a62-45fc-914f-743bbea2a0c8` `[0]`; `33fa60a6-6ed5-4510-b59e-156d851de683` `[4]`; `cddc4f51-33eb-4129-9ee8-6d61fce29acd` `[5]`; `1c57dbd9-00da-4b23-9f7a-822919e4e136` `[9]`; score extremes `0a2a7b60-25e8-4785-8e4b-7c03c8aaac74` `[13]`, `6917f8aa-1419-409e-a072-c22924a923e3` `[36]`; window end `9c800d8f-8f4d-4a21-8cd2-fa626115fc59` `[86]` |
| Platform rules | `/workspace/agx-research/rules_poker.md` §观察合同 · §结算 |
| Jacky live pain | 2026-10-17 — **Jacky live observation pending job id** |
| Expert lock | RISK-SIGN: train-only reward clamp + heat bias `pf_raise_n≥2` strength-gated + escalate PFSP + mild aux; feat-bump 0; tip continuous-v1 120-d; true mbb always; tip held |
| MAIN v9 LIVE | `code_hash` `c85b255a1ced1048…`, `net1_h4330000` — soft-watch job ids **pending** |

---

*Draft only. PA lands under `docs/poker/` after Expert review. No tip / no runscript change from this file alone.*
