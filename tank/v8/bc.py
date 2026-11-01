"""TK-R1 behaviour clone of the frozen teachers (v5, v6, MAIN v7) before RL.

    python3 -m tank.v8.bc --out runs/v812a_bc --matches 1000 --workers 8
    python3 -m tank.v8.train --full --bc-init runs/v812a_bc/bc.pt

1. Roll out ``[v5, v6, v7, v7']`` in four seat rotations on the v8.12a
   sheet with the ``--full`` engine, map and shell rules. In ``--net-share``
   of the matches the last seat is a freshly initialised, sampling
   ParallelNet instead of ``v7'``, so the teachers also play a weak tank.
2. Sample points, per teacher seat: every platform call, and every later
   tick where the tank stands on a cell with commands still queued and at
   least ``MIN_ACT_GAP`` ticks since its last sample. Those are the states
   a net would be called in; a JS queue can cover several of them.
3. Label each sample with the step the simulator realised before the
   seat's next sample: ``heads_from_realised(first go started, turret at
   the end, fired, cast, bombed)``. A head whose label the net's mask
   forbids at the sample (fire guard included) is left out of that row's
   loss. Value targets are the per-trunk discounted v8.12a returns from the
   sample tick, divided by ``value_scale``, as PPO's critic sees them.
4. Fit one ParallelNet: masked cross-entropy on move, aim, fire, bomb, and
   cast on skill-ready rows, plus 0.5 x the value MSE (ability value on
   ready rows). The four loadout inputs are drawn at random per row, so the
   move and shoot trunks do not key on the teachers' shield.
5. Gates before RL:
   (a) parity: on a ``--parity-rate`` sample of rows, the match is deep-
       copied at the sample tick, the seat's queue is replaced by
       ``commands_from_split`` of the labels, and the copy is run to the end
       of the window. The first go's direction, the end turret, fired, cast
       and bombed must equal the realised step on >= 95% of checked rows.
   (b) stars: the clone, greedy, as ``[bc, v7, v5, v6]`` over
       ``--eval-seeds`` seeds x 4 rotations, collects >= 3 stars per match.

Writes ``bc.pt`` (a ParallelNet state dict) and ``bc.json``. Exit 0 when
both gates pass, 1 when one fails (``bc.pt`` is still written so it can be
inspected), 2 on bad input.
"""

from __future__ import annotations

import argparse
import copy
import hashlib
import json
import math
import multiprocessing as mp
import random
import sys
import time
from pathlib import Path

import numpy as np

from tank.v8.actions import commands_from_split, guarded_fire, heads_from_realised, masks, sanitize_commands
from tank.v8.constants import LOADOUTS, MIN_ACT_GAP, V810_V5, V810_V6, V812A_V7
from tank.v8.features import ability_on_from_obs, encode_obs, feature_dim
from tank.v8.sim import Match

FROZEN = Path(__file__).resolve().parent / "frozen"
BC_SEED_BASE = 63_000_000
EVAL_SEED_BASE = 64_000_000
V7B = 7
NET = 0
HEADS = ("move", "aim", "fire", "bomb", "cast")
ROLES = ("move", "shoot", "ability")
PARITY_GATE = 0.95
STARS_GATE = 3.0
PARITY_MAX_WINDOW = 40
LOADOUT_COLS = (1, 5)

_W: dict = {}


class RecMatch(Match):
    """A Match that logs each go started, cast and bomb placed: ``rec`` rows ``(tick, seat, kind, value)``."""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.rec: list[tuple] = []

    def _start_go(self, t, hull=None):
        super()._start_go(t, hull)
        if t.go_left > 0:
            self.rec.append((self.tick, t.seat, "go", int(t.move_dir)))

    def _skill(self, t):
        before = int(t.skill_cd)
        super()._skill(t)
        if before <= 0 and int(t.skill_cd) > 0:
            self.rec.append((self.tick, t.seat, "cast", 1))

    def _place_bomb(self, t):
        before = bool(t.bomb_active)
        super()._place_bomb(t)
        if not before and bool(t.bomb_active):
            self.rec.append((self.tick, t.seat, "bomb", 1))


