# poker-v10 — why this paradigm, and what it is

Train-ready code at `poker/v10/`. This tip branch’s `poker/runscript.js` is the TEST candidate in the run-status note below. Nothing here is posted to agx.cool, and nothing here moves MAIN.

**Run status (2026-10-18):** the 4080 job aborted on budget at **11,985,000** table-hands (~12M of 20M), written to `poker/v10/runs/full_4080/` (not `runs/full_4080_v10_10m_cuts`). Expert’s TEST-tip source is `latest.pt`, not the early `league_best` snaps. The TEST candidate cut from that file is [EXPORT_net1_h11985000.md](EXPORT_net1_h11985000.md) (net1; greedy rank of nets 0–5 was inconclusive). It sits on this tip branch’s `poker/runscript.js` only. Not posted. MAIN stays v9 (code_hash `c85b255a…`). Details: [MIDTRAIN_full_4080_abort.md](MIDTRAIN_full_4080_abort.md).

The train-only cuts (reward winsorize, strength-gated heat, escalator PFSP, mild aux) follow [DESIGN_v10_anti_allin_war.md](../DESIGN_v10_anti_allin_war.md). That Expert note is the why, including the MAIN v8 LEARN and the anti-war premium-protect. The LEARN file it cites is [LEARN_MAINv8_continuous_87jobs.md](../LEARN_MAINv8_continuous_87jobs.md). Flags and the tip-versus-train table are in [poker/v10/DESIGN.md](../../../poker/v10/DESIGN.md). `--feat-bump` stays 0. True mbb stays the raw chip delta. There is no match-standing feature and no cumulative score in the reward.

Operator commands, the 4080 line, and the counters live in [poker/v10/README.md](../../../poker/v10/README.md). The GAE / PPO / PFSP formulas are in [poker/v10/DESIGN.md](../../../poker/v10/DESIGN.md). The simulator, the 120-float features, and the continuous size map are the continuous-v1 modules in `poker/v9nn/` (`poker.py`, `features.py`, `sizing.py`, `model.py`). v10 imports them so the legal rules stay one place.

## Version names

| Name | Meaning |
| --- | --- |
| **v8** | Live MAIN now. Continuous `net1_h1440000` from the 2M run, arch `continuous-v1`, code_hash `98f0bbd2c6d1e5953878260330da778a8d3e27dc8382431177e61b5d2a10f0c5`, agx version 8. Export write-up: [EXPORT_net1_h1440000_2m.md](../EXPORT_net1_h1440000_2m.md). This PR does not replace it. |
| **v9** | The finish of the *current* continuous 20M train. Same paradigm as continuous-v1 (`poker/v9nn/`: 6 co-trained nets, one-shot chip-delta A2C, one 6-max table). It tips after v8 when that best3 lands. Not re-implemented here. v10 refuses to `--resume` a continuous-v1 `latest.pt`. |
| **v10** | This tree. A new training paradigm. Train-ready code and docs. A budget abort at ~12M table-hands is on the branch (`runs/full_4080/`). The TEST candidate from `latest.pt` net1 is [EXPORT_net1_h11985000.md](EXPORT_net1_h11985000.md). It is not a MAIN tip and is not posted. See [MIDTRAIN_full_4080_abort.md](MIDTRAIN_full_4080_abort.md). |

## Why change the paradigm

The 2M continuous run is the evidence, not a leaderboard claim.

- The discrete 6-way head (fold / check-call / 0.5× / 1× / 2× pot / all-in) collapsed. On `net4_h14000`, greedy play was shove/fold and the three raise buckets won about 0% of ~40k decisions. A street total has to be an output of the net. v8 keeps that continuous head, and v10 keeps it too. The discrete checkpoint is only a frozen opponent, so the learnable policy still sees the shove/fold shape it will meet if that TEST net is in the field.
- v8’s own pick was a late snapshot, not an early spike. net1’s best-3 greedy scores were +41.81 at 115k, **+39.60 at 1.44M**, +37.52 at 1.345M. The 1.44M score is 94.7% of that net’s peak and sits at about 72% of the 2M anneal. net4’s best-3 on that same run was only the early spike (+223 at 5k, +151 at 10k, +98 at 15k), the same failure class as discrete `net4_h14000`. v10’s pick gate records those scores and does not admit them to best3 or to the frozen pool.
- Six nets that only play each other can invent table conventions that die against the live field. continuous-v1 already called that out. v10 seats every learnable bot, every pair, with frozen opponents: the run’s own eligible best snapshots, v8 when the file is present, the discrete TEST net when the file is present, and the H1-v7 rule bot (the version-7 chart: tighter UTG, HJ on the late 3-bet, SB steal, heads-up c-bet, 3× blocker). The rule bot does not need the live tip file.
- continuous-v1 pastes one chip-delta onto every decision that seat took. A hand is a short episode, so the credit for an open and the credit for a river call should not be identical once the value head has an opinion. v10 uses GAE(λ) and a clipped PPO update on the learnable seats only.

Soft hypothesis, not a result: a policy trained against v8, against the rule chart, and against its own later snapshots should be less of a self-play convention, and GAE should stop treating every decision in a hand as the same advantage. That is a reason to train. It is not a claim that v10 is ahead of v8. There is no match.

## What the trainer does

Each pair of tables:

1. Seat all 6 learnable bots once, and draw 6 frozen seats with replacement. PFSP weights an opponent up when learnable seats lose to it or have a lower mbb against it.
2. Shuffle those 12 slots into two 6-max tables and play both lockstep. Stacks reset to 10,000 (100bb) every hand. Reward is chip delta. All-in is legal when chips remain, including when `canRaise` is false. A sized raise is a different class and is masked off unless a total in `[minRaiseTo, maxRaiseTo - 1]` exists.
3. Store experience only for learnable seats. Illegal classes have probability 0. A raise samples latent `z` and maps it with the continuous-v1 size function (`z = 0` is 1× pot, clamped into range). The trainer aborts if a sent action is off-mask or out of range.
4. After `--accum` iterations, each learnable net takes a clipped PPO step (policy clip, value loss, entropy) on GAE advantages. Frozen nets and the rule bot are not updated.

`--hands` is **table-hands**. A pair is two table-hands and one seat-hand for each learnable bot, so seat-hands per bot = `--hands / 2`. Jacky’s 10M seat-hands per bot is `--hands 20000000` (60M learnable seat-hands and 60M frozen seat-hands across the run). The README states this with the 4080 command.

Best-3 is still greedy fixed-deal self-play among the six learnable nets. The same eval prints greedy mbb of the learnable seats against v8, against H1-v7, and against discrete v1 when that opponent is loaded. Scores before `--spike-min-hands` (default 50,000), and scores above `--spike-mbb` (default 80) before `--spike-mature-hands` (default 200,000), are flagged and are not frozen opponents.

Export is the continuous greedy `act(view)` (inline weights, passive fallback, all-in not gated on `canRaise`). Value weights stay out. A random Gaussian init is about 982 KiB, under the 4 MiB source cap and in the same band as the v8 export. `--check` is the parity gate. Shipping a trained file is a later tip-artifact, not this PR.
