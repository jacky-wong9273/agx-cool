# PLAN v11 — Compare Plan A (expert hybrid) and Plan B (pure weight-space) (draft, 2026-11-05)

**Status:** draft for Jacky's review. Plan only. No code, no run, no tip, no runscript change, no MAIN flip.  
**MAIN v10 stays LIVE and untouched** (`poker/runscript.js` sha256 `9fb1d1cdee0b6443…`). The soft-watch ROLLBACK recommendation at n=1021 is a separate decision.  
**Plans:** [PLAN_v11_A_hybrid.md](PLAN_v11_A_hybrid.md) · [PLAN_v11_B_weightspace.md](PLAN_v11_B_weightspace.md) · summary JSON [traces/plan_v11_why_what.json](traces/plan_v11_why_what.json)

## 1. Recommendation

**Run Plan A, with the lock amendments in Plan A §3, as the v11 line.** Both plans start with the same harness. Build it first (H0) and run the four probes C0–C3 before any residual weight is written. Author the residual by pure WSP first. If three motifs in a row fail to move the decisive panel by +1 SE, ask for W3, the short supervised fit to v10.

**Run Plan B only as a capped probe on the same harness:** WB1 (preflop compile), WB2 (certificates), then G1. Stop Plan B if G1 fails, or if its G2 composite is below Plan A's at the same stage.

Why: neither plan is likely to beat v10 offline by authoring alone. Plan A at least cannot fold a premium or jam at high SPR, whatever the weights say, and it falls back to a known bot in every spot nobody authored. Plan B's upside is real (no anchor, an overbet size, high-SPR value jams), but it pays for that with a proof obligation on every edit and no fallback.

The P(success) numbers below are measured against v10. If Jacky rolls MAIN back to v9 first, the TEST bar moves down, and both plans' S3 rises.

## 2. Side by side

| Topic | Plan A — expert hybrid | Plan B — pure weight-space |
| --- | --- | --- |
| Policy | H1-v7′ prior (κ = 2) plus a clipped residual (\|Δ\| ≤ 4) | One MLP is the whole policy |
| Net | 49 → 64 → 64 → 6, **7,750** params | 64 → 80 → 32 → 7 with a skip, **8,583** params |
| Code outside the net | Legal, menu, premium floor, jam floor, teacher, fail-safe | Features, legal mask, class decode, fail-safe |
| Premium | Structural: `fold` removed (AA/KK every preflop decision, QQ/AK first decision) | Proved by certificate over input regions, re-run per edit |
| Jam | Structural: no `allin` above SPR_eff 3 | Certified off in two regions. Value jams allowed at any SPR |
| Sizes | Preflop 2.5×, 3×, pot-raise; postflop 1/3, 1/2, pot | Preflop 2.5×, 3×, 4×, 6×; postflop 1/3, 2/3, pot, 2× pot |
| Mixing | Deterministic `mix_unit` input | Same |
| Default in an unauthored spot | H1-v7′ | Whatever the weights say |
| Main risk | The teacher gap (about 800 mbb/hand below v10 live), and the menu and jam cost to v10-style play | Strategy authored from nothing; edit drift on certificates |
| Training | None. W3 is optional, CPU, cross-entropy, separate yes | None. B-D is reference only |
| Harness | H0 | H0 plus a certificate tool |

## 3. P(success) side by side

| Tier | Meaning | A pure WSP | A with W3 | B pure WSP | B-D (reference) |
| --- | --- | ---: | ---: | ---: | ---: |
| S0 | Unit gates and identity or certificates pass | 0.95 | 0.95 | 0.80 | 0.75 |
| S1 | G1 B6 smoke PASS | 0.70 | 0.70 | 0.45 | 0.55 |
| S2 | G2 decisive panel against v10 PASS on fresh seeds | **0.15** | **0.30** | **0.07** | 0.25 |
| S3 | TEST n ≥ 100: premium 0/N, mean within 1 SE of MAIN v10 or above | **0.07** | **0.17** | **0.03** | 0.12 |
| S-safe | No live premium fold | ≥ 0.99 | ≥ 0.99 | 0.97 | 0.95 |

Ranges and failure modes are in Plan A §7 and Plan B §6. The tiers are cumulative.

The gap between S2 and S3 is the same story in both plans. The offline panels are known code. esc5 never calls a 4-bet and checks or folds every postflop street, and H1-v7 folds every non-trips hand to a postflop bet. Authored exploits will score there, on fresh seeds too. The live field is not those bots.

## 4. Findings from the lock review

The full review is Plan A §3. These are the items that change the Expert locks, in order of impact.

