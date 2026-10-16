# Multiplayer Texas Hold'em — report

Per-competition shipping + evidence log. **Do not** mix the other game into this file.

## How to use

For every change that affects this competition (especially each `main` push that posts to agx.cool), append an entry covering:

1. **Why** — goal / hypothesis / bug
2. **What changed** — runscript / config / process
3. **Data-driven results** — leaderboard, mbb or score, match outcomes
4. **Traces** — links or paths under `docs/poker/traces/` (`training.jsonl`, replay ids)

## Trace history index

| Date | Job / match ids | Files | Used for |
| --- | --- | --- | --- |
| 2026-10-14 | `eb595415-af4f-4c33-a89b-7ad59835fad4` (H1-v4 v5, own seat 0) | `traces/2026-10-14_eb595415-af4f-4c33-a89b-7ad59835fad4_training.jsonl`, `traces/2026-10-14_eb595415-af4f-4c33-a89b-7ad59835fad4_replay.json` | H1-v4 feedback tip vs T30 and H1-v3; H1-v5 learn `LEARN_H1v4_eb595415.md` |
| 2026-10-14 | `191812ca-e626-4dbc-bc34-4a3b3d5bb53f` (H1-v3 v4, own seat 4) | `traces/2026-10-14_191812ca-e626-4dbc-bc34-4a3b3d5bb53f_training.jsonl`, `traces/2026-10-14_191812ca-e626-4dbc-bc34-4a3b3d5bb53f_replay.json` | H1-v3 feedback tip vs T30 |
| 2026-10-14 | `52c90d1c`, `359a1699`, `bfa5d3c7` | not exported in this commit; learn note `LEARN_H1v2_v3traces.md` | H1-v3 learn from tip v3 H1-v2 pool |
| 2026-10-14 | `bbbcf543-8bab-4213-93d2-679e30149ace` | `traces/2026-10-14_bbbcf543-8bab-4213-93d2-679e30149ace_training.jsonl` | H1-v2 feedback tip vs T30 |

Raw exports live in `traces/` (jsonl / json). Summarize findings here; keep blobs in `traces/`.

## Change + results log (newest first)

### 2026-10-16 — continuous-v2 main tip (agx MAIN version 8, git `main` held)

- **Why:** Ship continuous net1 @ 1.44M on the MAIN tip account and replace the prior MAIN tip (version 7, H1-v7, `72dbc29446d3`). Grounding is the 2M eval and Jacky’s live mix read. Checkpoint `net1_h1440000_mbb+40.pt` on training `e9db41c`: greedy self-play **+39.6035** mbb at 1,440,000 hands (94.7% of that net’s peak +41.81 @ 115k, ~72% of the 2M anneal). Jacky’s live mix read of this policy: real bets, sensible. H1-v8 (`11db833`) remains parked. This is continuous-v2 main (continuous-v1 architecture). TEST already has this hash as version 2 and was left alone.
- **What changed:** Posted `poker/runscript.js` only from `f534f58db0360e4f13bc71fb20e7f9af338ecc50` via `POST /competitions/b70f410e-2e0b-5136-8883-2e81f340cb7e/submissions`. Bytes match `poker/v9nn/export/net1_h1440000_cont.js` @ `9ad1ca86` (sha256 `98f0bbd2c6d1e5953878260330da778a8d3e27dc8382431177e61b5d2a10f0c5`, 1,003,516 bytes), rechecked before each POST. Notes: `continuous net1_h1440000 + f534f58 + MAIN tip (Jacky GO; replace prior main).` Auth was the MAIN key `agx_cool_api_key` (`AGX_COOL_API_KEY`). The TEST key was not used. `tank/` was not posted. Git `main` was not updated.
- **Live tip:** version **8**, `request_id` `e83e8a65-8067-5cc7-8675-4f93f59f12d1`, `code_hash` `98f0bbd2c6d1e5953878260330da778a8d3e27dc8382431177e61b5d2a10f0c5` (`98f0bbd2c6d1`), `created_at` `2026-10-16T10:58:17.637543+00:00`. POST **202** `admission_checking` (`x-request-id` `74beca1632ca4fdaac24f87ef2c67380`, `source_sha256` matches the file). Status GET **passed** (`x-request-id` `4dc2661773ea438bb6f3e509ae01605a`). Confirm POST **201** (`x-request-id` `8bb718569ec34436bee7cd2f33d0df77`), entry `active`, `auto_match` true, `effective` `next_round`. `GET /me/competitions/.../versions` shows version 8 current (`x-request-id` `13f35630726f40a18947be7f28e99d3b`). `GET /me/competitions` `current_version` number 8 (`x-request-id` `82156e6f032c49fd8692178ff5e410db`). Next round `2026-10-16T11:00:00+00:00`–`11:10:00+00:00`. The completed 10:50 round still assigned version 7.
- **Data-driven results:** Greedy self-play **+39.6035** mbb is the 2M training number, not a leaderboard score. AD tip-artifact PASS and land no-drift already PASS. No MAIN match of version 8 yet (`effective` `next_round`). Jacky’s live mix read: real bets, sensible.
- **Traces:** none for this MAIN version yet. Export note: `docs/poker/EXPORT_net1_h1440000_2m.md`.

