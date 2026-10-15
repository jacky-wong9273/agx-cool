"""Self-play league. Ten from-scratch nets, frozen v5/v6, PPO.

Default reward is Jacky's windowed dense term + taken-out curve + place
+50/0/−40/−60. Ablations: ``place_only``, ``place_jacky``.

Dense ``−0.5×hp_lost`` is hull damage inside the 50-tick window only.
A lost life is not subtracted again there; the taken-out curve covers it.

    python -m tank.v8.train
    bash tank/v8/run.sh

CUDA when it is present (policy batch). CPU smoke otherwise, unless ``--full``.
"""

from __future__ import annotations

import argparse
import json
import math
import random
import subprocess
import sys
import time
from dataclasses import dataclass
from pathlib import Path

import torch
import torch.nn as nn
from torch.distributions import Categorical

from tank.v8.actions import commands_from_heads, fallback_act, masks, sanitize_commands
from tank.v8.constants import DEFAULT_SEED, LOADOUTS, N_BOTS, N_NETS
from tank.v8.export_js import write_module
from tank.v8.features import encode_obs, feature_dim, feature_names
from tank.v8.model import DecisionNet, export_state, head_logp, masked_logits, weights_sha256
from tank.v8.parity import check_features, check_forward
from tank.v8.sim import Match

ROOT = Path(__file__).resolve().parents[2]
FROZEN = Path(__file__).resolve().parent / "frozen"
V5 = 10
V6 = 11


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    p = argparse.ArgumentParser(description="tank v8 self-play")
    p.add_argument("--seed", type=int, default=DEFAULT_SEED)
    p.add_argument("--reward", choices=("default", "place_only", "place_jacky"), default="default")
    p.add_argument("--rounds", type=int, default=None)
    p.add_argument("--ticks", type=int, default=None)
    p.add_argument("--hidden", type=int, default=128)
    p.add_argument("--lr", type=float, default=3e-4)
    p.add_argument("--gamma", type=float, default=0.999)
    p.add_argument("--lam", type=float, default=0.95)
    p.add_argument("--clip", type=float, default=0.2)
    p.add_argument("--epochs", type=int, default=4)
    p.add_argument("--entropy", type=float, default=0.01)
    p.add_argument("--window", type=int, default=50)
    p.add_argument("--taken-c", type=float, default=2.0)
    p.add_argument("--device", default="auto")
    p.add_argument("--map", choices=("arena", "iron"), default="arena")
    p.add_argument("--out", default=str(ROOT / "tank" / "v8" / "exports"))
    p.add_argument("--eval-rounds", type=int, default=None)
    p.add_argument("--smoke", action="store_true")
    p.add_argument("--full", action="store_true")
    p.add_argument("--skip-eval", action="store_true")
    p.add_argument("--skip-frozen", action="store_true", help="debug only: replace v5/v6 with idle waits")
    return p.parse_args(argv)


def pick_device(name: str) -> str:
    if name == "auto":
        return "cuda" if torch.cuda.is_available() else "cpu"
    if name.startswith("cuda") and not torch.cuda.is_available():
        print("CUDA requested but not available; using CPU", file=sys.stderr)
        return "cpu"
    return name


def apply_defaults(args: argparse.Namespace) -> None:
    smoke = args.smoke or (not args.full and pick_device(args.device) == "cpu" and args.rounds is None)
    if args.smoke:
        smoke = True
    args.smoke = smoke and not args.full
    if args.rounds is None:
        args.rounds = 2 if args.smoke else 8
    if args.ticks is None:
        args.ticks = 100 if args.smoke else 1200
    if args.eval_rounds is None:
        args.eval_rounds = 1 if args.smoke else 3


