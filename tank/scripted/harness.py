"""Slim match runner for the scripted line: the frozen v8.12a engine and a node bridge, no trainer.

One match is ``play(bridge, bots, src)``. It reproduces the held-eval path of
``tank.v8.train.play_round`` (``--full``: platform engine, platform maps,
platform shell rules, 1200 ticks) for scripted seats only:

* the match seed is ``Random(src).randrange(1 << 30)``, so a ``src`` names the
  same map, spawns and pickups as in ``tank.v8.gate_v7``;
* every seat starts on shield and takes its module's first-call ``loadout``;
* a reply that throws, is not ok, or has no commands is ``fallback_act``
  (one wait); commands pass ``sanitize_commands``;
* one difference: each seat's ``Math.random`` is seeded from (match seed,
  seat), so rusher, sniper and ambusher replay exactly (the trainer left
  them unseeded). Deterministic modules match the trainer bit for bit.

The reward sheet is ``place_only``. Rewards are accounting only; physics,
cadence and standings do not read them (``tests`` replays gate seeds through
both paths and requires identical outcomes).

``Pool`` runs tasks over spawn workers, each with its own bridge.
"""

from __future__ import annotations

import bisect
import hashlib
import json
import math
import multiprocessing as mp
import os
import random
import subprocess
import time
from dataclasses import dataclass, field
from pathlib import Path

from tank.scripted.engine.actions import fallback_act, sanitize_commands
from tank.scripted.engine.constants import LOADOUTS, MAX_TICKS
from tank.scripted.engine.sim import Match

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
BRIDGE = HERE / "bridge.js"
REWARD_MODE = "place_only"


@dataclass(frozen=True)
class Bot:
    """A seat's module. ``params`` is a sorted tuple of (name, value) pairs for ``__SC_PARAMS``."""

    name: str
    file: str
    params: tuple = ()

    @property
    def key(self) -> tuple:
        return (self.file, self.params)

    def with_params(self, name: str, params: dict | None) -> "Bot":
        return Bot(name, self.file, tuple(sorted((params or {}).items())))


def match_seed(src: int) -> int:
    return random.Random(src).randrange(1 << 30)