def bc_league(net_seat: bool):
    from tank.v8.constants import V89_SKILLS
    from tank.v8.train import League

    teachers = {
        V810_V5: ("v5", "shield", "v5.js"),
        V810_V6: ("v6", "shield", "v6.js"),
        V812A_V7: ("v7", "shield", "v7.js"),
        V7B: ("v7'", "shield", "v7.js"),
    }
    return League(
        name="bc",
        n_nets=1 if net_seat else 0,
        n_locked=1 if net_seat else 0,
        n_bots=V7B + 1,
        skills=(V89_SKILLS[0],) if net_seat else (),
        teachers=teachers,
        edge=-1,
        hunter=-1,
        v5=V810_V5,
        v6=V810_V6,
        v7=V812A_V7,
    )


def train_args(ticks: int):
    from tank.v8.train import apply_defaults, parse_args

    args = parse_args(["--full", "--ticks", str(ticks), "--device", "cpu"])
    apply_defaults(args)
    return args


def realised(match: RecMatch, seat: int, start: dict) -> dict:
    """The step this seat took since ``start``: first go, end turret, fired, cast, bombed."""
    t = match.tanks[seat]
    go_dir = None
    cast = bombed = False
    for _tick, who, kind, value in match.rec[start["rec"] :]:
        if who != seat:
            continue
        if kind == "go" and go_dir is None:
            go_dir = int(value)
        elif kind == "cast":
            cast = True
        elif kind == "bomb":
            bombed = True
    return {
        "go_dir": go_dir,
        "turret": int(t.turret) % 8,
        "fired": int(t.shots) > start["shots"],
        "cast": cast,
        "bombed": bombed,
    }


def label_row(obs: dict, step: dict, fire_guard: bool) -> tuple[dict, dict, dict]:
    """Heads, the masks the net would have used, and which heads are legal to learn."""
    heads = heads_from_realised(step["go_dir"], step["turret"], step["fired"], step["cast"], step["bombed"])
    legal = masks(obs)
    if fire_guard:
        legal = dict(legal, fire=guarded_fire(obs, heads["move"], heads["aim"], legal["fire"]))
    ok = {head: bool(legal[head][heads[head]]) for head in HEADS}
    return heads, legal, ok


def parity_check(snap: RecMatch, seat: int, obs: dict, heads: dict, legal: dict, start: dict, window: int, step: dict) -> bool:
    """Replay the labels as the net's command list on the deep copy, ``window`` ticks; compare the step."""
    snap.tanks[seat].queue = commands_from_split(
        obs, heads["move"], heads["aim"], heads["fire"], heads["bomb"], heads["cast"], legal=legal
    )
    _r, done = snap.finish({})
    for _ in range(window - 1):
        if done:
            break
        snap.begin()
        _r, done = snap.finish({})
    return realised(snap, seat, start) == step


def _worker_init(ticks: int, seed: int) -> None:
    import torch

    from tank.v8.model import ParallelNet
    from tank.v8.train import FrozenPool

    torch.set_num_threads(1)
    torch.manual_seed(seed)
    args = train_args(ticks)
    leagues = {False: bc_league(False), True: bc_league(True)}
    _W.update(
        args=args,
        leagues=leagues,
        pool=FrozenPool(leagues[True]),
        net=ParallelNet(feature_dim()).eval(),
    )


def _net_commands(net, obs: dict, args) -> list[dict]:
    from functools import partial

    from tank.v8.reward import repair_force_ready
    from tank.v8.train import sample_parallel

    feat = encode_obs(obs)
    mask = masks(obs)
    guard = partial(guarded_fire, obs, fire=mask["fire"]) if args.fire_guard else None
    me = obs.get("me") or {}
    ready = 1.0 if int(me.get("skillCd") or 0) <= 0 else 0.0
    force = repair_force_ready(str(me.get("skill") or ""), float(me.get("hp") or 0), int(me.get("skillCd") or 0))
    actions, _lp, _v, _f, ok = sample_parallel(net, feat, mask, "cpu", False, ready, ability_on_from_obs(obs), force, fire_mask=guard)
    if not ok:
        return [{"type": "wait"}]
    if guard is not None:
        mask = dict(mask, fire=guard(actions["move"], actions["aim"]))
    return commands_from_split(
        obs, actions["move"], actions["aim"], actions["fire"], actions["bomb"], actions["cast"], legal=mask
    )