class FrozenPool:
    def __init__(self) -> None:
        self.proc = subprocess.Popen(
            ["node", str(FROZEN / "bridge.js")],
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            text=True,
            bufsize=1,
        )
        self._rpc({"op": "load", "slot": "10", "file": str(FROZEN / "v5.js")})
        self._rpc({"op": "load", "slot": "11", "file": str(FROZEN / "v6.js")})

    def _rpc(self, msg: dict) -> dict:
        assert self.proc.stdin and self.proc.stdout
        self.proc.stdin.write(json.dumps(msg) + "\n")
        self.proc.stdin.flush()
        line = self.proc.stdout.readline()
        if not line:
            raise RuntimeError("frozen bridge closed")
        return json.loads(line)

    def reset(self, bot: int) -> None:
        self._rpc({"op": "reset", "slot": str(bot)})

    def act(self, bot: int, obs: dict) -> dict:
        res = self._rpc({"op": "act", "slot": str(bot), "obs": obs})
        if not res.get("ok"):
            return fallback_act(bool(obs.get("first")))
        out = res.get("out") or {}
        if not isinstance(out, dict) or not out.get("commands"):
            return fallback_act(bool(obs.get("first")))
        return out

    def close(self) -> None:
        try:
            if self.proc.stdin and not self.proc.stdin.closed:
                self.proc.stdin.write(json.dumps({"op": "close"}) + "\n")
                self.proc.stdin.flush()
                self.proc.stdin.close()
        except Exception:
            pass
        try:
            self.proc.wait(timeout=2)
        except Exception:
            try:
                self.proc.kill()
            except Exception:
                pass
            try:
                self.proc.wait(timeout=2)
            except Exception:
                pass
        try:
            if self.proc.stdout and not self.proc.stdout.closed:
                self.proc.stdout.close()
        except Exception:
            pass


@dataclass
class TR:
    feat: list
    mask_move: list
    mask_aim: list
    mask_fire: list
    mask_util: list
    move: int
    aim: int
    fire: int
    util: int
    logp: float
    value: float
    reward: float = 0.0
    gamma_next: float = 1.0
    done: bool = False
    loadout_feat: list | None = None
    loadout_index: int | None = None
    loadout_logp: float = 0.0


def _finite(x: float) -> bool:
    return math.isfinite(x)


def sample_loadout(net: DecisionNet, feat: list, device: str) -> tuple[int, float]:
    x = torch.tensor([feat], dtype=torch.float32, device=device)
    with torch.no_grad():
        logits = net(x)["loadout"]
        if not torch.isfinite(logits).all():
            return 0, 0.0
        dist = Categorical(logits=logits)
        a = dist.sample()
        return int(a.item()), float(dist.log_prob(a).item())


def greedy_loadout(net: DecisionNet, feat: list, device: str) -> int:
    x = torch.tensor([feat], dtype=torch.float32, device=device)
    with torch.no_grad():
        logits = net(x)["loadout"].squeeze(0)
    if not torch.isfinite(logits).all():
        return 0
    return int(torch.argmax(logits).item())


def sample_heads(net: DecisionNet, feat: list, mask: dict, device: str, greedy: bool) -> tuple[dict, float, float, bool]:
    x = torch.tensor([feat], dtype=torch.float32, device=device)
    with torch.no_grad():
        out = net(x)
    actions = {}
    logp = 0.0
    for head in ("move", "aim", "fire", "util"):
        logits = out[head]
        if not torch.isfinite(logits).all():
            return {"move": 0, "aim": 0, "fire": 0, "util": 0}, 0.0, 0.0, False
        m = torch.tensor([mask[head]], dtype=torch.float32, device=device)
        dist = Categorical(logits=masked_logits(logits, m))
        if greedy:
            masked = masked_logits(logits, m).squeeze(0)
            a = torch.argmax(masked).view(1)
        else:
            a = dist.sample()
        actions[head] = int(a.item())
        logp += float(dist.log_prob(a).item())
    value = float(out["value"].reshape(-1)[0].item())
    if not _finite(logp) or not _finite(value):
        return {"move": 0, "aim": 0, "fire": 0, "util": 0}, 0.0, 0.0, False
    return actions, logp, value, True


def skill_for(bot: int) -> str | None:
    if bot < 4:
        return LOADOUTS[bot]
    if bot in (V5, V6):
        # Both tipped scripts are shield: v5 star-farm and v6 low-hp D1–D5.
        return "shield"
    return None  # free net


def partition(rng: random.Random) -> list[list[int]]:
    seats = list(range(N_BOTS))
    rng.shuffle(seats)
    return [seats[0:4], seats[4:8], seats[8:12]]


