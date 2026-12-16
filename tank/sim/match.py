"""Run one match: four policies, the arena, faults, forfeits, the result.

A policy is any object with ``act(observation) -> packet``. It may raise: that latches the
seat (official text S2.2, S9). With ``budget`` the runner also latches a seat whose call
took longer than ``act_cpu_s`` or whose total reached ``seat_cpu_s`` before a call; the
policy reports the time of its last call in ``last_ms``. Times are multiplied by
``budget["scale"]`` first: the platform CPU factor is not known (see SIM_SPEC, "Unresolved").
"""

from __future__ import annotations

from .arena import Arena
from .rules import BUDGET


class Match:
    def __init__(self, seed: int, policies: list, *, map_size: int = 21, max_ticks: int = 1200, lives: int = 3,
                 variants: dict | None = None, record: bool = False, budget: dict | None = None, supply=None,
                 rows: list[str] | None = None):  # fmt: skip
        if len(policies) != 4:
            raise ValueError("four policies are required")
        self.arena = Arena(seed, map_size, max_ticks, lives, rows=rows, supply=supply, record=record, variants=variants)
        self.policies = policies
        self.budget = budget
        self.cpu_s = [0.0] * 4
        self.errors: list[tuple[int, int, str]] = []

    def step(self) -> bool:
        a = self.arena
        due = a.begin()
        packets = {}
        for seat in sorted(due):
            t = a.tanks[seat]
            if t.left:
                packets[seat] = None
                continue
            b = self.budget
            if b and self.cpu_s[seat] >= b.get("seat_cpu_s", BUDGET["seat_cpu_s"]):
                self._latch(seat, "seat CPU budget exhausted")
                packets[seat] = None
                continue
            p = self.policies[seat]
            try:
                packets[seat] = p.act(due[seat])
            except Exception as e:  # a strategy exception is a forfeit, never a crash of the match
                self._latch(seat, f"{type(e).__name__}: {e}")
                packets[seat] = None
                continue
            if b:
                used = getattr(p, "last_ms", 0.0) / 1000.0 * b.get("scale", 1.0)
                self.cpu_s[seat] += used
                if used > b.get("act_cpu_s", BUDGET["act_cpu_s"]):
                    self._latch(seat, "act() over its time limit")
                    packets[seat] = None
        return a.finish(packets)

    def _latch(self, seat: int, why: str) -> None:
        self.errors.append((self.arena.tick, seat, why))
        self.arena.forfeit(seat)

    def run(self) -> dict:
        while not self.step():
            pass
        out = self.arena.result()
        out["seed"] = self.arena.seed
        out["errors"] = [list(e) for e in self.errors]
        if self.budget:
            out["cpu_s"] = [round(c, 4) for c in self.cpu_s]
        return out


def play(seed: int, policies: list, **kw) -> dict:
    return Match(seed, policies, **kw).run()
