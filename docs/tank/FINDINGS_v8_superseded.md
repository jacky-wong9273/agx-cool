# FINDINGS — tank v8* superseded

**Status:** Findings only. The v8 through v8.12a trainers are not the base for the next tank train.  
**Seed:** `seed/v8-v11-hybrid`, forked from `main` `1c8454a29bfee27cfd47c4f5c4e2daf0f155b48e`.  
**No tip.** `tank/runscript.js` is unchanged (sha256 `e2a26cd7c0db55b1f39bdbb3cefbedb4cfee486c4ef4cdaab57384371398d1d1`). MAIN stays held.  
**Hybrid is not implemented here.** Expert pick B is the leave-off the next plan has to build.

Small excerpt of the closing soft-watch: [traces/v812a_140032_r40000_softwatch.json](traces/v812a_140032_r40000_softwatch.json). The Slurm log itself is not in git.

## Verdict

Stop the v8* line. Every measured cut that reached a live or late table lost the star contest to scripted teachers, while path and break rewards still paid the nets for walking and shooting. Another 40k pure-NN curriculum on this stack repeats that result.

Expert opinion [bc-c2a57afb](https://cursor.com/agents/bc-c2a57afb-7304-5583-b277-02a40ee757c2) (2026-11-05, opinion only, no PR) picks **B**:

- Rules / search / the existing v5, v6, and v7 teachers own **path and stars**.
- A net, if kept, owns **combat and ability** only, inside contact range.
- Do not tip v8.12a. Do not start another 4k / 28k / 8k run. Land the already-locked playtime / ticks fix before scoring a hybrid. MAIN stays held until a hybrid clears stars and place offline.

A (full non-net), C (another NN paradigm on the same curriculum), and D (tip v8.12a TEST anyway) are the rejected alternatives in that note.

## Closing measurement — soft-watch `v812a-140032` @ r40000

Facts given to that expert and cited back, not re-measured in this commit. Curriculum is the v8.12a stack: parallel trunks, ability-on, break +0.01 / −0.02 in sight, star pickup 6, path toward the live star, blocks 4k warm / 28k nets / 8k teachers, LR re-warm every 4k. Run id `v812a-140032`, curriculum **DONE** at round **40000**.

| Reading | Nets | Teachers (v5 / v6 / v7) |
| --- | --- | --- |
| Late stars / match | **0** | **4.7–11.5**, and they take P1 |
| Late place | P3 / P4 | P1 |
| Waste | ~90–93% late; ~85–90% mid | — |
| `path_pay` | still **+3 … +5** at ~0 stars | — |
| Transitions | **257 @ r39900 → 127 @ r40000** | matches end once few bots remain |
| Mid-net stars / match | mean **~1.15**; place looked acceptable while score and kills thinned vs r16000 | — |

Same failure, one version earlier, on the v8.11 TEST tip (`train/tank-v8.11` `802f1d43`, PR #105). INTENT v8.12 on `train/tank-v8.12` records the LIVE soft dig, n=8: mean score **0.208**, places 2×2 / 3×1 / **4ths×5**, break farm **129/387** shots (37% ricochet→break, 29% of those with an enemy at Chebyshev ≤ 3), stars **us 1 vs opp 99**. `tip.json` mean place 1.0 did not match that live mean.

## Why these designs are bad to keep training

### 1. Star-starved against teachers

The score that places a tank is `3×kills + 2×stars + 2×lives`. The nets collected the path term and not the star.

Recorded on `train/tank-v8.12` `docs/tank/v8/TRAINING.md` @ `561ba1df` (the file is the running log of the line; it is not copied onto this seed):

| Cut | What was measured | Where |
| --- | --- | --- |
| v8.4 @ round 2836 | Nets at 0 stars. v5/v6 about 23. Four free nets on shield. A no-farmer table left the star untaken for 1200 ticks. | TRAINING.md, v8.5 section, citing the v8.4 note |
| v8.5 ~ full round 800 | Nets about **0** stars. v5 and v6 about **46**. | same; Jacky live report, log not in repo |
| v8.5 A/B, full rounds 201–300, two seeds | Nets **0.16 and 0.20** stars a seat. v5/v6 **18.6–20.1**. Tips at a v5/v6 table **0.00–0.07** while each farmer took about 11. | TRAINING.md A/B table |
| v8.5 platform shape | Job `5d2a1148-bfa4-4240-a10c-fb66837517bd`: seat 3 **19** stars, seat 2 **0**, tick 1200, `time_limit`. | replay cited from `docs/tank/traces/platform/` on the train branch, not on this seed |
| v8.6 | Early and warm multi-star rounds do contest stars. After the 200-round bridge to one live star, by about full round 1000 the league is down to about **5** stars total. That run is not a tip. | TRAINING.md v8.7 section |
| v8.8 warm | Looks active and is not the platform game. Average score **0.30**, about **67%** wallish shots, **2** stars against about **88**. | TRAINING.md v8.8 / v8.9; traces named `docs/tank/traces/2026-10-18_v3_e2a26cd7c0db_*` (pointer only; not in this tree) |
| v8.9 live `--full` ~ rounds 600–1300 | Almost no stars, frequent suicides. Breakable hits at **+0.25** paid more, and more often, than the **+2** star. After the never-mid charge, `mv_core` **−14 to −24** and stars still near 0. | TRAINING.md v8.9 dial |
| v8.10 samples `r39000`–`r49880` | Pre-late, path pays (`move_path` about **+4.3 to +4.9**) and stars stay low (examples 3/3/0/3, 1/4/0/3, 2/2/1/1). Late, v6 finishes a match on **15** stars and v5 on **10**; the nets finish on 0 or 1 with `mv_path` still about +5. | TRAINING.md v8.10 |
| v8.11 | Nets **0.037 / 0.081 / 0.009** stars per match in warm / nets / late. MAIN v7 live collects **6.01** (n = 2,294, mean place 2.435 ± 0.025). | INTENT Amendment A; TRAINING.md v8.12a |
| v8.12a @ r40000 | **0** vs teachers **4.7–11.5**. | soft-watch above |

v8.6's answer was to bench the teachers (`--farmers 0`) so they would stop taking the star. v8.12a's answer was to seat them again from round 1 and to behaviour-clone them. Both left the nets behind the same farmers.

### 2. Short transitions / playtime

About two thirds of v8.11 mid-net matches already ended early through attrition (dig of samples `r43000`, `r44000`, `r45000`; those samples are not in the v8.12 tree). On `v812a-140032` the late block collapses further: **257** transitions at r39900, **127** at r40000, because the match ends once few bots are left. A star route does not fit in that horizon. The playtime / ticks dig is locked for the **next** version. It is not in v8.12a. Expert B: land that fix before re-scoring, because a rule star-farmer also loses the horizon when matches die near 127 transitions.

### 3. Cold 40k

`train/tank-v8.12` TRAINING.md, "Continue from an exported net (required, not built)":

- `v812a-pilot-139954` finished path-warm (`warmup_ran=4000/4000`) and exported `net_00`–`net_03`. Warm writes no Adam state. The trainer has no `--load-export` and no `--start-round`.
- Jacky's 40k is a **cold** restart: `BC_GATE=warn sbatch tank/v8/train.sbatch`. It trains a new clone and plays rounds 1–40000. It does not load that export. The note says do not tip the warm files.
- The loader a later run would need (weights at round 4001, new Adam, schedules for that round) was specified and **not built**.

So the finished `v812a-140032` job is that cold 40k, and it still ends at 0 stars. Resuming it, or stitching the warm export onto a fresh 28k block, is not a supported operation of this trainer.

### 4. BC stars gate

Behaviour clone of v5 / v6 / v7 is the v8.12a front door (TK-R1). Build-VM results in `docs/tank/traces/v8_12a_2026-11-01/` on `train/tank-v8.12` (JSON not copied here):

| Check | Result |
| --- | --- |
| Parity, 200 and 1000 matches | **98.2%** (pass, bar 95%) |
| Greedy clone stars, 200 matches | **0.21**, place 3.89 (**fail**, bar ≥ 3). Teachers in-rollout: v5 5.6, v6 4.9, v7 4.5 |
| Greedy clone stars, 1000 matches, 1.24M samples | **0.19**, place 3.82 (**fail**). Held accuracy move 0.754, aim 0.856. Teachers: v5 5.7, v6 5.3, v7 4.3 |
| v7 self-gate, 200 seeds | Δ = 0, does not pass (the rule is strictly below 0) |
| v8.11 TEST tip vs v7, 200 seeds | fail as required: mean Δ **+1.229**, SE 0.041. Tip place 3.80 / **0.02** stars; v7 in that seat 2.58 / 3.39 |
| v7 fidelity, 200 | place 2.518 ± 0.056 (live 2.435), **3.70** stars/match (live 6.01). Misses the preset (place ≤ 2.50 and stars ≥ 3) by 0.018 |

The labels replay. The closed-loop clone does not take stars: waits are 57% of the teachers' move labels, and the errors compound into a tank that stands still. Five times the data moves stars from 0.21 to 0.19. `train.sbatch` with the strict gate **stops after the clone**. The cold 40k ran only because `BC_GATE=warn`. Cloning the teachers did not transfer the star policy.

### 5. Reward and critic, already diagnosed before v8.12a

- v8.11 round 31,600: ev **−3,819.7**, `v_loss` **1.5 × 10¹⁴**. Minimum grass seat-match **−5.7 × 10¹¹**. Two unbounded terms. v8.12a floors grass and ability idle at −0.5. That bounds the explosion. It does not create stars. Source: INTENT Amendment A on PR #109 / TRAINING.md.
- Path on v8.10 and on the locked v8.12 α/β sheet pays a walk that never picks up. v8.12a replaces β with a potential `Φ(d′)−Φ(d)` and re-baselines on target change. The r40000 soft-watch still shows `path_pay` **+3…+5** at **0** stars, so the potential did not close the contest either.
- Break stays a local farm: v8.9 at +0.25, v8.12 dialled to +0.01 / −0.02 in sight. v8.11 live was still 129/387 shots into breakables. Expert B: that in-sight term keeps winning the gradient against a star the episode is too short to deliver.
- Shot waste ~90% is unpaid on the v8.11 sheet, so the shoot trunk is not told. Own-bomb deaths were about 19% of deaths while the self-bomb term was 0.
- Held eval of 4–5 matches per net picked a v8.11 tip that went **3.375** live, against v7's 6.01 stars and place ~2.44. v8.12a raises the held reading to 40 matches. The selector was never the thing that produced a star policy.

## Where each cut still lives

Removed from **this** working tree: `tank/v8`, `tank/v8.2`, `tank/v8.3`, `tank/v8.4`, `tank/v8.5`, `tank/v8.6`, `tank/v8.7` (trainers, sbatch, notebooks, frozen teachers, tests). Main held source only. Match dumps and checkpoints were already off `main`.

Not imported onto this seed (still on the named branch; history kept):

| Cut | Branch @ SHA | Notes |
| --- | --- | --- |
| v8.7 data | `train/tank-v8.7` `86d6950f4ea7612c175e5e6a420823d0b2f619eb` | PR #101 consolidated matches under `data/tank/` (~49 MB) |
| v8.8 | `train/tank-v8.8` `31484ecb9e3973da44861cf94ba7265da19e75fa` | PR #75 / #76 |
| v8.9 | `train/tank-v8.9` `3b1b5467893090ababe05a4f6125b1e246625d0a` | PR #77 / #80 / #83 / #85. `tank/v8` exports ~20 MB |
| v8.10 | `train/tank-v8.10` `5c76e2122ea56c8be9d04437188ef8d8b9ea30c7` | PR #100. Open PR #94 is the do-not-merge train branch |
| v8.11 | `train/tank-v8.11` `802f1d43c3c16d41609cc73afec835208f189aed` | PR #103 trunks, PR #105 TEST tip `best.js` ≡ `net_00` r77600 |
| v8.11 results | `train/tank-v8.11-261026-results` `a96d9d82705fa62336bc1cbaba421806e46802e0` | RTX 4080 results 2026-10-26. Checkpoints, weights, per-round samples (~27 MB under `tank/v8`) |
| v8.12 / v8.12a | `train/tank-v8.12` `561ba1df2f5361c3a72d31e7d39b1da27ef4a3e5` | PR #111 from `cursor/tank-v8-12a-impl-1bf9` `4272891c`. Open PR #108 is the earlier v8.12 sheet |
| Pre-train plan | PR #109 `cursor/review-training-paradigm-reward-1bf9` | `docs/tank/PLAN_v8_12_pretrain_2026-10-31.md`. Jacky GO @ `f6ab4f5`: implement that plan. It became v8.12a, which this note retires |

`docs/tank/v8/INTENT_v8_12.md`, `TRAINING.md`, and `docs/tank/traces/v8_12a_2026-11-01/` stay on `train/tank-v8.12`. Read them there. Do not copy `exports/`, `runs/`, or `data/tank/` onto the seed.

## Leave-off for the rewrite

1. Fork `train/tank-v8` from this seed.
2. Hybrid B, as specified by bc-c2a57afb: teachers or rules for path and stars; net only for combat and ability. Score offline on stars/match, place, waste, and path pay against v5/v6/v7 before any tip talk.
3. Playtime / ticks so matches do not die near 127 transitions. That dig was already locked as next-version, not as a v8.12a patch.
4. Do not `BC_GATE=warn` past a clone that scores ~0.2 stars. Do not cold-start another 40k to paper over a missing `--load-export`.
5. `tank/runscript.js` stays the held tip until a later Jacky tip-go. This document is not that go.