def forced_order(order: list[int], seed: int) -> random.Random:
    """Random whose first shuffle is ``order``. Match seeds stay seeded."""
    rng = random.Random(seed)
    frozen = list(order)

    def _shuffle(seq):
        seq[:] = frozen

    rng.shuffle = _shuffle
    return rng


@dataclass
class SeatRT:
    bot: int
    open: TR | None = None
    acc: float = 0.0
    gnext: float = 1.0
    loadout_once: tuple | None = None
    used_loadout: bool = False


def play_round(nets, pool, rng, args, device, greedy: bool) -> tuple[dict, list]:
    groups = partition(rng)
    matches = []
    runtimes = []
    traj = {i: [] for i in range(N_NETS)}
    for gi, bots in enumerate(groups):
        skills = []
        for bot in bots:
            skills.append(skill_for(bot) or "shield")
        match = Match(
            seed=rng.randrange(1 << 30),
            map_name=args.map,
            max_ticks=args.ticks,
            reward_mode=args.reward,
            window=args.window,
            taken_c=args.taken_c,
            loadouts=skills,
        )
        seats = []
        for seat, bot in enumerate(bots):
            rt = SeatRT(bot=bot)
            if skill_for(bot) is None:
                match.tanks[seat].skill = ""
                obs = match.observation(seat, consume=False)
                feat = encode_obs(obs)
                if greedy:
                    idx = greedy_loadout(nets[bot], feat, device)
                    lp = 0.0
                else:
                    idx, lp = sample_loadout(nets[bot], feat, device)
                match.tanks[seat].skill = LOADOUTS[idx]
                rt.loadout_once = (feat, idx, lp)
            seats.append(rt)
        matches.append(match)
        runtimes.append(seats)
        if pool:
            for bot in bots:
                if bot >= N_NETS:
                    pool.reset(bot)

    alive = [True] * len(matches)
    while any(alive):
        grouped: dict[int, list] = {}
        for mi, (match, seats) in enumerate(zip(matches, runtimes)):
            if not alive[mi]:
                continue
            if match.tick >= match.max_ticks:
                alive[mi] = False
                continue
            acting = match.begin()
            for seat in acting:
                rt = seats[seat]
                if rt.open is not None and rt.bot < N_NETS:
                    rt.open.reward = rt.acc
                    rt.open.gamma_next = rt.gnext
                    traj[rt.bot].append(rt.open)
                    rt.open = None
                    rt.acc = 0.0
                    rt.gnext = 1.0
                obs = match.observation(seat)
                if rt.bot >= N_NETS:
                    if pool:
                        out = pool.act(rt.bot, obs)
                        if obs.get("first") and out.get("loadout") in LOADOUTS:
                            match.tanks[seat].skill = out["loadout"]
                        cmds = sanitize_commands(out.get("commands"), obs)
                    else:
                        cmds = [{"type": "wait"}]
                    match.tanks[seat].queue = cmds
                    continue
                feat = encode_obs(obs)
                mask = masks(obs)
                actions, logp, value, ok = sample_heads(nets[rt.bot], feat, mask, device, greedy)
                if not ok:
                    cmds = fallback_act()["commands"]
                    actions = {"move": 0, "aim": int(obs["me"].get("turret") or 0) % 8, "fire": 0, "util": 0}
                    logp, value = 0.0, 0.0
                else:
                    cmds = commands_from_heads(obs, actions["move"], actions["aim"], actions["fire"], actions["util"])
                tr = TR(
                    feat=feat,
                    mask_move=mask["move"],
                    mask_aim=mask["aim"],
                    mask_fire=mask["fire"],
                    mask_util=mask["util"],
                    move=actions["move"],
                    aim=actions["aim"],
                    fire=actions["fire"],
                    util=actions["util"],
                    logp=logp,
                    value=value,
                )
                if rt.loadout_once and not rt.used_loadout:
                    tr.loadout_feat, tr.loadout_index, tr.loadout_logp = rt.loadout_once
                    rt.used_loadout = True
                rt.open = tr
                match.tanks[seat].queue = cmds
            # seats that were not acting keep their queues (mid-go)
        for mi, (match, seats) in enumerate(zip(matches, runtimes)):
            if not alive[mi]:
                continue
            # decisions already written onto queues; finish() would overwrite
            # empty queues. Pass nothing and let pre-set queues stand.
            # finish() sets queues only for seats_to_act — those queues are
            # already filled, and seats_to_act is now empty. Good.
            rewards, done = match.finish({})
            for s, rt in enumerate(seats):
                rt.acc += rt.gnext * rewards[s]
                rt.gnext *= args.gamma
            if done:
                alive[mi] = False
                for s, rt in enumerate(seats):
                    if rt.bot >= N_NETS:
                        continue
                    if rt.open is not None:
                        rt.open.reward = rt.acc
                        rt.open.gamma_next = rt.gnext
                        rt.open.done = True
                        traj[rt.bot].append(rt.open)
                        rt.open = None
                    elif traj[rt.bot]:
                        traj[rt.bot][-1].reward += rt.acc
                        traj[rt.bot][-1].done = True
    stats = []
    for match, seats in zip(matches, runtimes):
        stats.append(
            {
                "bots": [rt.bot for rt in seats],
                "places": match.places(),
                "scores": [t.score() for t in match.tanks],
                "loadouts": [t.skill for t in match.tanks],
            }
        )
    return traj, stats


