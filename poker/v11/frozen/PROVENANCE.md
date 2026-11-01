# poker/v11 frozen pool and init set

Every file here is an opponent or an init source, never a tip. `poker/runscript.js` is not read or written by this trainer.

| File | What | Source | sha256 |
| --- | --- | --- | --- |
| `v10_live_net3_h505000.pt` | **MAIN v10** (live tip), pinned in the pool and the reference for every panel (V11-M3) | `train/poker-v10` @ `b8fc33d7`, `poker/v10/runs/full_4080_v10_rnnfold/snapshots/net3_h505000_mbb+96.pt` | `8830a05362961467db239b50af73e8d721280d24c440138d44b2327f6f52a4a0` |
| `net1_h1440000_mbb+40.pt` | MAIN v8 (`v8`) | carried from `poker/v10/frozen/` | `861a29c294497686b15f4e6c1caa6cbd02a83a05d9de5375721373ad7f87c3c9` |
| `net1_h1440000_cont.js` | MAIN v8 export, fallback only (6 significant digits) | carried from `poker/v10/frozen/` | `98f0bbd2c6d1e5953878260330da778a8d3e27dc8382431177e61b5d2a10f0c5` |
| `net4_h14000_mbb+232.pt` | discrete TEST v1 (`discrete_v1`) | carried from `poker/v10/frozen/` | `b5c128477f9bc0b19167cc7641f29b1f6d2a8fe234471e43704d47bcf7de3f3c` |
| `../init/v10mix.pt` | V11-O1 init set, 6 state dicts (opt-in `--init-from v10mix`) | see below | `a24d4063f40ff44a4b2c99c964ebb10ac17ae192dba156c52652f8877b03b864` |

`v10_live_net3_h505000.pt` is the snapshot the MAIN tip was exported from: `poker/v10/export/net3_h505000_mbb+96.js` on `train/poker-v10` and `poker/runscript.js` on `main` @ `042dbe8` both hash to `9fb1d1cdee0b6443df60237be1ec913ff3e9e31449a191c594568f7ebefbb2fc`.

`init/v10mix.pt` order (net0..net5), all from `train/poker-v10` @ `b8fc33d7` `runs/full_4080_v10_rnnfold/`:

| Slot | Source | Why (docs/poker/PLAN_v11_pretrain_2026-10-31.md V11-O1) |
| --- | --- | --- |
| net0 | `snapshots/net3_h505000_mbb+96.pt` (LIVE) | live anchor |
| net1 | `snapshots/net2_h7755000_mbb+48.pt` | best on 5×H1-v7 (−113) |
| net2 | `latest.pt` `nets[2]` (20M) | best on mixed5 (+5,939) |
| net3 | `latest.pt` `nets[3]` (20M) | best 20M net on 5×H1-v7 (−387) |
| net4 | `latest.pt` `nets[5]` (20M) | diversity |
| net5 | `latest.pt` `nets[0]` (20M) | diversity |

`fixtures/v10_latest_pfsp.json` is the final v10 PFSP table from the same `latest.pt` (v10 trainer units, `sum_mbb` = Σ delta/10). It backs the V11-M4 equivalence test.