def rollout(task: tuple) -> dict:
    """One match. Returns the sample arrays and per-match counts."""
    from tank.v8.train import make_match

    index, src, net_seat, parity_rate = task
    args, pool, net = _W["args"], _W["pool"], _W["net"]
    league = _W["leagues"][bool(net_seat)]
    r = index % 4
    base = [V812A_V7, V810_V5, V810_V6, NET if net_seat else V7B]
    bots = [base[(i - r) % 4] for i in range(4)]
    rng = random.Random(src)
    match = make_match(args, rng.randrange(1 << 30), [league.skill_for(b) or "shield" for b in bots], match_cls=RecMatch)
    for bot in bots:
        if not league.is_net(bot):
            pool.reset(bot)
    gamma = float(args.gamma)
    rewards = {seat: [] for seat in range(4)}
    open_rows: dict[int, dict] = {}
    rows: list[dict] = []
    checks = {"n": 0, "hit": 0, "skipped_long": 0}

    def close(seat: int, end_tick: int) -> None:
        row = open_rows.pop(seat, None)
        if row is None:
            return
        step = realised(match, seat, row)
        heads, legal, ok = label_row(row["obs"], step, bool(args.fire_guard))
        if row.get("snap") is not None:
            window = end_tick - row["tick"]
            if window > PARITY_MAX_WINDOW:
                checks["skipped_long"] += 1
            else:
                checks["n"] += 1
                checks["hit"] += int(parity_check(row["snap"], seat, row["obs"], heads, legal, row, window, step))
        rows.append(
            {
                "seat": seat,
                "bot": bots[seat],
                "tick": row["tick"],
                "feat": row["feat"],
                "ready": row["ready"],
                "on": row["on"],
                "heads": heads,
                "legal": legal,
                "ok": ok,
            }
        )

    done = False
    while not done and match.tick < match.max_ticks:
        acting = match.begin()
        u = match.tick
        snap_for = []
        for seat, bot in enumerate(bots):
            t = match.tanks[seat]
            if not t.alive:
                close(seat, u)
                continue
            if league.is_net(bot):
                if seat in acting:
                    t.queue = _net_commands(net, match.observation(seat), args)
                continue
            if seat in acting:
                obs = match.observation(seat)
                out = pool.act(bot, obs)
                if obs.get("first") and out.get("loadout") in LOADOUTS:
                    t.skill = out["loadout"]
                t.queue = sanitize_commands(out.get("commands"), obs)
            elif t.queue and t.go_left <= 0 and u - open_rows.get(seat, {"tick": -MIN_ACT_GAP})["tick"] >= MIN_ACT_GAP:
                obs = match.observation(seat, consume=False)
            else:
                continue
            close(seat, u)
            open_rows[seat] = {
                "tick": u,
                "obs": obs,
                "feat": encode_obs(obs),
                "ready": 1.0 if int((obs.get("me") or {}).get("skillCd") or 0) <= 0 else 0.0,
                "on": ability_on_from_obs(obs),
                "rec": len(match.rec),
                "shots": int(t.shots),
                "snap": None,
            }
            if parity_rate > 0 and rng.random() < parity_rate:
                snap_for.append(seat)
        if snap_for:
            snap = copy.deepcopy(match)
            for seat in snap_for:
                open_rows[seat]["snap"] = snap if len(snap_for) == 1 else copy.deepcopy(snap)
        _r, done = match.finish({})
        for seat in range(4):
            roles = match.last_roles[seat]
            rewards[seat].append(tuple(float(roles[k]) for k in ROLES))
    for seat in list(open_rows):
        close(seat, match.tick + 1)

    # Discounted per-role return from each tick, in critic units.
    inv = 1.0 / float(args.value_scale)
    ret = {}
    for seat, seq in rewards.items():
        g = [0.0, 0.0, 0.0]
        out = [None] * len(seq)
        for i in range(len(seq) - 1, -1, -1):
            g = [seq[i][k] + gamma * g[k] for k in range(3)]
            out[i] = [x * inv for x in g]
        ret[seat] = out
    n = len(rows)
    dim = feature_dim()
    arr = {
        "feat": np.zeros((n, dim), dtype=np.float16),
        "ready": np.zeros(n, dtype=np.float32),
        "on": np.zeros(n, dtype=np.float32),
        "ret": np.zeros((n, 3), dtype=np.float32),
        "bot": np.zeros(n, dtype=np.int16),
    }
    for head, size in (("move", 5), ("aim", 8), ("fire", 2), ("bomb", 2), ("cast", 2)):
        arr[f"y_{head}"] = np.zeros(n, dtype=np.int64)
        arr[f"m_{head}"] = np.zeros((n, size), dtype=np.float32)
        arr[f"w_{head}"] = np.zeros(n, dtype=np.float32)
    for i, row in enumerate(rows):
        arr["feat"][i] = row["feat"]
        arr["ready"][i] = row["ready"]
        arr["on"][i] = row["on"]
        arr["bot"][i] = row["bot"]
        tick_index = row["tick"] - 1
        seq = ret[row["seat"]]
        arr["ret"][i] = seq[tick_index] if 0 <= tick_index < len(seq) else (0.0, 0.0, 0.0)
        for head in HEADS:
            arr[f"y_{head}"][i] = row["heads"][head]
            arr[f"m_{head}"][i] = row["legal"][head]
            weight = 1.0 if row["ok"][head] else 0.0
            if head == "cast" and row["ready"] < 0.5:
                weight = 0.0
            arr[f"w_{head}"][i] = weight
    stars = {}
    for seat, bot in enumerate(bots):
        stars.setdefault(league.bot_who(bot), []).append(int(match.tanks[seat].stars))
    return {"index": index, "arrays": arr, "checks": checks, "stars": stars, "ticks": int(match.tick)}