class Bridge:
    """One node process. A slot is one (module, params, copy) so two seats never share module state."""

    def __init__(self) -> None:
        self.proc = subprocess.Popen(
            ["node", str(BRIDGE)], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True, bufsize=1
        )
        self.slots: dict[tuple, str] = {}

    def _rpc(self, msg: dict) -> dict:
        self.proc.stdin.write(json.dumps(msg, separators=(",", ":")) + "\n")
        self.proc.stdin.flush()
        line = self.proc.stdout.readline()
        if not line:
            raise RuntimeError("bridge closed")
        return json.loads(line)

    def slot(self, bot: Bot, copy: int) -> str:
        k = (bot.key, copy)
        if k not in self.slots:
            sid = str(len(self.slots))
            res = self._rpc({"op": "load", "slot": sid, "file": bot.file, "params": dict(bot.params) or None})
            if not res.get("ok"):
                raise RuntimeError(f"load {bot.name}: {res.get('error')}")
            self.slots[k] = sid
        return self.slots[k]

    def make_room(self, n: int, limit: int = 400) -> None:
        """Tuning loads a new parameter set per candidate; restart before the slot table grows past ``limit``."""
        if len(self.slots) + n > limit:
            self.close()
            self.__init__()

    def reset(self, sid: str, seed: int | None = None) -> None:
        res = self._rpc({"op": "reset", "slot": sid, "seed": seed})
        if not res.get("ok"):
            raise RuntimeError(f"reset {sid}: {res.get('error')}")

    def act(self, sid: str, obs: dict) -> tuple[dict | None, bool, dict]:
        res = self._rpc({"op": "act", "slot": sid, "obs": {k: v for k, v in obs.items() if not k.startswith("_")}})
        if not res.get("ok"):
            return None, bool(res.get("err")), {}
        meta = {
            "approach_fires": int(res.get("approachFires") or 0),
            "approach_decisions": int(res.get("approachDecisions") or 0),
            "bank_decisions": int(res.get("bankDecisions") or 0),
            "bank_star2": int(res.get("bankStar2") or 0),
            "bank_close": int(res.get("bankClose") or 0),
            "bank_star3": int(res.get("bankStar3") or 0),
            "bank_close3": int(res.get("bankClose3") or 0),
            "post_death_idle": int(res.get("postDeathIdle") or 0),
            "long_star_takes": int(res.get("longStarTakes") or 0),
            "early_window_returns": int(res.get("earlyWindowReturns") or 0),
            "early_window_suppressed": int(res.get("earlyWindowSuppressed") or 0),
            "early_window_mismatch": int(res.get("earlyWindowMismatch") or 0),
            "banked_floor_loosen": int(res.get("bankedFloorLoosen") or 0),
            "banked_shoot_returns": int(res.get("bankedShootReturns") or 0),
            "low_retreat_entries": int(res.get("lowRetreatEntries") or 0),
            "low_retreat_kit": int(res.get("lowRetreatKit") or 0),
            "low_retreat_aim": int(res.get("lowRetreatAim") or 0),
            "low_retreat_flee": int(res.get("lowRetreatFlee") or 0),
            "low_retreat_fall": int(res.get("lowRetreatFall") or 0),
            "shield_lined_skipped": int(res.get("shieldLinedSkipped") or 0),
            "shield_lined_fired": int(res.get("shieldLinedFired") or 0),
            "shield_lined_best": int(res.get("shieldLinedBest") or 0),
            "cover_seek_attempts": int(res.get("coverSeekAttempts") or 0),
            "cover_seek_steps": int(res.get("coverSeekSteps") or 0),
            "lined_in_hold_decisions": int(res.get("linedInHoldDecisions") or 0),
            "lined_in_hold_move_decisions": int(res.get("linedInHoldMoveDecisions") or 0),
            "lined_in_hold_go_ticks": int(res.get("linedInHoldGoTicks") or 0),
            "skill_hp2_gates": int(res.get("skillHp2Gates") or 0),
            "skill_hp2_casts": int(res.get("skillHp2Casts") or 0),
            "skill_rival_mid_fired": int(res.get("skillRivalMidFired") or 0),
            "skill_rival_mid_refused": int(res.get("skillRivalMidRefused") or 0),
            "skill_rival_mid_swallowed": int(res.get("skillRivalMidSwallowed") or 0),
            "skill_line_mid_gates": int(res.get("skillLineMidGates") or 0),
            "skill_line_mid_casts": int(res.get("skillLineMidCasts") or 0),
            "go_for_issues": int(res.get("goForIssues") or 0),
            "go_for_steps": int(res.get("goForSteps") or 0),
            "go_for_double": int(res.get("goForDouble") or 0),
            "step_issues": int(res.get("stepIssues") or 0),
            "step_steps": int(res.get("stepSteps") or 0),
            "step_double": int(res.get("stepDouble") or 0),
            "fire_band_gates": int(res.get("fireBandGates") or 0),
            "fire_band_fired": int(res.get("fireBandFired") or 0),
            "fire_band_refused": int(res.get("fireBandRefused") or 0),
            "fire_band_mismatch": int(res.get("fireBandMismatch") or 0),
            "threat_look_seen": int(res.get("threatLookSeen") or 0),
            "threat_look_casts": int(res.get("threatLookCasts") or 0),
            "threat_look_dodges": int(res.get("threatLookDodges") or 0),
            "threat_r_wide": int(res.get("threatRWide") or 0),
            "threat_r_seen": int(res.get("threatRSeen") or 0),
            "threat_r_casts": int(res.get("threatRCasts") or 0),
            "threat_r_dodges": int(res.get("threatRDodges") or 0),
            "threat_r_refused": int(res.get("threatRRefused") or 0),
            "threat_r_mismatch": int(res.get("threatRMismatch") or 0),
            "dodge_shield_would": int(res.get("dodgeShieldWould") or 0),
            "dodge_shield_returns": int(res.get("dodgeShieldReturns") or 0),
            "dodge_shield_refused": int(res.get("dodgeShieldRefused") or 0),
            "dodge_shield_mismatch": int(res.get("dodgeShieldMismatch") or 0),
            "dodge_returns": int(res.get("dodgeReturns") or 0),
            "incoming_calls": int(res.get("incomingCalls") or 0),
            "dodge_would": int(res.get("dodgeWould") or 0),
            "dodge_refused": int(res.get("dodgeRefused") or 0),
            "dodge_naked_would": int(res.get("dodgeNakedWould") or 0),
            "dodge_naked_refused": int(res.get("dodgeNakedRefused") or 0),
            "dodge_mismatch": int(res.get("dodgeMismatch") or 0),
            "skill_threat_fired": int(res.get("skillThreatFired") or 0),
            "skill_threat_refused": int(res.get("skillThreatRefused") or 0),
            "skill_threat_swallowed": int(res.get("skillThreatSwallowed") or 0),
            "guard_lined_skipped": int(res.get("guardLinedSkipped") or 0),
            "guard_lined_best": int(res.get("guardLinedBest") or 0),
            "guard_lined_refused": int(res.get("guardLinedRefused") or 0),
            "guard_lined_fired": int(res.get("guardLinedFired") or 0),
            "guard_lined_blank": int(res.get("guardLinedBlank") or 0),
            "guard_lined_redirect": int(res.get("guardLinedRedirect") or 0),
            "guard_lined_mismatch": int(res.get("guardLinedMismatch") or 0),
            "fire_cd2_early": int(res.get("fireCd2Early") or 0),
            "fire_cd2_would": int(res.get("fireCd2Would") or 0),
            "fire_cd2_blank": int(res.get("fireCd2Blank") or 0),
            "fire_cd2_fired": int(res.get("fireCd2Fired") or 0),
            "fire_cd2_mismatch": int(res.get("fireCd2Mismatch") or 0),
            "ammo1_early": int(res.get("ammo1Early") or 0),
            "ammo1_would": int(res.get("ammo1Would") or 0),
            "ammo1_blank": int(res.get("ammo1Blank") or 0),
            "ammo1_fired": int(res.get("ammo1Fired") or 0),
            "ammo1_mismatch": int(res.get("ammo1Mismatch") or 0),
            "pre_star_kit": int(res.get("preStarKit") or 0),
            "ammo_chase_1": int(res.get("ammoChase1") or 0),
            "ammo_long_take": int(res.get("ammoLongTake") or 0),
            "ammo_long_refuse": int(res.get("ammoLongRefuse") or 0),
            "post_star_kit_hp2": int(res.get("postStarKitHp2") or 0),
            "kit_long_take": int(res.get("kitLongTake") or 0),
            "kit_long_refuse": int(res.get("kitLongRefuse") or 0),
            "kit_short_take": int(res.get("kitShortTake") or 0),
            "kit_band_mismatch": int(res.get("kitBandMismatch") or 0),
            "sc41_exit": int(res.get("sc41Exit") or 0),
            "sc41_star_hold": int(res.get("sc41StarHold") or 0),
            "sc42_exit": int(res.get("sc42Exit") or 0),
            "sc42_banked_suppress": int(res.get("sc42BankedSuppress") or 0),
            "sc42_star_hold": int(res.get("sc42StarHold") or 0),
            "sc47_predicate": int(res.get("sc47Predicate") or 0),
            "sc47_star_skip": int(res.get("sc47StarSkip") or 0),
            "sc47_hold_skip": int(res.get("sc47HoldSkip") or 0),
            "sc47_cover_skip": int(res.get("sc47CoverSkip") or 0),
            "sc47_leave_take": int(res.get("sc47LeaveTake") or 0),
            "sc49_predicate": int(res.get("sc49Predicate") or 0),
            "sc49_fire_tail": int(res.get("sc49FireTail") or 0),
            "sc49_leave_take": int(res.get("sc49LeaveTake") or 0),
            "sc49_hold_take": int(res.get("sc49HoldTake") or 0),
            "sc50_predicate": int(res.get("sc50Predicate") or 0),
            "sc50_reroute": int(res.get("sc50Reroute") or 0),
            "sc50_dead_end": int(res.get("sc50DeadEnd") or 0),
            "sc50_leave_take": int(res.get("sc50LeaveTake") or 0),
            "sc50_hold_take": int(res.get("sc50HoldTake") or 0),
            "sc50_fire_skip": int(res.get("sc50FireSkip") or 0),
            "route_calls": int(res.get("routeCalls") or 0),
            "route_bfs": int(res.get("routeBfs") or 0),
            "route_dijkstra": int(res.get("routeDijkstra") or 0),
            "route_split": int(res.get("routeSplit") or 0),
            "route_dir_split": int(res.get("routeDirSplit") or 0),
            "skill_gates": int(res.get("skillGates") or 0),
            "skill_queued": int(res.get("skillQueued") or 0),
            "skill_swallowed": int(res.get("skillSwallowed") or 0),
            "skill_multi": int(res.get("skillMulti") or 0),
            "skill_multi_queued": int(res.get("skillMultiQueued") or 0),
            "skill_multi_swallowed": int(res.get("skillMultiSwallowed") or 0),
            "skill_cast_mismatch": int(res.get("skillCastMismatch") or 0),
            "early_hold_take": int(res.get("earlyHoldTake") or 0),
            "early_hold_star_skip": int(res.get("earlyHoldStarSkip") or 0),
            "early_hold_kit_skip": int(res.get("earlyHoldKitSkip") or 0),
            "early_hold_line_skip": int(res.get("earlyHoldLineSkip") or 0),
            "early_hold_cover_skip": int(res.get("earlyHoldCoverSkip") or 0),
            "early_hold_leave": int(res.get("earlyHoldLeave") or 0),
        }
        return res.get("out"), False, meta

    def close(self) -> None:
        try:
            self.proc.stdin.write(json.dumps({"op": "close"}) + "\n")
            self.proc.stdin.flush()
            self.proc.wait(timeout=2)
        except Exception:
            self.proc.kill()
        for fh in (self.proc.stdin, self.proc.stdout):
            try:
                fh.close()
            except Exception:
                pass


# Same cell the live sc1 traces use: floor(center) on a 21-map is [10, 10].
EARLY_NAKED_CENTER = (10, 10)


def hold_observation(obs: dict) -> bool:
    """The sc48 early-hold gate, read from the observation on both sides.

    Shield down, skill cooldown above 0, tick below 400, and Chebyshev
    distance from the hull cell to floor(center) at most 4. Stars are not
    part of the predicate. A false read leaves the command out of hold_cmd_hash.
    """
    me = obs.get("me") or {}
    effects = me.get("effects") or {}
    if effects.get("shield"):
        return False
    try:
        skill_cd = float(me.get("skillCd") or 0)
        tick = float(obs.get("tick") or 0)
        cell = me.get("cell") or [None, None]
        center = obs.get("center") or [None, None]
        cx = math.floor(float(center[0]))
        cy = math.floor(float(center[1]))
        x = int(cell[0])
        y = int(cell[1])
    except (TypeError, ValueError, IndexError):
        return False
    if not skill_cd > 0 or not tick < 400:
        return False
    return max(abs(x - cx), abs(y - cy)) <= 4


def early_cd_lineavoid_state(obs: dict) -> bool:
    """Observation clause of the sc50 early cooldown line-avoid gate, on both sides.

    Shield down, skill cooldown above 0, tick below 400, and Chebyshev
    distance from the hull cell to floor(center) at most 4. Stars and hp are
    not part of the predicate. sc1 has no switch, so the same ticks still
    enter ``lineavoid_cmd_hash``. A count assignment does not select the tick.
    """
    return hold_observation(obs)


