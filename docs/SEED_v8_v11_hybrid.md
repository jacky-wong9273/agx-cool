# Seed — tank v8 / poker v11 hybrid

**Branch:** `seed/v8-v11-hybrid`  
**Fork point:** `main` `1c8454a29bfee27cfd47c4f5c4e2daf0f155b48e` (docs land of the MAIN v10 soft-watch FLIP KEEP→ROLLBACK, n=1021).  
**This pull request does not tip.** `tank/runscript.js` and `poker/runscript.js` match that main tip byte for byte.

New rewrite work branches from **this** seed:

| Next branch | Fork from | Do not fork from |
| --- | --- | --- |
| `train/tank-v8` | `seed/v8-v11-hybrid` | `train/tank-v8.7` … `train/tank-v8.12`, or the removed `tank/v8` … `tank/v8.7` trees |
| `train/poker-v11` | `seed/v8-v11-hybrid` | retired `2cd1a6a3640afb2639bbebe2ed301030fcc944bf` (Amendment B §5b, re-smoke #117). The branch was reset and does not hold that tree. |

The hybrid and the ~10k net rewrite are the next plan. They are not implemented here. No GPU job, no sbatch submit, no runscript edit.

## Read these first

- [docs/tank/FINDINGS_v8_superseded.md](tank/FINDINGS_v8_superseded.md) — why tank v8* is not a training base.
- [docs/poker/FINDINGS_v11_superseded.md](poker/FINDINGS_v11_superseded.md) — why poker v11 / Amendment B is not a training base.

Expert pick for tank, recorded in the tank note: **B**. Rules or the v5/v6/v7 teachers own path and stars. A net, if one is kept, owns combat and ability only. That split is a leave-off, not code on this branch.

## What this working tree still ships

| Path | Role |
| --- | --- |
| `tank/runscript.js` | MAIN held tip. sha256 `e2a26cd7c0db55b1f39bdbb3cefbedb4cfee486c4ef4cdaab57384371398d1d1`. The landing commit called these bytes the v8.6 `net_08` TEST tip. The file stays. It is not a training tree. |
| `poker/runscript.js` | MAIN v10 LIVE `net3_h505000_mbb+96`. sha256 `9fb1d1cdee0b6443df60237be1ec913ff3e9e31449a191c594568f7ebefbb2fc`. Platform version 10. Soft-watch recommends ROLLBACK. The tip stays LIVE until a separate Jacky tip-go. |
| `poker/v8`, `poker/v9`, `poker/v10` | Earlier poker code trees. Not v11 train spill. |
| `tank/baselines/`, `poker/baselines/` | Official study baselines. |
| `scripts/submit.sh` | Ship helper for a real tip. Do not post this seed. |

History on `train/tank-v8.*` is intact. Those branches still hold tank checkpoints, `runs/`, and consolidated `data/`. `train/poker-v11` was reset to this seed and does not hold `poker/v11/`, pilot `runs/`, or `data/poker/`. This seed does not merge the old corpora and does not re-import them.
