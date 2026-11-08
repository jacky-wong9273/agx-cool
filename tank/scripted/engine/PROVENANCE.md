# Frozen engine

This directory is the tank v8.12a platform engine, copied from `train/tank-v8.12` at `561ba1d` (`tank/v8/`). It is the evaluation instrument for the scripted line. Nothing here trains.

| File | Role |
| --- | --- |
| `sim.py` | `Match`: platform engine, cadence, vision, shells, pickups, standings |
| `arena.py` | map loading, including the 32 recorded platform maps |
| `ricochet.py` | platform shell geometry |
| `constants.py` | rules constants and the CPU budget numbers |
| `reward.py` | reward sheets `sim.py` imports (accounting only; the harness runs `place_only`) |
| `actions.py` | `sanitize_commands` and `fallback_act`, as the trainer applies them to scripted seats |
| `platform_maps.json` | the recorded maps |

The only edit is the import rewrite `tank.v8` → `tank.scripted.engine`. Comments that point at `docs/tank/v8/…` are upstream text and were left as is. `FROZEN.json` lists the upstream and local sha256 of every file. `tests/test_scripted.py` fails if a local file changes.

The bots in `../bots/` are byte copies of `tank/v8/frozen/` at the same commit: v5, v6, and v7 are tipped MAIN blobs (v7 is the live MAIN version 7, sha256 `f3cc65aa…`), and edge and hunter are the v8.2 league teachers.

## Freeze check

`python3 -m tank.scripted.freeze_check --tree <train/tank-v8.12 checkout> --seeds N` plays the gate's tables through both the trainer's `play_round` and `tank.scripted.harness.play`, and requires identical match seeds and identical per-seat place, score, stars, kills, deaths, lives, shots, final hp, alive ticks, and loadout. Results are in `docs/tank/traces/sc1_2026-11-05.json`.

rusher, sniper, and ambusher call `Math.random`, which the trainer's bridge left unseeded, so their matches never replayed. The scripted bridge seeds each seat's `Math.random` from (match seed, seat). That is the one intended difference from the trainer, and it does not touch deterministic bots.