def early_naked_snapshot(prev: dict | None) -> bool:
    """First-death last-alive row from the weak-round definition.

    Tick is the last decision before ``deaths`` increases. Flag when that
    decision has tick < 400, hp 1, shieldHp 0, stars 0, and Chebyshev distance
    at most 4 from cell [10, 10].
    """
    if not prev:
        return False
    cell = prev.get("cell")
    if not cell or len(cell) < 2:
        return False
    cheb = max(abs(int(cell[0]) - EARLY_NAKED_CENTER[0]), abs(int(cell[1]) - EARLY_NAKED_CENTER[1]))
    return bool(
        prev["tick"] < 400
        and prev["hp"] == 1
        and prev["shieldHp"] == 0
        and prev["stars"] == 0
        and cheb <= 4
    )


class EarlyNaked:
    """Score a seat's first death from the observation stream, not the respawn row.

    ``stars_at_first_death`` is the star count on that same pre-death decision.
    It is accounting for the dig. It does not change the early-naked flag or any command.
    """

    def __init__(self) -> None:
        self.last: dict | None = None
        self.done = False
        self.flag = False
        self.stars_at_first_death: int | None = None
        self.ammo_at_first_death: int | None = None
        self.skill_cd_at_first_death: int | None = None
        self.ammo_at_death_sum = 0
        self.ammo_at_death_n = 0
        self.skill_cd_at_death_sum = 0
        self.skill_cd_at_death_n = 0

    def _ammo(self) -> None:
        if not self.last or self.last.get("ammo") is None:
            return
        self.ammo_at_death_sum += int(self.last["ammo"])
        self.ammo_at_death_n += 1

    def _skill_cd(self) -> None:
        if not self.last or self.last.get("skillCd") is None:
            return
        self.skill_cd_at_death_sum += int(self.last["skillCd"])
        self.skill_cd_at_death_n += 1

    def _mark(self) -> None:
        self.done = True
        self.flag = early_naked_snapshot(self.last)
        self.stars_at_first_death = int(self.last["stars"])
        if self.last.get("ammo") is not None:
            self.ammo_at_first_death = int(self.last["ammo"])
        if self.last.get("skillCd") is not None:
            self.skill_cd_at_first_death = int(self.last["skillCd"])

    def see(self, obs: dict) -> None:
        me = obs["me"]
        if self.last is not None and me["deaths"] > self.last["deaths"]:
            self._ammo()
            self._skill_cd()
            if not self.done:
                self._mark()
        self.last = {
            "tick": obs["tick"],
            "hp": me["hp"],
            "shieldHp": me["shieldHp"],
            "stars": me["stars"],
            "cell": me.get("cell"),
            "deaths": me["deaths"],
            "ammo": me.get("ammo"),
            "skillCd": me.get("skillCd"),
        }

    def finish(self, deaths: int) -> None:
        if self.last is not None and deaths > self.last["deaths"]:
            self._ammo()
            self._skill_cd()
            if not self.done:
                self._mark()


DIRS8 = ((0, -1), (1, -1), (1, 0), (1, 1), (0, 1), (-1, 1), (-1, 0), (-1, -1))
AIM_R = 5
AIM_LOSS_TICKS = 6
AIM_PRESHOT_TICKS = 12


def _solid(rows, x: int, y: int) -> bool:
    if y < 0 or y >= len(rows) or x < 0 or x >= len(rows[y]):
        return True
    return rows[y][x] in "sbm"


def shot_dir(rows, a, b) -> int:
    """sc1 ``shotDir``: direction 0..7 of a clear straight shot from cell a to cell b, or -1."""
    dx, dy = int(b[0]) - int(a[0]), int(b[1]) - int(a[1])
    if (not dx and not dy) or (dx and dy and abs(dx) != abs(dy)):
        return -1
    sx, sy = (dx > 0) - (dx < 0), (dy > 0) - (dy < 0)
    n = max(abs(dx), abs(dy))
    for i in range(1, n + 1):
        x, y = int(a[0]) + sx * i, int(a[1]) + sy * i
        if i < n and _solid(rows, x, y):
            return -1
        if sx and sy and _solid(rows, x - sx, y) and _solid(rows, x, y - sy):
            return -1
    return DIRS8.index((sx, sy))


def shell_incoming(obs: dict, look: int = 14, radius: float = 0.449) -> bool:
    """sc1 ``incoming`` at its default threatLook and threatR."""
    me = obs["me"]
    cx, cy = me["cell"][0] + 0.5, me["cell"][1] + 0.5
    for s in obs.get("shells") or []:
        if s[3] == me["seat"]:
            continue
        dx, dy = DIRS8[int(s[2])]
        for k in range(look + 1):
            if abs(s[0] + dx * k * 0.5 - cx) < radius and abs(s[1] + dy * k * 0.5 - cy) < radius:
                return True
    return False


class AimedLine:
    """Counter-only readout for the aimed-line shape. It never reads or writes commands.

    A naked-cooldown decision has no shield effect, shieldHp 0, skillCd > 0 and no
    spawn guard. It is aimed when a visible rival within Chebyshev ``AIM_R`` has a
    clear ``shot_dir`` onto our cell and its turret already equals that direction;
    lined-only when such a rival has the line but another turret. A decision at tick
    t is followed by an hp loss when hp drops or deaths rise at a tick in
    [t, t + AIM_LOSS_TICKS). An hp loss at tick L has a pre-shot window when an aimed
    decision with no incoming shell sits at a tick in (L - AIM_PRESHOT_TICKS, L].
    """

    def __init__(self) -> None:
        self.decisions = 0
        self.aimed_any = 0
        self.lined_any = 0
        self.exposed_near = 0
        self.events: list[tuple[int, int, bool]] = []
        self.loss_ticks: list[int] = []
        self._hp: int | None = None
        self._deaths: int | None = None

    @staticmethod
    def _onto(rows, rivals, cell) -> tuple[bool, bool]:
        aimed = lined = False
        for r in rivals:
            rc = r["cell"]
            if max(abs(rc[0] - cell[0]), abs(rc[1] - cell[1])) > AIM_R:
                continue
            d = shot_dir(rows, rc, cell)
            if d < 0:
                continue
            lined = True
            if r.get("turret") == d:
                aimed = True
        return aimed, lined

    def see(self, obs: dict) -> None:
        self.decisions += 1
        me = obs["me"]
        ef = me.get("effects") or {}
        rows = obs.get("_map") or obs.get("map") or []
        rivals = obs.get("rivals") or []
        cell = me["cell"]
        aimed, lined = self._onto(rows, rivals, cell)
        self.aimed_any += aimed
        self.lined_any += lined
        if "shield" in ef or "spawn_guard" in ef or me.get("shieldHp") or not me.get("skillCd"):
            return
        if aimed or any(
            self._onto(rows, rivals, (cell[0] + dx, cell[1] + dy))[0] for dx, dy in ((0, -1), (1, 0), (0, 1), (-1, 0))
        ):
            self.exposed_near += 1
        kind = 2 if aimed else 1 if lined else 0
        self.events.append((int(obs["tick"]), kind, bool(aimed and not shell_incoming(obs))))

    def after_tick(self, tank, tick: int) -> None:
        hp, deaths = int(tank.hp), int(tank.deaths)
        if self._hp is not None and (deaths > self._deaths or (deaths == self._deaths and hp < self._hp)):
            self.loss_ticks.append(int(tick))
        self._hp, self._deaths = hp, deaths

    def summary(self) -> dict:
        losses = self.loss_ticks
        n = [0, 0, 0]
        hit = [0, 0, 0]
        for t, kind, _ in self.events:
            n[kind] += 1
            i = bisect.bisect_left(losses, t)
            if i < len(losses) and losses[i] < t + AIM_LOSS_TICKS:
                hit[kind] += 1
        pre = [t for t, kind, p in self.events if p]
        aimed_ticks = [t for t, kind, _ in self.events if kind == 2]

        def window(ticks, loss):
            i = bisect.bisect_right(ticks, loss)
            return i > 0 and ticks[i - 1] > loss - AIM_PRESHOT_TICKS

        return {
            "aim_decisions": self.decisions,
            "aim_aimed_any": self.aimed_any,
            "aim_lined_any": self.lined_any,
            "aim_exposed_near": self.exposed_near,
            "aim_naked_cd": sum(n),
            "aim_naked_clear": n[0],
            "aim_lined_only": n[1],
            "aim_aimed": n[2],
            "aim_loss_clear": hit[0],
            "aim_loss_lined_only": hit[1],
            "aim_loss_aimed": hit[2],
            "hp_losses": len(losses),
            "hp_losses_preshot": sum(1 for loss in losses if window(pre, loss)),
            "hp_losses_aimed_window": sum(1 for loss in losses if window(aimed_ticks, loss)),
            "first_hp_loss_tick": losses[0] if losses else None,
        }


