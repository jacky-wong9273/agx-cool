# C1p — seventh menu class `raise_x` (pre-fit)

Not a tip. No G1 or G2 numbers are claimed here. The fit runs on the 4080, not in this change.

## Why

Probe C1′ already measured the 2×-pot bucket. This change lands that bucket as policy class 6 so the residual can re-rank it. It does not add a size head, a second bucket above 2× pot, B5, or PPO.

## What

Class order stays `fold, check_call, raise_s, raise_m, raise_l, jam, raise_x`. JAM is 5 and RX is 6. RS / RM / RL sizes are unchanged. RX, both streets, is `cur + 2 * span` with `cur = int(me.bet) + int(toCall)` and `span = int(pot) + int(toCall)`. The same R1 rules apply: clamp up to `minRaiseTo`, illegal above `maxRaiseTo - 1` (not turned into a jam), and a shared chip total collapses into the smaller class. RX has no SPR gate. The jam floor still drops only JAM, and only when `SPR_eff > 3`.

`allowed()` includes RX by default. The six-class C1 probe still passes `extra_2x=False`.

φ stays 49 wide. The teacher one-hot stays indices 42–47. The write guard is `k_teacher < 6`, not `k_teacher < NC`, so class 6 does not write feature 48 before `mix_unit`. The net is 49→64→64→7, **7,815** parameters (7,750 + 65). In-tree `w0` / `w1` stay the committed 6-class files and do not parse. `load_w3_snapshot` loads one out-of-tree file by path and sha256 `1ca6ead0084ca32ab6a17595dcdcfa3acb1eb76026c4175f73900b349a826305`, pads the new output row and bias with zeros, and does not register it. Frozen masks for that pad are the W2 set, 23 L1 + 5 L2. `init_scale` is not applied to the hidden units.

Labels are v10 LIVE `9fb1d1cdee0b6443df60237be1ec913ff3e9e31449a191c594568f7ebefbb2fc` projected onto this menu. The corpus writer is still `phase_corpus` → `Recorder` → `snapshot_view`.
