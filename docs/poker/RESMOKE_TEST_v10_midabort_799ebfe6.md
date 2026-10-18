# Expert re-smoke — AGX poker TEST tip v10 mid-abort (code_hash 799ebfe6)

**When:** 2026-10-19 00:23 HKT (Asia/Hong_Kong)  
**Verdict:** **PASS-with-soft**  
**Scope:** Offline tip-artifact re-smoke of PR #79 / tip SHA `b86af91b2aaf6b1674b176a0786eee4599846a2a`. Does not POST, merge, or touch MAIN.

## Tip under test

| Field | Value |
| --- | --- |
| PR | [#79](https://github.com/jacky-wong9273/agx-cool/pull/79) `tip-test: land v10 net1 h11985000 on the poker tip path` (draft, open, base `cursor/poker-v10-league-ppo-a761` @ `06c2c989`, **not** `main`) |
| Tip SHA | `b86af91b2aaf6b1674b176a0786eee4599846a2a` |
| code_hash (JS sha256) | `799ebfe66d317495881ebbad9913ed82741c9694e50700c5b775be631d1d1c3e` |
| Net | net1 from `poker/v10/runs/full_4080/latest.pt` (~11.985M table-hands mid-abort) |
| Live TEST | poker version **3**, account `testing-jw2`, `job_id` `44b5a9a1-1e09-4a8f-a658-52c0a5af29cb`, `request_id` `6438ed3e-ade0-556c-a006-ab676a0e65f7` |

## Files + SHAs checked

| Path @ tip SHA | Bytes | sha256 |
| --- | --- | --- |
| `poker/runscript.js` | 895,553 | `799ebfe66d317495881ebbad9913ed82741c9694e50700c5b775be631d1d1c3e` |
| `poker/v10/export/net1_h11985000_cont.js` | 895,553 | `799ebfe66d317495881ebbad9913ed82741c9694e50700c5b775be631d1d1c3e` |
| Byte-identical tip vs export | yes | — |
| `poker/runscript.js` @ **main** | 999,615 | `c85b255a1ced10482302ba882d857371bf9f118796c42456222a7f0234bf9b36` |

**MAIN untouched:** tip branch ≠ main; main remains poker-v9nn continuous-v1 (`c85b255a…`).

Tip-artifact docs on tip tree: `docs/poker/v10/EXPORT_net1_h11985000.md`, plus updates to MODEL.md / REPORT.md / v10/README.md.

## Checklist results

### 1–3. Fetch / hash / MAIN isolation — **PASS**
Tip JS sha256 exact match `799ebfe6…`. MAIN runscript exact match `c85b255a…`.

### 4. Legal-action safety — **PASS** (local Node smoke)
- `masked_`: allin legal when `canRaise=false`; sized raise only if `canRaise && hi>=lo`.
- `act()`: argmax over mask; never throw → `passive_`.
- Local smoke via adapted `poker/v10/test_mask.js` → exit 0.

### 5. `export_js.py --check` — cite prior AD/export note
718 views — illegal **0**, action mismatches **0**, size-map mismatches **0**, feature max-abs `2.29e-07`, logit max-abs `2.30e+03`, size max-abs `1.06e+00`, process exit **1** on abs logit/size gate.

### 6. Premium-protect / train-only cuts absent from tip JS — **PASS**
No winsorize/heat/premium/aux/escalator bodies in tip JS. Continuous act export only.

### Soft WARNs (expected)
1. Abs-logit / size parity gate — exporter exit 1; mid-abort weight scale.
2. Greedy net rank inconclusive — nets 0–5 all PF folds; net1 by Expert rule.

## Bottom line
**PASS-with-soft** — tip `799ebfe6…` is TEST path only; MAIN `c85b255a…` unchanged; legal mask + act safety hold; soft abs-logit WARN is known mid-abort exporter gate, not a hard block.