def _concat(parts: list[dict]) -> dict:
    keys = parts[0]["arrays"].keys()
    return {k: np.concatenate([p["arrays"][k] for p in parts], axis=0) for k in keys}


def collect(args) -> tuple[dict, dict]:
    tasks = [
        (i, args.seed_base + i, (i // 4) % max(1, round(1 / args.net_share)) == 0 if args.net_share > 0 else False, args.parity_rate)
        for i in range(args.matches)
    ]
    t0 = time.perf_counter()
    parts = []
    if args.workers <= 1:
        _worker_init(args.ticks, args.seed)
        try:
            for k, task in enumerate(tasks, 1):
                parts.append(rollout(task))
                if k % 10 == 0 or k == len(tasks):
                    print(f"rollout {k}/{len(tasks)}  {time.perf_counter() - t0:.0f}s", flush=True)
        finally:
            _W["pool"].close()
    else:
        ctx = mp.get_context("spawn")
        with ctx.Pool(args.workers, initializer=_worker_init, initargs=(args.ticks, args.seed)) as pool:
            for k, part in enumerate(pool.imap_unordered(rollout, tasks), 1):
                parts.append(part)
                if k % 10 == 0 or k == len(tasks):
                    print(f"rollout {k}/{len(tasks)}  {time.perf_counter() - t0:.0f}s", flush=True)
    parts.sort(key=lambda p: p["index"])
    checks = {"n": 0, "hit": 0, "skipped_long": 0}
    stars: dict[str, list[int]] = {}
    for p in parts:
        for k in checks:
            checks[k] += p["checks"][k]
        for who, xs in p["stars"].items():
            stars.setdefault(who, []).extend(xs)
    data = _concat(parts)
    data["match"] = np.concatenate([np.full(len(p["arrays"]["ready"]), p["index"], dtype=np.int32) for p in parts])
    info = {
        "matches": len(parts),
        "samples": int(len(data["ready"])),
        "seconds": time.perf_counter() - t0,
        "parity": {
            **checks,
            "rate": (checks["hit"] / checks["n"]) if checks["n"] else None,
            "gate": PARITY_GATE,
        },
        "teacher_stars_per_match": {who: sum(xs) / len(xs) for who, xs in stars.items() if xs},
        "label_share": {
            head: np.bincount(data[f"y_{head}"], minlength=data[f"m_{head}"].shape[1]).tolist() for head in HEADS
        },
        "learnable_share": {head: float(data[f"w_{head}"].mean()) for head in HEADS},
    }
    return data, info


def fit(data: dict, args, device: str):
    import torch
    import torch.nn.functional as F

    from tank.v8.model import ParallelNet, masked_logits

    torch.manual_seed(args.seed)
    gen = np.random.default_rng(args.seed)
    matches = np.unique(data["match"])
    held = set(gen.choice(matches, size=max(1, int(len(matches) * args.holdout)), replace=False).tolist())
    is_val = np.isin(data["match"], list(held))
    idx_train = np.flatnonzero(~is_val)
    idx_val = np.flatnonzero(is_val)
    net = ParallelNet(feature_dim()).to(device)
    opt = torch.optim.Adam(net.parameters(), lr=args.lr)
    lo, hi = LOADOUT_COLS

    def batch(ix, augment: bool):
        feat = torch.from_numpy(data["feat"][ix].astype(np.float32)).to(device)
        if augment:
            pick = torch.randint(0, hi - lo, (len(ix),), device=device)
            feat[:, lo:hi] = F.one_hot(pick, hi - lo).to(feat.dtype)
        out = {"feat": feat}
        for key in ("ready", "on", "ret"):
            out[key] = torch.from_numpy(data[key][ix]).to(device)
        for head in HEADS:
            out[f"y_{head}"] = torch.from_numpy(data[f"y_{head}"][ix]).to(device)
            out[f"m_{head}"] = torch.from_numpy(data[f"m_{head}"][ix]).to(device)
            out[f"w_{head}"] = torch.from_numpy(data[f"w_{head}"][ix]).to(device)
        return out

    def losses(b, pred):
        total = 0.0
        acc = {}
        for head in HEADS:
            logits = masked_logits(pred[head], b[f"m_{head}"])
            ce = F.cross_entropy(logits, b[f"y_{head}"], reduction="none")
            w = b[f"w_{head}"]
            denom = w.sum().clamp_min(1.0)
            total = total + (ce * w).sum() / denom
            hit = (logits.argmax(dim=-1) == b[f"y_{head}"]).float()
            acc[head] = float((hit * w).sum() / denom)
        ready = b["ready"]
        v = F.mse_loss(pred["value_move"], b["ret"][:, 0]) + F.mse_loss(pred["value_shoot"], b["ret"][:, 1])
        va = ((pred["value_ability"] - b["ret"][:, 2]) ** 2 * ready).sum() / ready.sum().clamp_min(1.0)
        total = total + 0.5 * (v + va)
        return total, acc, float((v + va).detach())

    history = []
    for epoch in range(1, args.epochs + 1):
        net.train()
        perm = gen.permutation(idx_train)
        t0 = time.perf_counter()
        run = 0.0
        steps = 0
        for start in range(0, len(perm), args.batch):
            b = batch(perm[start : start + args.batch], augment=True)
            pred = net(b["feat"], b["ready"], b["on"])
            loss, _acc, _v = losses(b, pred)
            opt.zero_grad()
            loss.backward()
            torch.nn.utils.clip_grad_norm_(net.parameters(), 1.0)
            opt.step()
            run += float(loss.detach())
            steps += 1
        net.eval()
        val = {"loss": 0.0, "value_mse": 0.0, **{h: 0.0 for h in HEADS}}
        nb = 0
        with torch.no_grad():
            for start in range(0, len(idx_val), args.batch):
                b = batch(idx_val[start : start + args.batch], augment=False)
                pred = net(b["feat"], b["ready"], b["on"])
                loss, acc, vm = losses(b, pred)
                val["loss"] += float(loss)
                val["value_mse"] += vm
                for h in HEADS:
                    val[h] += acc[h]
                nb += 1
        val = {k: v / max(nb, 1) for k, v in val.items()}
        row = {"epoch": epoch, "train_loss": run / max(steps, 1), "val": val, "seconds": time.perf_counter() - t0}
        history.append(row)
        print(
            f"epoch {epoch}/{args.epochs} train={row['train_loss']:.4f} val={val['loss']:.4f} "
            + " ".join(f"{h}={val[h]:.3f}" for h in HEADS)
            + f" vmse={val['value_mse']:.4f}",
            flush=True,
        )
    return net.cpu(), {"train_rows": int(len(idx_train)), "val_rows": int(len(idx_val)), "history": history}


def eval_stars(pt: Path, args) -> dict:
    """Gate (b): the clone, greedy, as [bc, v7, v5, v6] in four rotations."""
    from tank.v8 import gate_v7

    tasks = [(s, EVAL_SEED_BASE + s) for s in range(args.eval_seeds)]
    gate_v7._init(str(pt), "shield", args.ticks)
    rows = []
    try:
        for s, src in tasks:
            for r in range(4):
                stat = gate_v7._play(gate_v7.rotate([0, V812A_V7, V810_V5, V810_V6], r), src)
                rows.append(gate_v7._seat(stat, r))
    finally:
        gate_v7._STATE["pool"].close()
    stars = sum(row["stars"] for row in rows) / len(rows) if rows else None
    return {
        "n": len(rows),
        "stars_per_match": stars,
        "mean_place": sum(row["place"] for row in rows) / len(rows) if rows else None,
        "kills_per_match": sum(row["kills"] for row in rows) / len(rows) if rows else None,
        "gate": STARS_GATE,
        "pass": bool(stars is not None and stars >= STARS_GATE),
    }


def parse(argv=None) -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--out", required=True)
    p.add_argument("--matches", type=int, default=1000)
    p.add_argument("--net-share", type=float, default=0.5, help="share of matches whose 4th seat is a fresh sampling net")
    p.add_argument("--parity-rate", type=float, default=0.05)
    p.add_argument("--ticks", type=int, default=1200)
    p.add_argument("--workers", type=int, default=1)
    p.add_argument("--seed", type=int, default=0)
    p.add_argument("--seed-base", type=int, default=BC_SEED_BASE)
    p.add_argument("--epochs", type=int, default=8)
    p.add_argument("--batch", type=int, default=4096)
    p.add_argument("--lr", type=float, default=1e-3)
    p.add_argument("--holdout", type=float, default=0.05)
    p.add_argument("--eval-seeds", type=int, default=25)
    p.add_argument("--device", default="auto")
    return p.parse_args(argv)


def main(argv=None) -> int:
    import torch

    from tank.v8.model import weights_sha256

    args = parse(argv)
    if args.matches < 4 or not (0.0 <= args.net_share <= 1.0) or not (0.0 <= args.parity_rate <= 1.0):
        print("--matches >= 4, --net-share and --parity-rate in [0, 1]", file=sys.stderr)
        return 2
    device = args.device
    if device == "auto":
        device = "cuda" if torch.cuda.is_available() else "cpu"
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    print(f"bc v8.12a teachers=v5,v6,v7 matches={args.matches} net_share={args.net_share:g} device={device}", flush=True)
    data, info = collect(args)
    print(json.dumps({k: info[k] for k in ("matches", "samples", "parity", "teacher_stars_per_match")}), flush=True)
    net, fit_info = fit(data, args, device)
    pt = out / "bc.pt"
    torch.save(net.state_dict(), pt)
    evaluation = eval_stars(pt, args)
    parity_ok = info["parity"]["rate"] is not None and info["parity"]["rate"] >= PARITY_GATE
    report = {
        "version": "tank-v8.12a bc",
        "args": vars(args),
        "teachers": {
            name: hashlib.sha256((FROZEN / f"{name}.js").read_bytes()).hexdigest() for name in ("v5", "v6", "v7")
        },
        "collect": info,
        "fit": fit_info,
        "eval": evaluation,
        "gates": {"parity": parity_ok, "stars": evaluation["pass"]},
        "bc_pt": str(pt),
        "bc_sha256": weights_sha256(net),
    }
    (out / "bc.json").write_text(json.dumps(report, indent=1))
    print(json.dumps({"gates": report["gates"], "eval": evaluation, "parity": info["parity"]}, indent=1), flush=True)
    return 0 if parity_ok and evaluation["pass"] else 1


if __name__ == "__main__":
    sys.exit(main())