def banked_cd_state(obs: dict) -> bool:
    """State clause of the sc47 banked-CD leave predicate.

    The candidate switch is ``P.bankedCdLeave``. This reads the observation
    fields the gate reads: ``(stars|0) >= 1``, shield down, and ``skillCd > 0``.
    sc1 has no switch, so the same ticks still enter ``leave_cmd_hash`` and the
    two hashes compare. A count assignment does not select the tick.
    """
    me = obs.get("me") or {}
    effects = me.get("effects") or {}
    if effects.get("shield"):
        return False
    try:
        stars = int(me.get("stars") or 0)
    except (TypeError, ValueError):
        stars = 0
    try:
        skill = float(me.get("skillCd") or 0)
    except (TypeError, ValueError):
        skill = 0.0
    return stars >= 1 and skill > 0


def naked_cd_nofire_state(obs: dict) -> bool:
    """Observation clause of the sc49 naked-CD no-fire gate, on both sides.

    Shield down, skill cooldown above 0, ``(hp|0) <= 1``, tick below 400, and
    Chebyshev distance from the hull cell to ``floor(center)`` at most 4.
    Stars are not part of the predicate. sc1 has no switch, so the same ticks
    still enter ``nofire_cmd_hash``. A count assignment does not select the tick.
    """
    me = obs.get("me") or {}
    effects = me.get("effects") or {}
    if effects.get("shield"):
        return False
    try:
        skill = float(me.get("skillCd") or 0)
        tick = float(obs.get("tick") or 0)
        hp = int(float(me.get("hp") or 0))
        cell = me.get("cell") or [None, None]
        center = obs.get("center") or [None, None]
        cx = math.floor(float(center[0]))
        cy = math.floor(float(center[1]))
        x = int(cell[0])
        y = int(cell[1])
    except (TypeError, ValueError, IndexError):
        return False
    if not skill > 0 or hp > 1 or not tick < 400:
        return False
    return max(abs(x - cx), abs(y - cy)) <= 4


def aim_wait_length(out) -> int:
    """How many ``wait`` commands this decision already queued.

    ``aimOrWait`` is the only ``me.wait`` in sc1. It pushes ``P.waitTicks``
    wait commands, or none when it aims. This count is the idle length.
    It reads the returned list and does not rewrite it.
    """
    if not isinstance(out, dict):
        return 0
    commands = out.get("commands")
    if not isinstance(commands, list):
        return 0
    n = 0
    for cmd in commands:
        if isinstance(cmd, dict) and cmd.get("type") == "wait":
            n += 1
    return n