1. **The teacher cannot own the default** (lock L5). H1-v7 live: +11.7 mean, −84.375 median over 8 matches, VPIP 8.07%, zero preflop calls. v10: +839.52 over 1,021. Under "teacher owns default, net owns micro-Δ" the hybrid is H1-v7′, which is about break-even. The teacher becomes a prior and fallback (κ = 2, \|Δ\| ≤ 4), and range width becomes net-owned.
2. **The premium floor is too narrow** (lock L2). The metric that triggered ROLLBACK counts QQ+/AK first-action folds, and the TEST v3 root case was QQ. "vs ≤ open" also lets AA fold to a 3-bet. Amended: AA/KK on every preflop decision, QQ/AK on the first preflop decision, on by default.
3. **The preflop menu cannot express the teacher** (lock L3). With pot fractions, unopened 1/3 clamps to the 200 min-raise, and H1-v7's open to 300 and its 3× 3-bet are not on the menu. Amended: preflop buckets in multiples of the last raise-to. Six classes still, B5 still out.
4. **The jam floor forbids the teacher's premium jams** (lock L4). H1-v7 jams every premium preflop at SPR about 66, and every trips-or-better hand postflop. The teacher is therefore H1-v7′ (a projection onto the menu and floors), scored on its own as probe C2.
5. **The menu plus the jam floor remove v10's main raise line** (locks L3 and L4). v10's raises are p50 1.77× pot, mean 5.66×, max 40.4× (#104). The top 10% of v10 jobs carry 79% of total mbb. Probe C1 measures the cost on v10 itself before any authoring. If C1 loses by more than 1 SE on esc5x5 or mixed5, add a 2× bucket and re-probe; if that still loses, Jacky decides whether the menu lock stays.
6. **Argmax cannot mix** (lock L7). Both plans add H1-v7's deterministic `mix_unit` as an input. No `Math.random`.
7. **The 5×H1-v7 smoke is necessary but not sufficient** (lock L11). SE is about 850 mbb/hand unpaired over 1,200 hands. A teacher-mirror reads about 0 there while v10 reads −1,202.75 on seed 9102 and +839.52 live. Both plans add G2, a paired panel against the v10 LIVE bytes with esc5x5 and mixed5 inside, then TEST soft-watch.
8. **v10's fail-safe folds** (found while reading `runscript.js`). `passive_` returns `fold` whenever a bet is faced. v10's `act` falls back to it on an empty decision sequence, a non-finite forward or logit, a non-finite raise total, and any exception, so each of those folds a premium. Neither plan reuses it.
9. **Kept as given:** L1 (rules own legality, pot, SPR, showdown), L6 (residual over allowed actions only, read as legal ∩ menu ∩ floors), L8 (the net cannot invent actions, sizes, or pot math), L9 (≤ 10k params, ≤ 64 features, no RNN; v10's GRU restarts at h = 0 every call anyway), L10 (WSP, with at most a short supervised fit), and the Amendment B map (B5 out, B4 scale only for panel seating, B6 seeds frozen, B7 no resume).

## 5. Shared first steps (both plans need them; no net yet)

1. **H0 harness**, CPU only. It is the (d)+war scorer #117 found missing.
   - Engine `poker/v10/poker.py`.
   - Opponents by exact bytes, each sha256-checked:
     - v10 LIVE (`poker/runscript.js` on this branch);
     - v9 (`4157cfe`, `c85b255a1ced…`);
     - v8 (`f534f58`, `98f0bbd2c6d1…`);
     - H1-v7 (`f8cb1d2`, `72dbc29446d3…`, plus the Python port);
     - the escalators and the three official baselines.
   - Scorer: platform mbb, premium first-action folds, VPIP/PFR, PF-fold, and the soft-watch war counters.
   - The duplicate-panel code ported from the retired `poker/v11/panel_eval.py`, code only.
2. **Calibrate.** Reproduce #104 gate (d) on seed 9102 (chips −28,866, −1,202.75), or explain the mismatch. v10 against v10x5 must read 0.0 paired.
3. **Probes C0–C3** (Plan A §5.2). C0, v10 plus the premium floor, is the offline control: it shows what the floor alone costs v10. It is not a candidate here; it has about 113k parameters, over the 10k budget.
4. **Then branch.** Plan A starts W0 (identity). Plan B starts WB1 (preflop compile).

## 6. Decisions for Jacky

| # | Decision | Options | Recommended |
| --- | --- | --- | --- |
| D1 | Main v11 line | A / B / both full | A, with B as a capped probe |
| D2 | Premium floor scope | As locked (AA/KK vs ≤ open, QQ/AK by config) / amended | Amended (Plan A §3.2) |
| D3 | Preflop size units | Pot fractions as locked / multiples of the last raise-to | Multiples of the last raise-to |
| D4 | Teacher role | Default owner as locked / prior plus fallback | Prior plus fallback |
| D5 | Menu cap if C1 loses by more than 1 SE | Keep at pot / add a 2× bucket | Decide on the C1 number |
| D6 | W3 supervised fit (CPU, no PPO) | No / yes after pure WSP stalls | Yes, after the stall rule fires |
| D7 | Plan B perception boundary | Facts only, as proposed / something else | Facts only |
| D8 | Decisive offline bar | B6 smoke only / B6 plus G2 | B6 plus G2 |

## 7. Open items

- **War counter definitions.** huge10, abs5k, war2, and allin_our come from the Expert's soft-watch tool, which is not in git (data under `/workspace/learn_draft/main_v10_9fb1/`). H0 has to match it before any war number in these plans counts.
- **#104 reproduction.** If the deck derivation or seat order differs, the 5-seed smoke numbers are not comparable to the v10 tip artifact.
- **The n=1021 premium fold.** Job `04fb40ca`, seat 5. The hand is not identified. If it came through `passive_` (an exception, an empty decision sequence, or a non-finite value), it is a code-path fold rather than a policy fold, and the fix differs. Either way, both plans close that path.
- **v8 bytes.** Found at `f534f58` on `cursor/poker-cont-tip-runscript-d503` (sha256 `98f0bbd2…`, 1,003,516 bytes), so v8x5 can stay in G2.
- **Rollback interaction.** If MAIN goes back to v9 before v11 is ready, restate the S3 bar against the v9 window.