def gae(trs: list[TR], lam: float) -> tuple[list[float], list[float]]:
    advs = [0.0] * len(trs)
    adv = 0.0
    for i in range(len(trs) - 1, -1, -1):
        t = trs[i]
        next_v = 0.0 if t.done or i + 1 >= len(trs) else trs[i + 1].value
        boot = 0.0 if t.done else t.gamma_next * next_v
        delta = t.reward + boot - t.value
        cont = 0.0 if t.done else t.gamma_next * lam
        adv = delta + cont * adv
        advs[i] = adv
    rets = [advs[i] + trs[i].value for i in range(len(trs))]
    return advs, rets


def ppo_update(net: DecisionNet, opt, trs: list[TR], args, device: str) -> dict:
    if len(trs) < 2:
        return {"skipped": 1}
    advs, rets = gae(trs, args.lam)
    adv_t = torch.tensor(advs, dtype=torch.float32, device=device)
    if float(adv_t.std()) > 1e-6:
        adv_t = (adv_t - adv_t.mean()) / (adv_t.std() + 1e-8)
    ret_t = torch.tensor(rets, dtype=torch.float32, device=device)
    feat = torch.tensor([t.feat for t in trs], dtype=torch.float32, device=device)
    old = torch.tensor([t.logp for t in trs], dtype=torch.float32, device=device)
    mv = torch.tensor([t.move for t in trs], dtype=torch.long, device=device)
    am = torch.tensor([t.aim for t in trs], dtype=torch.long, device=device)
    fr = torch.tensor([t.fire for t in trs], dtype=torch.long, device=device)
    ut = torch.tensor([t.util for t in trs], dtype=torch.long, device=device)
    mm = torch.tensor([t.mask_move for t in trs], dtype=torch.float32, device=device)
    ma = torch.tensor([t.mask_aim for t in trs], dtype=torch.float32, device=device)
    mf = torch.tensor([t.mask_fire for t in trs], dtype=torch.float32, device=device)
    mu = torch.tensor([t.mask_util for t in trs], dtype=torch.float32, device=device)
    last = None
    for _ in range(args.epochs):
        out = net(feat)
        lp = 0
        ent = 0
        for head, act, mask in (
            ("move", mv, mm),
            ("aim", am, ma),
            ("fire", fr, mf),
            ("util", ut, mu),
        ):
            hlp, hent = head_logp(out[head], mask, act)
            lp = lp + hlp
            ent = ent + hent
        ratio = torch.exp(lp - old)
        surr = ratio * adv_t
        clipped = torch.clamp(ratio, 1.0 - args.clip, 1.0 + args.clip) * adv_t
        loss = -torch.min(surr, clipped).mean() + 0.5 * nn.functional.mse_loss(out["value"], ret_t) - args.entropy * ent.mean()
        load_terms = []
        for i, t in enumerate(trs):
            if t.loadout_index is None or t.loadout_feat is None:
                continue
            lx = torch.tensor([t.loadout_feat], dtype=torch.float32, device=device)
            logits = net(lx)["loadout"]
            dist = Categorical(logits=logits)
            choice = torch.tensor([t.loadout_index], dtype=torch.long, device=device)
            nlp = dist.log_prob(choice)
            lratio = torch.exp(nlp - t.loadout_logp)
            adv = adv_t[i].detach()
            load_terms.append(-torch.min(lratio * adv, torch.clamp(lratio, 1.0 - args.clip, 1.0 + args.clip) * adv))
        if load_terms:
            loss = loss + torch.stack(load_terms).mean()
        opt.zero_grad()
        loss.backward()
        nn.utils.clip_grad_norm_(net.parameters(), 0.5)
        opt.step()
        last = float(loss.detach().cpu())
    return {"loss": last, "n": len(trs)}