def play(bridge: Bridge, bots: list[Bot], src: int, ticks: int = MAX_TICKS, record: tuple = ()) -> dict:
    """Play one 4-seat match. ``record`` lists seats whose observations are returned."""
    seed = match_seed(src)
    m = Match(
        seed=seed,
        map_name="platform",
        max_ticks=ticks,
        reward_mode=REWARD_MODE,
        loadouts=["shield"] * 4,
        rules="official",
        shell_rules="platform",
        engine="platform",
    )
    bridge.make_room(len(bots))
    seen: dict[tuple, int] = {}
    sids = []
    for b in bots:
        c = seen.get(b.key, 0)
        seen[b.key] = c + 1
        sids.append(bridge.slot(b, c))
    for seat, sid in enumerate(sids):
        bridge.reset(sid, (seed * 4 + seat) & 0xFFFFFFFF)
    errors = [0] * 4
    calls = [0] * 4
    fallbacks = [0] * 4
    approach_fires = [0] * 4
    approach_decisions = [0] * 4
    bank_decisions = [0] * 4
    bank_star2 = [0] * 4
    bank_close = [0] * 4
    bank_star3 = [0] * 4
    bank_close3 = [0] * 4
    post_death_idle = [0] * 4
    long_star_takes = [0] * 4
    early_window_returns = [0] * 4
    early_window_suppressed = [0] * 4
    early_window_mismatch = [0] * 4
    banked_floor_loosen = [0] * 4
    banked_shoot_returns = [0] * 4
    low_retreat_entries = [0] * 4
    low_retreat_kit = [0] * 4
    low_retreat_aim = [0] * 4
    low_retreat_flee = [0] * 4
    low_retreat_fall = [0] * 4
    shield_lined_skipped = [0] * 4
    shield_lined_fired = [0] * 4
    shield_lined_best = [0] * 4
    cover_seek_attempts = [0] * 4
    cover_seek_steps = [0] * 4
    lined_in_hold_decisions = [0] * 4
    lined_in_hold_move_decisions = [0] * 4
    lined_in_hold_go_ticks = [0] * 4
    skill_hp2_gates = [0] * 4
    skill_hp2_casts = [0] * 4
    skill_rival_mid_fired = [0] * 4
    skill_rival_mid_refused = [0] * 4
    skill_rival_mid_swallowed = [0] * 4
    skill_line_mid_gates = [0] * 4
    skill_line_mid_casts = [0] * 4
    go_for_issues = [0] * 4
    go_for_steps = [0] * 4
    go_for_double = [0] * 4
    step_issues = [0] * 4
    step_steps = [0] * 4
    step_double = [0] * 4
    fire_band_gates = [0] * 4
    fire_band_fired = [0] * 4
    fire_band_refused = [0] * 4
    fire_band_mismatch = [0] * 4
    threat_look_seen = [0] * 4
    threat_look_casts = [0] * 4
    threat_look_dodges = [0] * 4
    threat_r_wide = [0] * 4
    threat_r_seen = [0] * 4
    threat_r_casts = [0] * 4
    threat_r_dodges = [0] * 4
    threat_r_refused = [0] * 4
    threat_r_mismatch = [0] * 4
    dodge_shield_would = [0] * 4
    dodge_shield_returns = [0] * 4
    dodge_shield_refused = [0] * 4
    dodge_shield_mismatch = [0] * 4
    dodge_returns = [0] * 4
    # Soft measure. incoming() at the existing threat line. The command step of
    # that call is folded into incoming_cmd_hash. A would-dodge is the dry read
    # of dodge() with no drive. A refusal is that read when the dodge gate does
    # not call dodge(). Naked counts are the same reads while the shield is down.
    # None of the counts queue a command.
    incoming_calls = [0] * 4
    dodge_would = [0] * 4
    dodge_refused = [0] * 4
    dodge_naked_would = [0] * 4
    dodge_naked_refused = [0] * 4
    dodge_mismatch = [0] * 4
    skill_threat_fired = [0] * 4
    skill_threat_refused = [0] * 4
    skill_threat_swallowed = [0] * 4
    guard_lined_skipped = [0] * 4
    guard_lined_best = [0] * 4
    guard_lined_refused = [0] * 4
    guard_lined_fired = [0] * 4
    guard_lined_blank = [0] * 4
    guard_lined_redirect = [0] * 4
    guard_lined_mismatch = [0] * 4
    fire_cd2_early = [0] * 4
    fire_cd2_would = [0] * 4
    fire_cd2_blank = [0] * 4
    fire_cd2_fired = [0] * 4
    fire_cd2_mismatch = [0] * 4
    ammo1_early = [0] * 4
    ammo1_would = [0] * 4
    ammo1_blank = [0] * 4
    ammo1_fired = [0] * 4
    ammo1_mismatch = [0] * 4
    # Soft measure. aimOrWait idle length, counted from the commands already
    # returned. 1 and 2 are the sc31 and sc1 waits. Other is any longer burst.
    aim_wait_1 = [0] * 4
    aim_wait_2 = [0] * 4
    aim_wait_other = [0] * 4
    aim_wait_cmds = [0] * 4
    # Soft measure. Successful takeKit returns on the existing pre-star gate.
    # The increment sits after takeKit has queued the step. Not a command.
    pre_star_kit = [0] * 4
    # Soft measure. Successful ammo-box goFor while ammo is 1. The increment
    # sits after goFor has queued the step. Not a command.
    ammo_chase_1 = [0] * 4
    # Soft measure. That same ammo goFor, split by the route length it already
    # computed. A take is a queued step whose path is longer than 16. A refusal
    # is the false return on a path longer than 16. Not a command.
    ammo_long_take = [0] * 4
    ammo_long_refuse = [0] * 4
    # Soft measure. Successful takeKit returns on the existing post-star gate
    # while hp is 2. The increment sits after takeKit has queued the step.
    # Not a command. repairHp 1 never enters this count.
    post_star_kit_hp2 = [0] * 4
    # Soft measure. takeKit path bands. The bridge reads the route goFor already
    # computed and returns that same boolean. A long band is dist in (8, 16].
    # A short take is a true return with dist in [1, 8]. Not a command.
    kit_long_take = [0] * 4
    kit_long_refuse = [0] * 4
    kit_short_take = [0] * 4
    kit_band_mismatch = [0] * 4
    sc41_exit = [0] * 4
    sc41_star_hold = [0] * 4
    # Soft measure. sc42 cooldown line-exit counts. Exit increments only after
    # exitAimed has queued a step on an unbanked, not-takeable-star decision.
    # Banked suppress increments when stars are already held, the star is not
    # takeable, and a radius-2 line is non-empty; exitAimed is not called.
    # Star hold is the takeable-star skip. None of the three queues a command.
    sc42_exit = [0] * 4
    sc42_banked_suppress = [0] * 4
    sc42_star_hold = [0] * 4
    # Soft measure. sc47 banked-CD leave. Predicate counts onIdle entries where
    # P.bankedCdLeave and the state clause hold. Star skip counts a star step
    # that was not queued. Hold skip counts an inbound hold that was not queued.
    # Cover skip counts a coverWait step that was not queued. Leave take counts
    # a successful goFor to an unlined cell outside Chebyshev 4. None of them
    # queues a command. leave_cmd_hash is separate: it folds the command step
    # of every call whose observation meets the state clause, on both sides.
    sc47_predicate = [0] * 4
    sc47_star_skip = [0] * 4
    sc47_hold_skip = [0] * 4
    sc47_cover_skip = [0] * 4
    sc47_leave_take = [0] * 4
    # Soft measure. sc49 naked-CD no-fire. Predicate counts onIdle entries where
    # P.nakedCdNoFire and the state clause hold. Fire-tail counts a lined shot
    # that shootIfLined would have queued, after which the call falls through
    # the sc1 tail instead. Leave take and hold take count a new leave branch
    # or an early aimOrWait return. This file's tail does not take those.
    # None of the counts queue a command. nofire_cmd_hash is separate: it folds
    # the sanitized command of every call whose observation meets the state
    # clause, on both sides.
    sc49_predicate = [0] * 4
    sc49_fire_tail = [0] * 4
    sc49_leave_take = [0] * 4
    sc49_hold_take = [0] * 4
    # Soft measure. sc50 early cooldown line-avoid. Predicate counts onIdle
    # entries where P.earlyCdLineAvoid and the state clause hold. A reroute is
    # a tail go or turn whose route used the enlarged avoid set and differs
    # from the sc1 route. A dead-end is a goFor or route sc1 would have taken
    # through a lined cell that fails, after which the call ends in aimOrWait.
    # Leave, hold, and fire-skip count a new leave branch, an early aimOrWait
    # return, or a skipped shootIfLined. This file does not take those.
    # None of the counts queue a command. lineavoid_cmd_hash is separate: it
    # folds the sanitized command of every call whose observation meets the
    # state clause, on both sides.
    sc50_predicate = [0] * 4
    sc50_reroute = [0] * 4
    sc50_dead_end = [0] * 4
    sc50_leave_take = [0] * 4
    sc50_hold_take = [0] * 4
    sc50_fire_skip = [0] * 4
    # Soft measure. route() runs the planner turnAware selects, then the other
    # planner, and returns the selected route. BFS is step-shortest. Dijkstra
    # is turn-cost. A split is a disagreement on existence, first direction,
    # or step distance. None of the counts queue a command.
    route_calls = [0] * 4
    route_bfs = [0] * 4
    route_dijkstra = [0] * 4
    route_split = [0] * 4
    route_dir_split = [0] * 4
    # Soft measure. castSkill on the existing gates. A multi call reaches a
    # second gate in the same onIdle. oneCast 1 swallows that gate. oneCast 0
    # queues another useSkill. The command step of a multi call is folded into
    # skill_multi_cmd_hash. None of the counts queue a command.
    skill_gates = [0] * 4
    skill_queued = [0] * 4
    skill_swallowed = [0] * 4
    skill_multi = [0] * 4
    skill_multi_queued = [0] * 4
    skill_multi_swallowed = [0] * 4
    skill_cast_mismatch = [0] * 4
    # Soft measure. sc48 early-hold counts. The bridge dry-reads the sc1 tail
    # and does not step. A leave is a goFor whose cell is cheb > 4 while the
    # gate is live. None of the counts queue a command. sc1 stays at 0.
    early_hold_take = [0] * 4
    early_hold_star_skip = [0] * 4
    early_hold_kit_skip = [0] * 4
    early_hold_line_skip = [0] * 4
    early_hold_cover_skip = [0] * 4
    early_hold_leave = [0] * 4
    hold_calls = [0] * 4
    # Soft measure. Start-of-tick hull cell, before finish() moves anyone.
    # Chebyshev distance to floor(center) = size // 2. Not a command.
    center_le5_ticks = [0] * 4
    center_alive_ticks = [0] * 4
    first_star_tick = [None] * 4
    first_cheb6_tick = [None] * 4
    early = [EarlyNaked() for _ in range(4)]
    aimline = [AimedLine() for _ in range(4)]
    cmd_hash = [hashlib.sha256() for _ in range(4)]
    incoming_cmd_hash = [hashlib.sha256() for _ in range(4)]
    skill_multi_cmd_hash = [hashlib.sha256() for _ in range(4)]
    hold_cmd_hash = [hashlib.sha256() for _ in range(4)]
    leave_cmd_hash = [hashlib.sha256() for _ in range(4)]
    nofire_cmd_hash = [hashlib.sha256() for _ in range(4)]
    nofire_calls = [0] * 4
    lineavoid_cmd_hash = [hashlib.sha256() for _ in range(4)]
    lineavoid_calls = [0] * 4
    recorded: dict[int, list] = {s: [] for s in record}
    recorded_cmds: dict[int, list] = {s: [] for s in record}
    while m.tick < m.max_ticks:
        for seat in m.begin():
            obs = m.observation(seat)
            early[seat].see(obs)
            aimline[seat].see(obs)
            if seat in recorded:
                recorded[seat].append({k: v for k, v in obs.items() if not k.startswith("_")})
            out, err, meta = bridge.act(sids[seat], obs)
            calls[seat] += 1
            errors[seat] += int(err)
            saw_incoming = False
            saw_multi = False
            saw_hold = hold_observation(obs)
            saw_leave = banked_cd_state(obs)
            saw_nofire = naked_cd_nofire_state(obs)
            saw_lineavoid = early_cd_lineavoid_state(obs)
            if meta:
                approach_fires[seat] = int(meta["approach_fires"])
                approach_decisions[seat] = int(meta["approach_decisions"])
                bank_decisions[seat] = int(meta["bank_decisions"])
                bank_star2[seat] = int(meta["bank_star2"])
                bank_close[seat] = int(meta["bank_close"])
                bank_star3[seat] = int(meta["bank_star3"])
                bank_close3[seat] = int(meta["bank_close3"])
                post_death_idle[seat] = int(meta["post_death_idle"])
                long_star_takes[seat] = int(meta["long_star_takes"])
                early_window_returns[seat] = int(meta["early_window_returns"])
                early_window_suppressed[seat] = int(meta["early_window_suppressed"])
                early_window_mismatch[seat] = int(meta["early_window_mismatch"])
                banked_floor_loosen[seat] = int(meta["banked_floor_loosen"])
                banked_shoot_returns[seat] = int(meta["banked_shoot_returns"])
                low_retreat_entries[seat] = int(meta["low_retreat_entries"])
                low_retreat_kit[seat] = int(meta["low_retreat_kit"])
                low_retreat_aim[seat] = int(meta["low_retreat_aim"])
                low_retreat_flee[seat] = int(meta["low_retreat_flee"])
                low_retreat_fall[seat] = int(meta["low_retreat_fall"])
                shield_lined_skipped[seat] = int(meta["shield_lined_skipped"])
                shield_lined_fired[seat] = int(meta["shield_lined_fired"])
                shield_lined_best[seat] = int(meta["shield_lined_best"])
                cover_seek_attempts[seat] = int(meta["cover_seek_attempts"])
                cover_seek_steps[seat] = int(meta["cover_seek_steps"])
                lined_in_hold_decisions[seat] = int(meta["lined_in_hold_decisions"])
                lined_in_hold_move_decisions[seat] = int(meta["lined_in_hold_move_decisions"])
                lined_in_hold_go_ticks[seat] = int(meta["lined_in_hold_go_ticks"])
                skill_hp2_gates[seat] = int(meta["skill_hp2_gates"])
                skill_hp2_casts[seat] = int(meta["skill_hp2_casts"])
                skill_rival_mid_fired[seat] = int(meta["skill_rival_mid_fired"])
                skill_rival_mid_refused[seat] = int(meta["skill_rival_mid_refused"])
                skill_rival_mid_swallowed[seat] = int(meta["skill_rival_mid_swallowed"])
                skill_line_mid_gates[seat] = int(meta["skill_line_mid_gates"])
                skill_line_mid_casts[seat] = int(meta["skill_line_mid_casts"])
                go_for_issues[seat] = int(meta["go_for_issues"])
                go_for_steps[seat] = int(meta["go_for_steps"])
                go_for_double[seat] = int(meta["go_for_double"])
                step_issues[seat] = int(meta["step_issues"])
                step_steps[seat] = int(meta["step_steps"])
                step_double[seat] = int(meta["step_double"])
                fire_band_gates[seat] = int(meta["fire_band_gates"])
                fire_band_fired[seat] = int(meta["fire_band_fired"])
                fire_band_refused[seat] = int(meta["fire_band_refused"])
                fire_band_mismatch[seat] = int(meta["fire_band_mismatch"])
                threat_look_seen[seat] = int(meta["threat_look_seen"])
                threat_look_casts[seat] = int(meta["threat_look_casts"])
                threat_look_dodges[seat] = int(meta["threat_look_dodges"])
                threat_r_wide[seat] = int(meta["threat_r_wide"])
                threat_r_seen[seat] = int(meta["threat_r_seen"])
                threat_r_casts[seat] = int(meta["threat_r_casts"])
                threat_r_dodges[seat] = int(meta["threat_r_dodges"])
                threat_r_refused[seat] = int(meta["threat_r_refused"])
                threat_r_mismatch[seat] = int(meta["threat_r_mismatch"])
                dodge_shield_would[seat] = int(meta["dodge_shield_would"])
                dodge_shield_returns[seat] = int(meta["dodge_shield_returns"])
                dodge_shield_refused[seat] = int(meta["dodge_shield_refused"])
                dodge_shield_mismatch[seat] = int(meta["dodge_shield_mismatch"])
                dodge_returns[seat] = int(meta["dodge_returns"])
                prev_incoming = incoming_calls[seat]
                incoming_calls[seat] = int(meta["incoming_calls"])
                saw_incoming = incoming_calls[seat] > prev_incoming
                dodge_would[seat] = int(meta["dodge_would"])
                dodge_refused[seat] = int(meta["dodge_refused"])
                dodge_naked_would[seat] = int(meta["dodge_naked_would"])
                dodge_naked_refused[seat] = int(meta["dodge_naked_refused"])
                dodge_mismatch[seat] = int(meta["dodge_mismatch"])
                skill_threat_fired[seat] = int(meta["skill_threat_fired"])
                skill_threat_refused[seat] = int(meta["skill_threat_refused"])
                skill_threat_swallowed[seat] = int(meta["skill_threat_swallowed"])
                guard_lined_skipped[seat] = int(meta["guard_lined_skipped"])
                guard_lined_best[seat] = int(meta["guard_lined_best"])
                guard_lined_refused[seat] = int(meta["guard_lined_refused"])
                guard_lined_fired[seat] = int(meta["guard_lined_fired"])
                guard_lined_blank[seat] = int(meta["guard_lined_blank"])
                guard_lined_redirect[seat] = int(meta["guard_lined_redirect"])
                guard_lined_mismatch[seat] = int(meta["guard_lined_mismatch"])
                fire_cd2_early[seat] = int(meta["fire_cd2_early"])
                fire_cd2_would[seat] = int(meta["fire_cd2_would"])
                fire_cd2_blank[seat] = int(meta["fire_cd2_blank"])
                fire_cd2_fired[seat] = int(meta["fire_cd2_fired"])
                fire_cd2_mismatch[seat] = int(meta["fire_cd2_mismatch"])
                ammo1_early[seat] = int(meta["ammo1_early"])
                ammo1_would[seat] = int(meta["ammo1_would"])
                ammo1_blank[seat] = int(meta["ammo1_blank"])
                ammo1_fired[seat] = int(meta["ammo1_fired"])
                ammo1_mismatch[seat] = int(meta["ammo1_mismatch"])
                pre_star_kit[seat] = int(meta["pre_star_kit"])
                ammo_chase_1[seat] = int(meta["ammo_chase_1"])
                ammo_long_take[seat] = int(meta["ammo_long_take"])
                ammo_long_refuse[seat] = int(meta["ammo_long_refuse"])
                post_star_kit_hp2[seat] = int(meta["post_star_kit_hp2"])
                kit_long_take[seat] = int(meta["kit_long_take"])
                kit_long_refuse[seat] = int(meta["kit_long_refuse"])
                kit_short_take[seat] = int(meta["kit_short_take"])
                kit_band_mismatch[seat] = int(meta["kit_band_mismatch"])
                sc41_exit[seat] = int(meta["sc41_exit"])
                sc41_star_hold[seat] = int(meta["sc41_star_hold"])
                sc42_exit[seat] = int(meta["sc42_exit"])
                sc42_banked_suppress[seat] = int(meta["sc42_banked_suppress"])
                sc42_star_hold[seat] = int(meta["sc42_star_hold"])
                sc47_predicate[seat] = int(meta["sc47_predicate"])
                sc47_star_skip[seat] = int(meta["sc47_star_skip"])
                sc47_hold_skip[seat] = int(meta["sc47_hold_skip"])
                sc47_cover_skip[seat] = int(meta["sc47_cover_skip"])
                sc47_leave_take[seat] = int(meta["sc47_leave_take"])
                sc49_predicate[seat] = int(meta["sc49_predicate"])
                sc49_fire_tail[seat] = int(meta["sc49_fire_tail"])
                sc49_leave_take[seat] = int(meta["sc49_leave_take"])
                sc49_hold_take[seat] = int(meta["sc49_hold_take"])
                sc50_predicate[seat] = int(meta["sc50_predicate"])
                sc50_reroute[seat] = int(meta["sc50_reroute"])
                sc50_dead_end[seat] = int(meta["sc50_dead_end"])
                sc50_leave_take[seat] = int(meta["sc50_leave_take"])
                sc50_hold_take[seat] = int(meta["sc50_hold_take"])
                sc50_fire_skip[seat] = int(meta["sc50_fire_skip"])
                route_calls[seat] = int(meta["route_calls"])
                route_bfs[seat] = int(meta["route_bfs"])
                route_dijkstra[seat] = int(meta["route_dijkstra"])
                route_split[seat] = int(meta["route_split"])
                route_dir_split[seat] = int(meta["route_dir_split"])
                skill_gates[seat] = int(meta["skill_gates"])
                skill_queued[seat] = int(meta["skill_queued"])
                skill_swallowed[seat] = int(meta["skill_swallowed"])
                prev_multi = skill_multi[seat]
                skill_multi[seat] = int(meta["skill_multi"])
                saw_multi = skill_multi[seat] > prev_multi
                skill_multi_queued[seat] = int(meta["skill_multi_queued"])
                skill_multi_swallowed[seat] = int(meta["skill_multi_swallowed"])
                skill_cast_mismatch[seat] = int(meta["skill_cast_mismatch"])
                early_hold_take[seat] = int(meta["early_hold_take"])
                early_hold_star_skip[seat] = int(meta["early_hold_star_skip"])
                early_hold_kit_skip[seat] = int(meta["early_hold_kit_skip"])
                early_hold_line_skip[seat] = int(meta["early_hold_line_skip"])
                early_hold_cover_skip[seat] = int(meta["early_hold_cover_skip"])
                early_hold_leave[seat] = int(meta["early_hold_leave"])
            wn = aim_wait_length(out)
            if wn == 1:
                aim_wait_1[seat] += 1
            elif wn == 2:
                aim_wait_2[seat] += 1
            elif wn:
                aim_wait_other[seat] += 1
            aim_wait_cmds[seat] += wn
            if not isinstance(out, dict) or not out.get("commands"):
                fallbacks[seat] += 1
                out = fallback_act(bool(obs.get("first")))
            if obs.get("first") and out.get("loadout") in LOADOUTS:
                m.tanks[seat].skill = out["loadout"]
            m.tanks[seat].queue = sanitize_commands(out.get("commands"), obs)
            step = json.dumps([m.tick, m.tanks[seat].skill, m.tanks[seat].queue], separators=(",", ":"))
            if seat in recorded:
                # The engine consumes the queue in place, so keep the serialized copy.
                recorded_cmds[seat].append(step)
            cmd_hash[seat].update(step.encode())
            if saw_incoming:
                incoming_cmd_hash[seat].update(step.encode())
            if saw_multi:
                skill_multi_cmd_hash[seat].update(step.encode())
            if saw_hold:
                hold_cmd_hash[seat].update(step.encode())
                hold_calls[seat] += 1
            if saw_leave:
                leave_cmd_hash[seat].update(step.encode())
            if saw_nofire:
                nofire_cmd_hash[seat].update(step.encode())
                nofire_calls[seat] += 1
            if saw_lineavoid:
                lineavoid_cmd_hash[seat].update(step.encode())
                lineavoid_calls[seat] += 1
        cx = m.size // 2
        for s, t in enumerate(m.tanks):
            if not t.alive:
                continue
            center_alive_ticks[s] += 1
            x, y = t.cell
            if max(abs(int(x) - cx), abs(int(y) - cx)) <= 5:
                center_le5_ticks[s] += 1
            if first_cheb6_tick[s] is None and max(abs(int(x) - cx), abs(int(y) - cx)) <= 6:
                first_cheb6_tick[s] = int(m.tick)
        _, done = m.finish({})
        for s, t in enumerate(m.tanks):
            aimline[s].after_tick(t, m.tick)
            if first_star_tick[s] is None and int(t.stars) >= 1:
                first_star_tick[s] = int(m.tick)
        if done:
            break
    for s, t in enumerate(m.tanks):
        early[s].finish(int(t.deaths))
    places = m.shared_places()
    seats = []
    for s, t in enumerate(m.tanks):
        seats.append(
            {
                "bot": bots[s].name,
                "place": places[s] + 1.0,
                "early_naked": bool(early[s].flag),
                "stars_at_first_death": early[s].stars_at_first_death,
                "ammo_at_first_death": early[s].ammo_at_first_death,
                "skill_cd_at_first_death": early[s].skill_cd_at_first_death,
                "skill_cd_at_death_sum": int(early[s].skill_cd_at_death_sum),
                "skill_cd_at_death_n": int(early[s].skill_cd_at_death_n),
                "ammo_at_death_sum": int(early[s].ammo_at_death_sum),
                "ammo_at_death_n": int(early[s].ammo_at_death_n),
                "score": int(t.score()),
                "stars": int(t.stars),
                "kills": int(t.kills),
                "deaths": int(t.deaths),
                "lives": int(t.lives),
                "shots": int(t.shots),
                "hp": int(t.hp),
                "alive_ticks": int(t.alive_ticks),
                "loadout": t.skill,
                "calls": calls[s],
                "errors": errors[s],
                "fallbacks": fallbacks[s],
                "approach_fires": approach_fires[s],
                "approach_decisions": approach_decisions[s],
                "bank_decisions": bank_decisions[s],
                "bank_star2": bank_star2[s],
                "bank_close": bank_close[s],
                "bank_star3": bank_star3[s],
                "bank_close3": bank_close3[s],
                "post_death_idle": post_death_idle[s],
                "long_star_takes": long_star_takes[s],
                "early_window_returns": early_window_returns[s],
                "early_window_suppressed": early_window_suppressed[s],
                "early_window_mismatch": early_window_mismatch[s],
                "banked_floor_loosen": banked_floor_loosen[s],
                "banked_shoot_returns": banked_shoot_returns[s],
                "low_retreat_entries": low_retreat_entries[s],
                "low_retreat_kit": low_retreat_kit[s],
                "low_retreat_aim": low_retreat_aim[s],
                "low_retreat_flee": low_retreat_flee[s],
                "low_retreat_fall": low_retreat_fall[s],
                "shield_lined_skipped": shield_lined_skipped[s],
                "shield_lined_fired": shield_lined_fired[s],
                "shield_lined_best": shield_lined_best[s],
                "cover_seek_attempts": cover_seek_attempts[s],
                "cover_seek_steps": cover_seek_steps[s],
                "lined_in_hold_decisions": lined_in_hold_decisions[s],
                "lined_in_hold_move_decisions": lined_in_hold_move_decisions[s],
                "lined_in_hold_go_ticks": lined_in_hold_go_ticks[s],
                "skill_hp2_gates": skill_hp2_gates[s],
                "skill_hp2_casts": skill_hp2_casts[s],
                "skill_rival_mid_fired": skill_rival_mid_fired[s],
                "skill_rival_mid_refused": skill_rival_mid_refused[s],
                "skill_rival_mid_swallowed": skill_rival_mid_swallowed[s],
                "skill_line_mid_gates": skill_line_mid_gates[s],
                "skill_line_mid_casts": skill_line_mid_casts[s],
                "go_for_issues": go_for_issues[s],
                "go_for_steps": go_for_steps[s],
                "go_for_double": go_for_double[s],
                "step_issues": step_issues[s],
                "step_steps": step_steps[s],
                "step_double": step_double[s],
                "fire_band_gates": fire_band_gates[s],
                "fire_band_fired": fire_band_fired[s],
                "fire_band_refused": fire_band_refused[s],
                "fire_band_mismatch": fire_band_mismatch[s],
                "threat_look_seen": threat_look_seen[s],
                "threat_look_casts": threat_look_casts[s],
                "threat_look_dodges": threat_look_dodges[s],
                "threat_r_wide": threat_r_wide[s],
                "threat_r_seen": threat_r_seen[s],
                "threat_r_casts": threat_r_casts[s],
                "threat_r_dodges": threat_r_dodges[s],
                "threat_r_refused": threat_r_refused[s],
                "threat_r_mismatch": threat_r_mismatch[s],
                "dodge_shield_would": dodge_shield_would[s],
                "dodge_shield_returns": dodge_shield_returns[s],
                "dodge_shield_refused": dodge_shield_refused[s],
                "dodge_shield_mismatch": dodge_shield_mismatch[s],
                "dodge_returns": dodge_returns[s],
                "incoming_calls": incoming_calls[s],
                "dodge_would": dodge_would[s],
                "dodge_refused": dodge_refused[s],
                "dodge_naked_would": dodge_naked_would[s],
                "dodge_naked_refused": dodge_naked_refused[s],
                "dodge_mismatch": dodge_mismatch[s],
                "incoming_cmd_hash": incoming_cmd_hash[s].hexdigest()[:16],
                "leave_cmd_hash": leave_cmd_hash[s].hexdigest()[:16],
                "nofire_cmd_hash": nofire_cmd_hash[s].hexdigest()[:16],
                "nofire_calls": nofire_calls[s],
                "lineavoid_cmd_hash": lineavoid_cmd_hash[s].hexdigest()[:16],
                "lineavoid_calls": lineavoid_calls[s],
                "skill_threat_fired": skill_threat_fired[s],
                "skill_threat_refused": skill_threat_refused[s],
                "skill_threat_swallowed": skill_threat_swallowed[s],
                "guard_lined_skipped": guard_lined_skipped[s],
                "guard_lined_best": guard_lined_best[s],
                "guard_lined_refused": guard_lined_refused[s],
                "guard_lined_fired": guard_lined_fired[s],
                "guard_lined_blank": guard_lined_blank[s],
                "guard_lined_redirect": guard_lined_redirect[s],
                "guard_lined_mismatch": guard_lined_mismatch[s],
                "fire_cd2_early": fire_cd2_early[s],
                "fire_cd2_would": fire_cd2_would[s],
                "fire_cd2_blank": fire_cd2_blank[s],
                "fire_cd2_fired": fire_cd2_fired[s],
                "fire_cd2_mismatch": fire_cd2_mismatch[s],
                "ammo1_early": ammo1_early[s],
                "ammo1_would": ammo1_would[s],
                "ammo1_blank": ammo1_blank[s],
                "ammo1_fired": ammo1_fired[s],
                "ammo1_mismatch": ammo1_mismatch[s],
                "ammo_chase_1": ammo_chase_1[s],
                "ammo_long_take": ammo_long_take[s],
                "ammo_long_refuse": ammo_long_refuse[s],
                "post_star_kit_hp2": post_star_kit_hp2[s],
                "kit_long_take": kit_long_take[s],
                "kit_long_refuse": kit_long_refuse[s],
                "kit_short_take": kit_short_take[s],
                "kit_band_mismatch": kit_band_mismatch[s],
                "sc41_exit": sc41_exit[s],
                "sc41_star_hold": sc41_star_hold[s],
                "sc42_exit": sc42_exit[s],
                "sc42_banked_suppress": sc42_banked_suppress[s],
                "sc42_star_hold": sc42_star_hold[s],
                "sc47_predicate": sc47_predicate[s],
                "sc47_star_skip": sc47_star_skip[s],
                "sc47_hold_skip": sc47_hold_skip[s],
                "sc47_cover_skip": sc47_cover_skip[s],
                "sc47_leave_take": sc47_leave_take[s],
                "sc49_predicate": sc49_predicate[s],
                "sc49_fire_tail": sc49_fire_tail[s],
                "sc49_leave_take": sc49_leave_take[s],
                "sc49_hold_take": sc49_hold_take[s],
                "sc50_predicate": sc50_predicate[s],
                "sc50_reroute": sc50_reroute[s],
                "sc50_dead_end": sc50_dead_end[s],
                "sc50_leave_take": sc50_leave_take[s],
                "sc50_hold_take": sc50_hold_take[s],
                "sc50_fire_skip": sc50_fire_skip[s],
                "route_calls": route_calls[s],
                "route_bfs": route_bfs[s],
                "route_dijkstra": route_dijkstra[s],
                "route_split": route_split[s],
                "route_dir_split": route_dir_split[s],
                "skill_gates": skill_gates[s],
                "skill_queued": skill_queued[s],
                "skill_swallowed": skill_swallowed[s],
                "skill_multi": skill_multi[s],
                "skill_multi_queued": skill_multi_queued[s],
                "skill_multi_swallowed": skill_multi_swallowed[s],
                "skill_cast_mismatch": skill_cast_mismatch[s],
                "skill_multi_cmd_hash": skill_multi_cmd_hash[s].hexdigest()[:16],
                "early_hold_take": early_hold_take[s],
                "early_hold_star_skip": early_hold_star_skip[s],
                "early_hold_kit_skip": early_hold_kit_skip[s],
                "early_hold_line_skip": early_hold_line_skip[s],
                "early_hold_cover_skip": early_hold_cover_skip[s],
                "early_hold_leave": early_hold_leave[s],
                "hold_calls": hold_calls[s],
                "hold_cmd_hash": hold_cmd_hash[s].hexdigest()[:16],
                "aim_wait_1": aim_wait_1[s],
                "aim_wait_2": aim_wait_2[s],
                "aim_wait_other": aim_wait_other[s],
                "aim_wait_cmds": aim_wait_cmds[s],
                "pre_star_kit": pre_star_kit[s],
                "center_le5_ticks": center_le5_ticks[s],
                "center_alive_ticks": center_alive_ticks[s],
                "first_star_tick": first_star_tick[s],
                "first_cheb6_tick": first_cheb6_tick[s],
                "cmd_hash": cmd_hash[s].hexdigest()[:16],
                **aimline[s].summary(),
            }
        )
    out = {"src": src, "match_seed": seed, "ticks": m.tick, "seats": seats}
    if record:
        out["obs"] = recorded
        out["cmds"] = recorded_cmds
    return out