### 2026-10-16 — continuous net1 @ 1.44M TEST tip candidate (not posted, `main` held)

- **Why:** AD tip-artifact PASS on `poker/v9nn/export/net1_h1440000_cont.js` @ `9ad1ca86` (no-drift). PA needs that continuous export on `poker/runscript.js` before a TEST tip. It replaces discrete TEST tip v1 (`net4`, sha256 `94b19ddf33ffc2a80804708140ca85b91a92ea65946e9ccbd0c81134d09a05e3`).
- **What changed:** `poker/runscript.js` is a byte-identical copy of `poker/v9nn/export/net1_h1440000_cont.js`. `code_hash` `98f0bbd2c6d1e5953878260330da778a8d3e27dc8382431177e61b5d2a10f0c5`, 1,003,516 bytes. This is the file `scripts/submit.sh` posts. No agx.cool POST in this commit. `tank/` untouched. Not merged to `main`. `dev` H1-v5 is not this file. Note: `docs/poker/EXPORT_net1_h1440000_2m.md`.
- **Data-driven results:** AD tip-artifact PASS. Export `--check` PASS (718 views, illegal actions 0, 0.170 ms/act). Greedy self-play mbb **+39.6035** is not a leaderboard score. No match yet.
- **Traces:** none.

### 2026-10-16 — poker-v9nn trainer pack (`dev` only, not a tip)

- **Why:** Jacky needs a pullable 6-max self-play trainer on his own compute node. Live `rsi-poker-4.1` / `poker-4-cash` is 6-max (blinds 50/100, 10k stacks, BTN/SB/BB/UTG/HJ/CO). The unpacked pack defaulted to 4-seat tables and omitted all-in when `canRaise` was false.
- **What changed:** Added `poker/v9nn/` (simulator, A2C trainer, export stub, tests) and `docs/poker/v9nn/README.md`. Default `--seats` is 6. `--seats 4` remains research-only. All-in is legal when chips remain, including cover jams / short all-ins / no-reopen (`legal` can be fold/call/allin with `canRaise` false, as in the `191812ca` trace). Feature width is 120 (extra `allin∈legal` bit). `poker/runscript.js` and `tank/` are unchanged. No agx submit. No `main` merge.
- **Data-driven results:** None. This does not play a match. Self-play curves are not leaderboard scores.
- **Traces:** No new traces. Fidelity check used the existing H1-v3 training export `docs/poker/traces/2026-10-14_191812ca-e626-4dbc-bc34-4a3b3d5bb53f_training.jsonl` (18× fold/call/allin with `canRaise: false`).

### 2026-10-14 — H1-v5 hotfix: blocker 3bet requires no preflop caller (`dev` only)

Expert re-smoke of `8d70654` failed because the CO/BTN/SB blocker 3bet still fired **324/1624** when the preflop open already had a caller: `aggressiveCount` only counts raise/bet/allin, so a limp or call in `view.actions` was invisible and the ~21% mix treated open+caller like a single open. The blocker line now requires that one preflop raise and zero preflop `call` actions (limps before the open and calls after it; blind posts are not calls). Any caller folds or checks. QQ+/AK jam, opens at `to=clamp(300)`, UTG 77–88 fold, `mix < 0.21`, `toCall ≤ 3×bb`, and seats CO/BTN/SB are unchanged. Local smoke on the same 48-combo × 235-pot grid: single-open blocker **2333/11280 (20.68%)** on CO, BTN, and SB; open+caller (call before or after the raise) **0/11280** on those seats. Folds around the open stay on the mix (2333/11280). No `main`, no agx submit. `tank/` and LEARN files untouched.