def summarize_eval(stats: list) -> dict:
    per = {i: {"place": [], "score": [], "vs_frozen_place": [], "vs_frozen_score": []} for i in range(N_NETS)}
    for st in stats:
        frozen = V5 in st["bots"] or V6 in st["bots"]
        for seat, bot in enumerate(st["bots"]):
            if bot >= N_NETS:
                continue
            per[bot]["place"].append(st["places"][seat])
            per[bot]["score"].append(st["scores"][seat])
            if frozen:
                per[bot]["vs_frozen_place"].append(st["places"][seat])
                per[bot]["vs_frozen_score"].append(st["scores"][seat])

    def avg(xs):
        return sum(xs) / len(xs) if xs else None

    report = {}
    for i in range(N_NETS):
        report[str(i)] = {
            "loadout_lock": LOADOUTS[i] if i < 4 else "free",
            "n": len(per[i]["place"]),
            "mean_place": avg(per[i]["place"]),
            "mean_score": avg(per[i]["score"]),
            "vs_v5_v6_n": len(per[i]["vs_frozen_place"]),
            "vs_v5_v6_mean_place": avg(per[i]["vs_frozen_place"]),
            "vs_v5_v6_mean_score": avg(per[i]["vs_frozen_score"]),
        }
    return report


def choose_best(report: dict) -> int:
    def key(i: int):
        row = report[str(i)]
        place = row["mean_place"]
        score = row["mean_score"]
        if place is None:
            return (99, 0, i)
        return (place, -(score or 0), i)

    return min(range(N_NETS), key=key)


def export_all(nets, report, out: Path, device: str) -> dict:
    out.mkdir(parents=True, exist_ok=True)
    hashes = {}
    chosen = {}
    for i, net in enumerate(nets):
        if i < 4:
            loadout = LOADOUTS[i]
        else:
            # Bake the greedy loadout on a zeroed vector of the right width
            # so a free net still emits one legal string. Eval frequency wins
            # when we have it; otherwise the loadout head on a zero feature.
            feat = [0.0] * feature_dim()
            loadout = LOADOUTS[greedy_loadout(net, feat, device)]
        chosen[str(i)] = loadout
        write_module(out / f"net_{i:02d}.js", net, loadout)
        hashes[str(i)] = weights_sha256(net)
        (out / f"net_{i:02d}.weights.json").write_text(
            json.dumps({"loadout": loadout, "sha256": hashes[str(i)], "state": export_state(net)})
        )
    best = choose_best(report) if report else 0
    best_src = (out / f"net_{best:02d}.js").read_text()
    (out / "best.js").write_text(best_src)
    return {"best": best, "loadouts": chosen, "sha256": hashes}