# ---- worker pool ---------------------------------------------------------

_BRIDGE: Bridge | None = None


def _init() -> None:
    global _BRIDGE
    os.environ.setdefault("OMP_NUM_THREADS", "1")
    _BRIDGE = Bridge()


def _task(task: tuple) -> tuple:
    tag, bots, src, ticks = task
    return tag, play(_BRIDGE, list(bots), src, ticks)


@dataclass
class Pool:
    workers: int = max(1, (os.cpu_count() or 2))
    _pool: object = field(default=None, init=False, repr=False)

    def __enter__(self) -> "Pool":
        if self.workers > 1:
            self._pool = mp.get_context("spawn").Pool(self.workers, initializer=_init)
        else:
            _init()
        return self

    def __exit__(self, *exc) -> None:
        if self._pool is not None:
            self._pool.terminate()
            self._pool.join()
        elif _BRIDGE is not None:
            _BRIDGE.close()

    def run(self, tasks: list[tuple], label: str = "", every: float = 30.0) -> dict:
        """``tasks`` are (tag, bots, src[, ticks]). Returns {tag: match}."""
        norm = [(t[0], tuple(t[1]), t[2], t[3] if len(t) > 3 else MAX_TICKS) for t in tasks]
        out: dict = {}
        t0 = last = time.perf_counter()
        it = map(_task, norm) if self._pool is None else self._pool.imap_unordered(_task, norm, chunksize=2)
        for k, (tag, res) in enumerate(it, 1):
            out[tag] = res
            now = time.perf_counter()
            if label and (now - last >= every or k == len(norm)):
                last = now
                print(f"{label} {k}/{len(norm)} {now - t0:.0f}s", flush=True)
        return out