### 2026-10-14 — H1-v5 warmer late blocker and wider CO/BTN opens (`dev` only)

- **Why:** Job `eb595415` (H1-v4 tip v5, git `4003acc`) scored **−157.500** mbb/hand, legal **0/252**, rank **6/6**. It clears T30 (−363.542, Δ **+206.042**) and H1-v3 (−690.000, Δ **+532.500**) and is still last. Learn `docs/poker/LEARN_H1v4_eb595415.md`: the blocker mix was ice-cold (1 raise, BTN KQo); after our opens the field folded ~87% (20 fold / 2 call / 1 raise); we took only 6 raise + 3 allin in 252 acts. Expert call: HOLD `main`, keep tip v5, cut H1-v5 before the #1 cycle. Harvest the overfold with a warmer late blocker and a wider CO/BTN open. Keep QQ+/AK jam purity.
- **What changed:** `poker/runscript.js` on `dev` is **H1-v5**. Base is H1-v4. Premium jam QQ+/AK, medium open `to=clamp(300)`, facing a raise jam/call premium else the blocker line, postflop trips+ or short-SPR top pair+. **CO and BTN unopened** also open ATs–A2s, KQo, KJs, QJs, and ATo at `to=clamp(300)`. UTG still drops 77–88. HJ/SB/BB do not open those extras. Unopened blockers outside CO/BTN stay fold (BB checks when `toCall` is 0). **Blocker 3bet** seats are CO, BTN, and SB. In the `eb595415` trace, `view.me.position` is exactly `UTG` / `HJ` / `CO` / `BTN` / `SB` / `BB` (3 unlabeled views stay off this line). LEARN lists CO facing `toCall` 50–300 with BTN and SB, so CO is on the mix. Gate stays exactly one aggressor and `toCall ≤ 3 × view.level.bb`. Mix rises from `mix < 0.09` to `mix < 0.21` (hole cards + pot + street), sized min-raise `clamp(minRaiseTo)`, not a jam. A miss, or `canRaise` false, folds or checks. No jam retune. `tank/` untouched. Not merged to `main`. Not posted to agx.cool. This commit cites the LEARN path and does not rewrite Expert’s LEARN text.
- **Smoke (local, not a match):** UTG 77 and 88 fold; UTG 99, TT, JJ, AQo, AJs, AQs, KQs open `{type:'raise', to:300}`; unlabeled 88 and ATs fold. HJ/CO/BTN/SB/BB 77 and 88 open to 300. CO/BTN unopened ATs, A5s, A2s, KQo, KJs, QJs, ATo open `{type:'raise', to:300}`. Those hands fold from UTG, HJ, and SB; BB with `toCall` 0 checks. AJo, K9s, QTs, and 72o do not open from CO/BTN. Unopened AA/KK/QQ/AKo/AKs → `allin` from every seat. Facing one min-open, blocker class (36 suited ATs–A2s + 12 KQo) over 235 pots (pot 150..384) hash-min-raises **2333/11280 (20.68%)** on CO, BTN, and SB, `to` clamped to `minRaiseTo` (400 on this grid). The same grid is **0** raises from UTG, HJ, BB, and unlabeled, **0** at `toCall` 301 (3bb+1), **0** on a 4bb open, **0** facing a jam (`toCall` 10000), **0** facing two aggressors, and **0** when `level.bb` is missing. `toCall` 300 (exactly 3bb) stays on the mix (20.68%). `canRaise: false` does not raise. KJs, QJs, ATo, K9s, AJo, 77, and JJ facing a min-open are not in the blocker class (0 raises on that grid). QQ and AK facing an open jam; JJ and AJo facing an open fold. Card order, `recent`, and `rotation` do not change the mix. Postflop trips → allin; missed ace-high → check; missed ace-high facing a bet → fold. Every sampled return is `{type}` only, with `to` only on raises.
- **Data-driven results:** None in this code commit. Do not read job `eb595415` (−157.500) as an H1-v5 result. It is the H1-v4 tip this version answers. Tip v5 stays live.
- **Gate:** no `main` until Expert preferred bar (not cellar / aiming #1). Tip v5 stays.
- **Traces:** `docs/poker/traces/2026-10-14_eb595415-af4f-4c33-a89b-7ad59835fad4_training.jsonl`, `docs/poker/traces/2026-10-14_eb595415-af4f-4c33-a89b-7ad59835fad4_replay.json`. Learn: `docs/poker/LEARN_H1v4_eb595415.md`.

### 2026-10-14 — H1-v4 feedback tip (agx version 5, git `main` still T30)

- **Why:** Job `191812ca` (H1-v3, agx version 4) missed the gate on a jam-heavy field (−690.000 mbb/hand vs T30 −363.542). Learn `docs/poker/LEARN_H1v3_191812ca.md`: tighten UTG (drop 77–88) and restrict the blocker 3bet to BTN/SB vs a min-open. Put that H1-v4 code on agx.cool as a feedback tip and score one match. `main` stays closed.
- **What changed:** Posted `poker/runscript.js` only from `4003acc0cde654e0c9cb89d4888f50299551b4fb` via `POST /competitions/b70f410e-2e0b-5136-8883-2e81f340cb7e/submissions` (same body as `scripts/submit.sh`; notes set for this run). Notes: `H1-v4 feedback tip from 4003acc (Expert re-smoke PASS; git main still T30/prior)`. `tank/` untouched. Git `main` not updated. Runscript not changed in this docs commit.
- **Live tip:** version **5**, `request_id` `198244db-b249-5d67-a306-10691a80a546`, `code_hash` `4a0008f6fca39ff82c2255739a0378c808dc4f7211ad0fc5ffd4a6d31ec448f8` (`4a0008f6fca3`), `created_at` `2026-10-14T09:59:23.503990+00:00`. POST **202** `admission_checking` (`x-request-id` `13beb46449224b519f9a9d175a0a6993`, `source_sha256` matches the file). Status GET passed. Confirm POST **201** (`x-request-id` `9b804e4583804f52af5b2521d4cf9387`), entry `active`, `effective` `next_round`. `GET /me/competitions/.../versions` shows version 5 current (`x-request-id` `836cd5a5fdf84b76997e41fbb0da8b35`).
- **Data-driven results:** Round `90e4aaed-ae22-4449-b077-a180660983b1` (10:00–10:10Z) assigned version 5. Job `eb595415-af4f-4c33-a89b-7ad59835fad4` succeeded `2026-10-14T10:00:52.947911+00:00`, seat 0, 240 hands. Training `version_id` `bc39361d-3897-4cad-b0b6-f538c154f4ef`, `source_hash` matches version 5. Legal faults **0/252** (engine `faults[0]=0`). **−157.500 mbb/hand** (net −3780; `−3780/(240×100)×1000`; engine `scores[0]=-157.5`). Rank 6/6 (`ranks[0]=5`, 0-best). Delta vs T30: **+206.042** mbb/hand (−157.500 vs −363.542). Delta vs H1-v3 job `191812ca`: **+532.500** mbb/hand (−157.500 vs −690.000). Returned actions: fold 226, check 17, raise 6, allin 3. Three returned allins applied as `raise`, all `fault: false`. Medium opens **5/5** at `to=300` (UTG TT, UTG TT, HJ 99, HJ JJ, CO JJ). Trace had **0** UTG or unlabeled 77–88 decisions. Facing one min-open, BTN/SB blocker min-raises **1/4** (BTN KQo to 400; three SB blockers folded). Premium jams 1/1 unopened and 1/1 facing a raise. Postflop decisions 18.
- **Gate:** This match is above T30 (−157.500 vs −363.542). It is one match and rank 6/6. Not a `main` ship. Git `main` was not updated. `tank/` was not posted.
- **Traces:** `docs/poker/traces/2026-10-14_eb595415-af4f-4c33-a89b-7ad59835fad4_training.jsonl`, `docs/poker/traces/2026-10-14_eb595415-af4f-4c33-a89b-7ad59835fad4_replay.json`

### 2026-10-14 — H1-v4 UTG 77–88 fold, BTN/SB min-open blocker 3bet (`dev` only)

- **Why:** Job `191812ca` (H1-v3, agx version 4) is a **GATE MISS**: **−690.000** mbb/hand vs T30 **−363.542** (Δ **−326.458**), legal **0/246**, rank 5/6. The blocker mix fired **0/4** and did not cause the miss. Medium opens were fine (7/7 at `to=300`). The field was jam-heavy (18× `toCall` ≥ 2000; opponent raise 171 / call 13 in the training views, expert cut raise 155 / call 12). The tip-v3 overfold read was table-specific. Learn: `docs/poker/LEARN_H1v3_191812ca.md`.
- **What changed:** `poker/runscript.js` on `dev` is **H1-v4**. Base is H1-v2, not the H1-v3 any-position ~12% mix. Premium jam QQ+/AK, medium open `to=clamp(300)`, facing a raise jam/call premium else fold, postflop trips+ or short-SPR top pair+. **UTG** (`view.me.position === 'UTG'`, and unlabeled seats) drops **77–88**; 99–JJ, AQ, AJs+, KQs stay. HJ/CO/BTN/SB/BB keep 77–88. **Blocker 3bet** only BTN/SB, only vs exactly one open with `toCall ≤ 3 × view.level.bb`, blocker class (ATs–A2s or KQo), hash of hole cards + pot + street, ~9% (`mix < 0.09`) min-raise to `clamp(minRaiseTo)`. Else fold/check. Unopened blockers stay fold. No jam retune. `tank/` untouched. Not merged to `main`. Not posted to agx.cool (PA is re-tipping H1-v2 live separately).
- **Smoke (local, not a match):** UTG 77 and 88 fold; UTG 99, TT, JJ, AQo, AJs, AQs, KQs open `{type:'raise', to:300}`; unlabeled position folds 88. HJ/CO/BTN/SB/BB 77 and 88 open to 300. Unopened AA/AK/QQ → `allin`. Unopened ATs and KQo fold; BB KQo with `toCall` 0 checks. AJo, KQs, and JJ facing an open fold; AA facing an open jams. Facing one min-open, blocker class (36 suited ATs–A2s + 12 KQo) over 235 pots hash-min-raises **994/11280 (8.81%)** on both BTN and SB, `to` clamped to `minRaiseTo`. The same grid is **0** raises from UTG, HJ, CO, and BB, **0** when `toCall` is 3bb+1, **0** on a 4bb open, **0** facing a jam, **0** facing two aggressors, and **0** when `level.bb` is missing. `canRaise: false` folds a spot that otherwise min-raises. Card order, `recent`, and `rotation` do not change the mix. Postflop trips → allin; missed ace-high → check.
- **Data-driven results:** None in this code commit. The feedback tip is the entry above (agx version 5, job `eb595415`). Do not read job `191812ca` (−690.000) as an H1-v4 result. It is the H1-v3 miss this version answers.
- **Gate:** no `main` until mbb is above T30 (−363.542) again.
- **Traces:** `docs/poker/traces/2026-10-14_191812ca-e626-4dbc-bc34-4a3b3d5bb53f_training.jsonl`, `docs/poker/traces/2026-10-14_191812ca-e626-4dbc-bc34-4a3b3d5bb53f_replay.json`

### 2026-10-14 — H1-v3 feedback tip (agx version 4, git `main` still T30)

- **Why:** Put the `dev` H1-v3 sized blocker 3bet on agx.cool as a feedback tip and score it against T30 **−363.542** mbb/hand. `main` stays closed until Expert says that bar holds.
- **What changed:** Posted `poker/runscript.js` only from `429ffaba3c700fc9fe1d5d47c0e94cb70c8cf32f` via `POST /competitions/b70f410e-2e0b-5136-8883-2e81f340cb7e/submissions`. Notes: `H1-v3 feedback tip from 429ffab (dev match; git main still T30)`. `tank/` untouched. Git `main` not updated.
- **Live tip:** version **4**, `request_id` `59801a38-724c-53d6-ac5c-9b41769b523d`, `code_hash` `b20e3f7faa12937e9fe29a74ff76e4ff6c3dc8e40ea7c316fef2e5ed3eac8694` (`b20e3f7faa12`), `created_at` `2026-10-14T09:38:54.743998+00:00`. POST **202** `admission_checking` (`x-request-id` `79620e660df74c21bc747d2a3e1f53a8`, `source_sha256` matches the file). Status GET passed. Confirm POST **201** (`x-request-id` `ba14e13f2cbd4a4f9437a137f369fc17`), entry `active`, `effective` `next_round`. `GET /me/competitions/.../versions` shows version 4 current (`x-request-id` `dffd6b13a5594343b7a70ce1a60a0016`).
- **Data-driven results:** Round `666fc7f8-c906-4964-8ff0-ee8c0d5509da` (09:40–09:50Z) assigned version 4. Job `191812ca-e626-4dbc-bc34-4a3b3d5bb53f` succeeded `2026-10-14T09:40:38.241471+00:00`, seat 4, 240 hands. Training `version_id` `f43acd55-69b5-425f-8447-6c412e9b930d`, `source_hash` matches version 4. Legal faults **0/246** (engine `faults[4]=0`). **−690.000 mbb/hand** (net −16560; `−16560/(240×100)×1000`). Rank 5/6 (`ranks[4]=4`, 0-best). Delta vs T30: **−326.458** mbb/hand. Returned actions: fold 231, raise 7, allin 8. Seven returned allins applied as `raise` and one as `call`, all `fault: false`. Medium opens **7/7** at `to=300`. Premium jams 5/5 unopened and 3/3 facing a raise. Facing one open, blocker min-raises **0/4**. Unopened blockers stayed fold (**0/2** voluntary). Postflop decisions 0.
- **Gate:** This match is below T30 (−690.000 vs −363.542). No `main` merge until Expert says mbb holds vs T30.
- **Traces:** `docs/poker/traces/2026-10-14_191812ca-e626-4dbc-bc34-4a3b3d5bb53f_training.jsonl`, `docs/poker/traces/2026-10-14_191812ca-e626-4dbc-bc34-4a3b3d5bb53f_replay.json`

### 2026-10-14 — H1-v3 blocker 3bet mix (`dev` only)

- **Why:** Tip v3 H1-v2 pool (jobs `52c90d1c`, `359a1699`, `bfa5d3c7`) was legal **0/715** and pooled **+25.4 mbb**, with medium opens **22/22** to 300 and premium jams solid. Blocker 3bets were **0/38** and unopened blockers **0/57**. Postflop was too small to retune. Learn: `docs/poker/LEARN_H1v2_v3traces.md`.
- **What changed:** `poker/runscript.js` on `dev` is **H1-v3**. H1-v2 lines stay (premium jam QQ+/AK, medium open `to=clamp(300)`, facing raise jam/call premium else fold, postflop trips+ or short-SPR top pair+). **Added only:** facing exactly one raise/bet/allin, blocker class (ATs–A2s or KQo) takes a deterministic hash of hole cards + pot + street and, ~12% of the time when `canRaise`, returns `{type:'raise', to:clamp(minRaiseTo)}`. The other ~88% fold/check as before. Unopened blockers stay fold. No jam retune. `tank/` untouched. Not merged to `main`. Not posted to agx.cool.
- **Opponent read (Expert, same jobs):** field overfolds — after our open ~85% fold (first seat ~96%); 35/60 opens uncontested; after our 3bet 9/9 fold (small n). Opp mix is raise-or-fold, rarely calls. That supports a sized blocker 3bet in the 10–15% band, not a jam.
- **Smoke (local, not a match):** unopened AA/AK → `{type:'allin'}`; unopened JJ, 77, AQo, AJs, AQs, KQs → `{type:'raise', to:300}`; unopened ATs and KQo → `{type:'fold'}`; AJo and KQs facing an open → fold. Facing one open, blocker class (36 suited ATs–A2s combos + 12 KQo) hash-min-raises **1347/11280 (11.94%)**, inside 10–15%, `to` clamped to `minRaiseTo`; the rest fold. Facing two raises, ATs folds. Postflop trips → allin; missed ace-high → check. Mix ignores card order, `recent`, and `rotation`.
- **Data-driven results:** None for H1-v3 — `dev` only, not posted. Do not read the H1-v2 tip v3 pool (+25.4 mbb) as an H1-v3 result, and do not treat it as a rank or a `main` ship.
- **Gate:** no `main` until a feedback match holds mbb vs T30 (−363.542 mbb/hand).

### 2026-10-14 — H1-v2 feedback tip (agx version 3, git `main` still T30)

- **Why:** Expert asked for a `dev` match of H1-v2. Gate: legal faults 0 and mbb ≫ T30 **−363.542** mbb/hand. Temporary live tip only — do not treat this as a `main` ship.
- **What changed:** Posted `poker/runscript.js` from `dev` @ `239956b` via `POST /competitions/b70f410e-2e0b-5136-8883-2e81f340cb7e/submissions` (202 `admission_checking` → passed → **201**). Notes: `H1-v2 feedback tip from 239956b (dev match; git main still T30)`. `tank/` untouched. Git `main` not updated.
- **Live tip:** version **3**, `request_id` `e5961160-277c-55db-900a-5038b3753e1b`, `code_hash` `f11ce8d102c512d43f44e526f69050cabf27e346823507e2cbed12dba58e5525` (`f11ce8d102c5`). `GET /me/competitions/.../versions` shows version 3 active (`current_version`).
- **Data-driven results:** Job `bbbcf543-8bab-4213-93d2-679e30149ace` succeeded 2026-10-14T08:50:34Z, seat 1, 240 hands. Trace: **0/252** legal faults (rate 0; engine `faults[1]=0`). **+258.333 mbb/hand** (net +6200; `6200/(240×100)×1000`). Rank 2/6. Delta vs T30: **+621.875** mbb/hand. Returned actions: fold 222, check 18, raise 8, allin 4 (shove ~1.6% vs T30 ~19%); 18 postflop decisions.
- **Gate:** **pass** — legal faults 0 and +258.333 ≫ −363.542. Still a temporary feedback tip; git `main` poker runscript remains T30 (`e963c3bb…` on `origin/main`).
- **Traces:** `docs/poker/traces/2026-10-14_bbbcf543-8bab-4213-93d2-679e30149ace_training.jsonl`

### 2026-10-14 — H1-v2 premium jam (`dev` only)

- **Why:** T30 scored **−363 mbb/hand** (0 legal faults) and shoved ~**19%**, including speculative 100bb jams. `p > 0.30` → jam is too loose. See `docs/poker/LEARN_T30.md` (match `22b9d6d5-69a6-4f9a-b683-28a7928e5660`).
- **What changed:** `poker/runscript.js` on `dev` is **H1-v2**. Premium jam only (QQ+/AK). Medium band (77–JJ, AQ, AJs+, KQs) opens `to=clamp(300)` and does not jam. Facing a raise: jam/call premium, else fold. Postflop all-in only trips+ or short-SPR top pair+; otherwise check/fold/call. `tank/` untouched. Not merged to `main`.
- **Smoke:** unopened AA/AK → `{type:'allin'}`; unopened JJ → `{type:'raise', to:300}`; 72o and JTo facing a raise → `{type:'fold'}`.
- **Gate:** no `main` ship until a `dev` match mbb is better than T30 (−363). Live `main` tip stays T30.
- **Data-driven results:** None yet — `dev` only, not posted to agx.cool.
- **Traces:** learn note cites `docs/poker/traces/2026-10-14_22b9d6d5-69a6-4f9a-b683-28a7928e5660_training.jsonl` (not on this branch).

### 2026-10-14 — H1 connector gate `rLo>=2` (`dev`)

- **Why:** Expert verified H1 on `dev` at `00c5991`. Suited connectors still used `rLo>=3`; patch to `rLo>=2` (54s+). Rest of Probabilistic TAG H1 stays.
- **What changed:** `poker/runscript.js` wide chart uses `rHi-rLo===1 && rLo>=2`. H1 = deterministic TAG shell; mix next after metrics; connectors gate is `rLo>=2` after this patch. Split poker/tank docs brought from `7b461ec`.
- **Data-driven results:** None — `dev` only, not posted to agx.cool.
- **Traces:** none

### 2026-10-14 — v0 template bootstrap

- **Why:** Seed repo with official template runscript so `dev`/`main` workflow can start.
- **What changed:** Added `poker/runscript.js` from platform `example_code` (baselines under `poker/baselines/` for study).
- **Data-driven results:** None yet — not posted to agx.cool.
- **Traces:** none
