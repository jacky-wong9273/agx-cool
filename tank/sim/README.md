# tank/sim — the tank simulator written from the official text

Built from zero from https://agx.cool/docs/tank.en.md (copy and hashes in
`docs/tank/official/`), section 13 "Building a simulator" first. It shares no code with
`tank/scripted/engine/`, which is the frozen v8 engine and stays where it is as the
historical reference of the scripted line. The v10 pipeline (`tank/v10/`) uses only this
package.

| File | What it is |
|---|---|
| `rules.py` | constants of section 4 |
| `mapgen.py` | seeded map and spawn cells |
| `packet.py` | packet validation of section 7 |
| `arena.py` | the state machine: `begin()` freezes observations, `finish(packets)` runs the tick |
| `match.py` | four policies, faults, forfeits, time budget, result |
| `host.js`, `jshost.py` | JavaScript strategies as policies, one vm context per seat; contexts can be kept and re-bound between matches, and several calls sent in one round trip (used by `tank/v10`) |
| `parity.py` | differential against official replays and exports; knockout runs |
| `conformance.py` | the two example strategies of section 11 |
| `corpus.py` | reads the official corpus out of this repository's history |
| `exports.py` | official own-seat exports: map, spawn, format, solo replay of the seat's own mechanics; respawn cells, shell order, strategy files against their recorded packets |
| `ledger.json` | every rule with its status (confirmed, data, text, choice, unreachable, external), evidence and tests |
| `validate.py` | runs every check against official material; `--stamp` writes `VALIDATED.json` |
| `stamp.py`, `VALIDATED.json` | hash of the engine files and what was reproduced with exactly that engine; the v10 preflight requires it |
| `tests/` | 169 tests; `python3 -m tank.sim.tests.run` |

What is confirmed, what is a choice and what is unresolved: `docs/tank/SIM_SPEC.md` and `ledger.json`.

After any edit to `arena.py`, `host.js`, `jshost.py`, `mapgen.py`, `match.py`, `packet.py` or `rules.py`, two tests fail
and the v10 preflight refuses until the engine is validated again:

```
python3 -m tank.sim.validate --out docs/tank/traces/<folder> --fetch --stamp
```

```
python3 -m tank.sim.tests.run --out sim_tests.json
python3 -m tank.sim.corpus --out /tmp/tank_corpus
python3 -m tank.sim.parity --corpus /tmp/tank_corpus/docs/tank/traces/platform --out sim_parity.json
python3 -m tank.sim.parity --corpus /tmp/tank_corpus/docs/tank/traces/platform --knockouts --out sim_knockouts.json
python3 -m tank.sim.conformance --out sim_conformance_s11.json
python3 -m tank.sim.exports --mutations --out sim_exports.json
```
