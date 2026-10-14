# T30 → H1 learn note (2026-10-14)

Match: `22b9d6d5-69a6-4f9a-b683-28a7928e5660` · seat 2 · main tip `9459242` / code_hash `e963c3bb…`  
Trace: `docs/poker/traces/2026-10-14_22b9d6d5-69a6-4f9a-b683-28a7928e5660_training.jsonl`  
Score (PA): **legal faults 0/241**, **−363.542 mbb/hand**, rank 3/6

## Shove vs fold/check

| Returned | n | share |
| --- | ---: | ---: |
| fold | 195 | 80.9% |
| allin | 45 | 18.7% |
| check | 1 | 0.4% |
| call/bet/raise | 0 | 0% |

- **Preflop:** 44 allin / 195 fold / 1 check. **Postflop:** 1 allin (flop only); no turn/river decisions.
- `allin`∈`legal` on **all 241** steps; threshold replay vs draft script: **241/241 agree** (proxy behaved as coded).
- Engine applied returned `allin` as `raise`×32 + `call`×13 (45 applied≠returned) with **0 faults** — clamp/normalize, not a legal bug.
- Preflop shove samples include speculative hands (JTo, 87s, A4s, 98s…) — too wide for 100bb jams.

## Priority for first H1 (gate order)

### 1. Legal fixes — **none**
Keep T30 `safeLegal` / `allin` emit / empty-`legal` defense. No code change required for faults.

### 2. Threshold retune — **required before any H1→main**
T30’s `p > 0.30` → jam is **far too loose** at 100bb (bleeds ~363 mbb/hand). For H1-v1 on `dev`:
- **Preflop all-in band:** only premium (recommend QQ+/AK, or proxy `p ≥ ~0.55` after recalibration) — not medium broadway/sc.
- Medium hands must **not** jam: fold or (later) sized open/call — never 100bb spew.
- Recalibrate or replace score/20 so “30%” is not used as a jam line.

### 3. Street-aware probabilistic shove — **H1 core**
Replace hard split with:
- **Preflop:** tight jam band only; otherwise fold / small open (`to=clamp(300)`) / fold to raises unless premium.
- **Postflop:** prefer check/fold or value bet; all-in only with strong made (`p` high / category≥set+) or short SPR — hash-mix jam% inside that band only.
- Goal: actually reach flops so we get postflop traces (T30 almost never does).

### 4. Sizing / TAG charts — **later**
Defer wide TAG opens until jam bleed is fixed and we have postflop samples.

## H1 deploy gate
Do **not** ship H1 to `main` until: (a) legal stay 0 on a `dev` match, (b) mbb clearly better than T30’s −363 on comparable field, (c) MODEL/REPORT state why (this note) + what changed.
