# INTENT — Tank v8.11 parallel trunks + trunk-isolated reward (Jacky GO 2026-10-23)

**Status:** LOCKED (Jacky GO via Tank Game Expert 2026-10-23 Asia/Hong_Kong).  
**Base:** `train/tank-v8.10` @ `5c76e212` (#100 path-farther dial).  
**Target after land:** `train/tank-v8.11` (PA lands after AD HARD-BLOCK PASS).  
**Tip:** late TEST only after `tip.json` + AD HARD-BLOCK PASS + Jacky tip go. **Not MAIN.** Soft hold live tip / `--full` until PASS + land + Jacky cold.

## Why (Expert mid-nets dig r43000 / r44000 / r45000)
- Farm ~45% of spawns / ~35% theo; first★ late; path pays without pickup.
- Pierce/cloak ability idle; ~90% wasted shots (waste reward 0); own_bomb ~19% deaths (self_bomb was 0).
- 2/3 matches end early via attrition. Combat-diverted PPO, not dead PPO.
- v8.10 path-Δ + mid-zero β dial targeted a different failure; v8.11 replaces the sheet and arch for this dig.

## Architecture (feedforward; keep no RNN)

### Term A — Shared encoder + three parallel trunks
- Map features feed **move / shoot / ability in parallel** (no sequential ability trunk).
- Prefer **one shared encoder + three trunks** (not three full nets).
- Move + shoot get an extra input: **ability-on** — binary `1` while any effect is up, else `0`. Document feature index in TRAINING.md. (Remaining/max ticks is optional later; v8.11 locks binary.)
- Ability trunk: **no forward pass while ability on CD**; action **masked**; never sample stale ability logits.
- **Three GAE / advantage streams** matching trunk rewards. **No** shared value head trained on summed trunk reward (that re-couples the isolation).

### Term R — Repair auto (repair loadout only)
- If seat loadout is repair and `hp < 3` and ability ready: **force repair** as an env / forced action (not sampled from the ability net).
- Shield / boost / cloak / pierce seats: ability net as usual (same active formula).
- Non-repair seats never get this force path.

## Reward (trunk-isolated; no dense points-rank; no universal triple copy)

### Term M — Move trunk
| Signal | Pay |
|--------|-----|
| Star pickup | +2 |
| Life loss stepped | life1 −0.25, life2 −0.75, life3 −1 (**−2 total**) |
| Invalid move (wall / edge) | **−0.5** |
| Repair kit (gain hp, **not** ability-forced) | +(2.5 − hp_before) |
| Grass idle | +0.5 − 0.5·e^{t/50} |
| Idle | −0.05 / tick **except** if in grass **OR** path Δ closer this tick |
| Empty wave (50 ticks) | **−1** if alive and **no kill ∧ no star ∧ no kit** this wave |
| Path Δ (open-tile walk to live star else map center) | α **+0.04** closer / β **−0.06** farther; **Δ only**; **no mid-zero β dial**; **no path wave cap** (Jacky flat α/β) |

- **No** ability-idle on move.
- Optional share (Jacky OK, implement): while effect up, move also gets **half** of the active additives that fire that tick: +1 per star / +1.5 per kill (half of ability’s +2★ / +3kill). Ability still books full +2★ / +3kill on its trunk. Document booking so stars/kills during effect are not double-counted incorrectly on move beyond this half share.

### Term S — Shoot trunk
| Signal | Pay |
|--------|-----|
| Kill | +3 |
| Breakable | +0.05 |
| Own ricochet self-hit | −3 (own bullet only; not enemy bomb) |
| Rival-hit chip | **none** (no +1) |

### Term B — Ability trunk (shield / boost / cloak / pierce)
| Signal | Pay |
|--------|-----|
| Ability idle | −0.2·e^{t/50} — **ability trunk only** |
| Active while effect up | −2 + 2/star + 3/kill |

## Ops (keep)
- Sample cadence: ≤1/100 first 1k rounds then **1/1k**; `--sample-every 0` off; positive N override. Keep `train.sbatch` materialized (non-symlink).
- Materialized `tank/v8` (no git/fs symlinks).
- `v810_eval_due` / tip late-block semantics: tip artifact idle until late `tip.json`; do not invent early tip.
- Stack PR onto `train/tank-v8.10`; PA creates / lands `train/tank-v8.11` after HARD-BLOCK PASS.

## Docs
- why/what citing r43000 / r44000 / r45000 dig findings.
- Feature layout: ability-on index; trunk isolation; repair force path.
- Update `docs/tank/v8/TRAINING.md`, `README.md`, `docs/tank/REPORT.md` as needed.

## HARD-BLOCK gates (AD before PA land)
1. Terms A/R/M/S/B encoded; unit tests for **sign, trigger, and opposite** on each new reward and on ability skip-on-CD / repair force.
2. Path: α/β = 0.04/0.06, Δ-only, mid-zero constants **removed or unused**, no wave path cap.
3. Ability-idle booked **only** on ability trunk; invalid move −0.5; empty-wave −1 with kit exclude; idle exempt grass ∪ path-closer.
4. Three advantage streams verified (no summed-reward V coupling).
5. Repair force only on repair loadout; other loadouts unchanged.
6. Sample cadence + materialized sbatch still present.
7. Tip late-block / `v810_eval_due` (or v8.11 successor) untouched for early tip invent.
8. `python3 -m unittest tank.v8.tests.test_v8` exit 0.

## Success
Draft PR into `train/tank-v8.10`. AD HARD-BLOCK → PA land `train/tank-v8.11` → Jacky cold `--full` → Expert soft-watch. Soft hold live tip/--full until then. No MAIN tip.