def main(argv: list[str] | None = None) -> dict:
    args = parse_args(argv)
    apply_defaults(args)
    device = pick_device(args.device)
    random.seed(args.seed)
    torch.manual_seed(args.seed)
    dim = feature_dim()
    assert dim == len(feature_names())
    nets = [DecisionNet(dim, args.hidden).to(device) for _ in range(N_NETS)]
    opts = [torch.optim.Adam(net.parameters(), lr=args.lr) for net in nets]
    pool = None if args.skip_frozen else FrozenPool()
    rng = random.Random(args.seed)
    print(
        f"tank v8 seed={args.seed} device={device} reward={args.reward} "
        f"rounds={args.rounds} ticks={args.ticks} hidden={args.hidden} features={dim} smoke={args.smoke}",
        flush=True,
    )
    train_t0 = time.perf_counter()
    try:
        for rnd in range(args.rounds):
            rnd_t0 = time.perf_counter()
            traj, stats = play_round(nets, pool, rng, args, device, greedy=False)
            losses = []
            for i, net in enumerate(nets):
                info = ppo_update(net, opts[i], traj[i], args, device)
                if "loss" in info:
                    losses.append(info["loss"])
            print(
                f"round {rnd + 1}/{args.rounds} transitions={sum(len(traj[i]) for i in range(N_NETS))} "
                f"mean_loss={sum(losses) / len(losses) if losses else 0:.4f} "
                f"matches={len(stats)} elapsed={time.perf_counter() - rnd_t0:.2f}s",
                flush=True,
            )
        train_seconds = time.perf_counter() - train_t0
        report = {}
        if not args.skip_eval:
            held = random.Random(args.seed + 10007)
            eval_stats = []
            for _ in range(args.eval_rounds):
                _traj, stats = play_round(nets, pool, held, args, device, greedy=True)
                eval_stats.extend(stats)
            if not args.smoke:
                for i in range(N_NETS):
                    others = (i + 1) % N_NETS
                    bots = [i, V5, V6, others]
                    rest = [b for b in range(N_BOTS) if b not in bots]
                    held.shuffle(rest)
                    _traj, stats = play_round(
                        nets, pool, forced_order(bots + rest, args.seed + 5000 + i), args, device, greedy=True
                    )
                    eval_stats.extend(stats[:1])
            else:
                bots = [0, V5, V6, 4]
                rest = [b for b in range(N_BOTS) if b not in bots]
                _traj, stats = play_round(
                    nets, pool, forced_order(bots + rest, args.seed + 5000), args, device, greedy=True
                )
                eval_stats.extend(stats[:1])
            report = summarize_eval(eval_stats)
        out = Path(args.out)
        exported = export_all(nets, report, out, device)
        # Holdout features: real observations + uniform noise in [-1, 1].
        probe = Match(seed=args.seed, map_name="iron", max_ticks=30, reward_mode=args.reward)
        obs_list = []
        seats = probe.begin()
        for s in seats:
            obs_list.append(probe.observation(s))
        worst_feat = check_features(obs_list, out / "_parity")
        gen = random.Random(args.seed + 17)
        vectors = [[gen.uniform(-1, 1) for _ in range(dim)] for _ in range(8)]
        # Also one real encoded obs.
        vectors.append(encode_obs(obs_list[0]))
        worst_fwd = check_forward(nets[exported["best"]], vectors, out / "_parity", exported["loadouts"][str(exported["best"])])
        summary = {
            "seed": args.seed,
            "device": device,
            "reward": args.reward,
            "window": args.window,
            "taken_c": args.taken_c,
            "rounds": args.rounds,
            "ticks": args.ticks,
            "hidden": args.hidden,
            "feature_dim": dim,
            "smoke": args.smoke,
            "train_seconds": round(train_seconds, 3),
            "eval": report,
            "export": {k: exported[k] for k in ("best", "loadouts", "sha256")},
            "parity_feature_max_abs": worst_feat,
            "parity_forward_max_abs": worst_fwd,
            "schema": 1,
        }
        (out / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
        (out / "holdout_features.json").write_text(json.dumps({"seed": args.seed, "vectors": vectors}) + "\n")
        print(
            f"best net_{exported['best']:02d} loadout={exported['loadouts'][str(exported['best'])]} "
            f"sha256={exported['sha256'][str(exported['best'])][:16]} "
            f"feature_parity={worst_feat:.3e} forward_parity={worst_fwd:.3e}",
            flush=True,
        )
        if worst_feat > 1e-9 or worst_fwd > 1e-5:
            print("PARITY FAIL", file=sys.stderr)
            sys.exit(1)
        return summary
    finally:
        if pool:
            pool.close()


if __name__ == "__main__":
    main()
