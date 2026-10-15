# Frozen league slots v5 and v6

The repository does not contain tank bots named v5 or v6. Posted history stops
at agx version 3 (H1.0.x shield). The current `dev` rule bot is H1.0.z cloak,
the tip-v4 candidate, and it is not posted.

These two files are byte-for-byte snapshots used as the league's frozen
opponents:

| Slot | File | Source | Loadout |
| --- | --- | --- | --- |
| v5 | `v5.js` | `origin/main:tank/runscript.js` (H1.0.x shield, agx version 3) | shield |
| v6 | `v6.js` | `dev:tank/runscript.js` at the branch point (H1.0.z cloak Ambush) | cloak |

`tank/runscript.js` itself is not modified. If Jacky has different v5/v6
sources, replace these two files only. The bridge loads whatever `act(o)`
they define.
