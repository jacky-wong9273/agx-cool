# Tank release candidate: sc35 for MAIN (gate locked before the TEST window is scored)

Machine-readable copy: `docs/tank/release/sc35_main_candidate.json`. Locked on branch `cursor/tank-eval-labels-sc39-986d`, parent main `ab08d077aed2adb23f84a861ad0aafbb99c41b4a`, before any TEST version 4 window was scored.

## Status

- **Live MAIN today:** sc1, tank version 8.
  - sha256 `ea180f6d482e90a1346285bf4a630a8d0fe6c829c3edc4c690f1fa00ab82f9bf`, 17,027 bytes.
  - `tank/runscript.js` on main.
- **Live TEST today:** sc35, tank version 4.
  - sha256 `1388f59bc67d266aab8b29d2035a4d1fb99443a371609e688efc6dfa829bdad5`, 18,023 bytes.
  - Receipt: `docs/tank/traces/sc35_confirm_2026-11-09/tip.json`.
- **Candidate for MAIN:** those same sc35 bytes, unchanged.
- **Version number:** this file does not claim a MAIN version. The number comes from the platform's confirm response.

## Why sc35 and not a new behaviour

sc35 is the smallest path backed by evidence. It is one `P` value, `ammoSteps` 999 → 16, on the live sc1 bytes, and it has passed a preregistered confirmatory test on an unused stream:
- Stream `73_000_000`, 1,600 seeds, lock commit `f793cc0a`.
- Place Δ −0.0065625, seed-clustered SE 0.0032670, UB −0.0011883.
- 0 faults.

The 65M exploration result (Δ −0.01875) was about three times larger. Shrinking from the reused stream to the fresh one is what the winner's-curse analysis predicted.

The confirmed effect is small: about 0.007 place per match offline. It is not a claim about live rating.

Any new structural shape measured on this branch, such as aimed-line, does not displace sc35. TEST already holds sc35 version 4 with a pending live window, and a new shape would need its own confirmatory stream and its own TEST slot. The aimed-line dig on this branch ended NO-GO at its preregistered screen, so no such shape is pending (`docs/tank/DIG_sc39_aimline.md`).

Offline is easier than live:
- Offline, sc1 averages place 1.476 and wins 65.1% (6,400 reference rows on 73M).
- Live, sc1 averages place 2.477 and wins 25.1% (856 unique MAIN jobs in `docs/tank/traces/*sc1_matches.jsonl`).

### Evidence that arrived after the lock

The aimed-line Stage 2a counters were run as sc35 vs sc1 on the exploration stream `74_000_000` (400 seeds). That run was not a preregistered sc35 test, but it is still evidence about sc35.

| Stream | Seeds | Δ (sc35 − sc1) | SE | 90% interval | Label |
|---|---|---|---|---|---|
| 73M, preregistered confirmatory | 1,600 | −0.0065625 | 0.0032670 | [−0.0119, −0.0012] | S+ |
| 74M, exploration by-product | 400 | +0.009375 | 0.0066356 | [−0.0015, +0.0203] | I |
| Pooled, inverse-variance (estimate only) | 2,000 | −0.0034530 | 0.0029310 | [−0.0083, +0.0014] | — |

**Per stream:**
- The streams disagree more than chance usually allows: z = 2.15, two-sided p = 0.03. This comparison was made after the fact.
- 74M by kind: ctrl +0.031, field +0.023, tier −0.020.
- 74M early-naked: 245 vs 247.

**Reading:**
- The decision rule was the 73M test, and it passed.
- As an effect-size estimate, sc35's offline gain is small and not robust across streams.
- Offline harm above +0.0014 place is excluded.

**What that means for MAIN:** sc35 is offered as a **low-risk minimal change**, not as a demonstrated improvement. Its benefit, if any, is far below what live play can resolve.

## The TEST → MAIN gate

The gate is locked here and must not be edited after a TEST version 4 window is scored.

| Gate | Rule | On failure |
|---|---|---|
| G0 provenance and faults | Every TEST job in the window has export sha256 `1388f59b…`, decision faults 0, outcome faults 0, export complete | BLOCK |
| G1 sample | n ≥ 50 TEST version 4 jobs since `2026-11-09T04:43:20.007861Z` | NOT YET; carry to the next cycle |
| G2 non-inferiority vs contemporaneous sc1 | One-sided 90% bootstrap LB of (sc1 MAIN block − sc35 TEST block) ≤ 0 on isolated seeds 7 **and** 11 | BLOCK if > 0 on both seeds |
| G3 Rule B on the TEST block | NOT (TEST point rating below refit v7 and LB(v7 − TEST) > 0 on seeds 7 and 11) | BLOCK |

**How it is scored.** The scoring is the 12hkt keep procedure: `tank.scripted.live.rate` arithmetic from `33e31710`, frozen board, 300 bootstraps, isolated two-block bootstrap.
- Ratings are higher-is-better rating points.
- Seeds 7 and 11 are bootstrap RNG seeds, not match seeds.

**What the gate can and cannot show.**
- It can only detect a gross live regression or a fault.
- At n = 48 the 12hkt keep's two-sided 90% interval for the fresh sc1 block was 2060..2650 around 2360. A pass therefore means "no regression detected", not "better".
- Early-naked counts, mean place, place-4 share, and stars are reported as information only.

## Release (PA only, after independent exact-tip review)

1. Confirm that G0–G3 passed in a scheduled cycle's keep JSON.
2. On main, run `cp tank/scripted/candidates/sc35.js tank/runscript.js`. Check `sha256sum tank/runscript.js` = `1388f59b…` and 18,023 bytes, then commit.
3. Run `AGX_COOL_API_KEY=<MAIN> ./scripts/submit.sh tank`. This returns 202 `admission_checking`. Poll to `passed`, then send the confirming POST. Record the version number exactly as returned.
4. `GET /me/competitions/<tank>/versions/<n>`: the source sha256 must equal `1388f59b…`. Store the receipt, then update `docs/tank/MODEL.md`.

sc35's first line still says "Offline dig candidate; not a MAIN tip." That comment is historical. The bytes stay identical so that MAIN equals the source TEST evaluated.

## Rollback

**Known-good bytes:** sc1, sha256 `ea180f6d…`. Restore with:

`git show ab08d077aed2adb23f84a861ad0aafbb99c41b4a:tank/runscript.js > tank/runscript.js`

**Triggers:**
- **Immediate, on any single job:** a MAIN export hash other than `1388f59b…`, a decision or outcome fault, or a fallback or timeout.
- **Rule B (unchanged):** fresh n ≥ 50, point rating below refit v7, and LB(v7 − fresh) > 0 on seeds 7 and 11.
- **Rule S (new, sc1 non-inferiority):** fresh sc35 MAIN window n ≥ 100, and LB(sc1 reference − fresh) > 0 on seeds 7 and 11.
  - The sc1 reference is the last 200 hash-verified sc1 version 8 MAIN jobs before the sc35 MAIN `created_at`.
  - Both blocks are rated on the same frozen board.

**Schedule:** immediate triggers are checked on every hash pass; Rules B and S at each 4-hourly cycle.

**Procedure:** submit the restored bytes through `scripts/submit.sh tank` and record the version the platform returns.
