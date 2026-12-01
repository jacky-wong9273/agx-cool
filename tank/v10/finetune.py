"""Outcome-weighted fine-tune of the finished tank v10 actor on our official MAIN traces.

The starting weights are the league checkpoint (``runs/main1/weights/latest.bin``,
sha256 ``a9759ab1…``). The update is actor-only. A frozen copy of that checkpoint
is the KL reference, so the step stays near the league policy. Place weights
upweight decisions from good official placements and put no pull on a last-place
match. Rows the option list cannot say are dropped. This supplements the
finished self-play run. It does not start a new league, does not call ``fit``,
and does not read another bot's actions or weights.

The step size follows ``update``: a linear warmup over ``warmup_epochs`` from a
fresh Adam, then a cosine from ``lr`` down to ``lr_end``. Only full minibatches
are stepped. A step that moves a minibatch past ``kl_stop * kl_target`` from
the frozen copy is undone and the rest of the schedule is divided by
``kl_backoff``; the overshoot after ``kl_backoffs`` such cuts ends the run. The
saved weights are the epoch with the lowest holdout NLL, epoch 0 (the league
weights) included.

    python3 -m tank.v10.finetune --config tank/v10/config.finetune.json

A later official dump is the same command with ``--data`` pointed at the new
directory and ``--out`` pointed at a new run directory. The league directory
is never the output, and a directory that already holds a fine-tune is refused.
"""

from __future__ import annotations

import argparse
import copy
import hashlib
import json
import math
import os
import sys
import tempfile
import time

import numpy as np
import torch
import torch.nn.functional as Fn

from . import VERSION
from .export import FORBIDDEN, LIMITS
from .fit import NOT_SAID, coverage
from .model import Actor
from .official import LOADOUT, corpus_blocker, load_matches, place_weights, split_holdout
from .spec import AGENT_JS, REPO, load

BASE_SHA256 = "a9759ab1ae8184c249c0b667e3ada868e8746ad70192cdc0f096f96493fc2ad4"
BASE_DECISIONS = 2000107094
BARS = {"seat_cpu_s": 5.0, "call_ms": 50.0, "init_s": 1.0}
# config.json ppo.lr_actor, the league actor's starting rate
LEAGUE_LR = 3e-4


def sha256_file(path: str) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def assert_bars() -> None:
    for name, value in BARS.items():
        if LIMITS[name] != value:
            raise SystemExit(
                f"seat bar {name} is {LIMITS[name]}; the documented bar is {value}. "
                "This fine-tune does not run with a loosened bar."
            )


def league_dir(weights: str) -> str:
    return os.path.dirname(os.path.dirname(os.path.abspath(weights)))


def assert_out(out: str, weights: str) -> None:
    out_abs = os.path.abspath(out)
    for name in FORBIDDEN:
        if out_abs == os.path.join(REPO, name) or out_abs.endswith(os.sep + name):
            raise SystemExit(f"refusing to write {name}")
    if out_abs == league_dir(weights):
        raise SystemExit(f"refusing to write the fine-tune into the league run {out_abs}")


def assert_fresh(out: str) -> None:
    for name in (os.path.join("weights", "latest.bin"), "finetune.json"):
        if os.path.exists(os.path.join(out, name)):
            raise SystemExit(
                f"{out} already holds a fine-tune ({name}). Point --out at a new directory; "
                "an earlier fly stays where it is."
            )


def check_update(update: dict) -> None:
    """Refuse a schedule outside the small-step envelope."""
    lr = float(update["lr"])
    if not (0 < lr < LEAGUE_LR):
        raise SystemExit(f"lr {lr} is not a small step under the league actor lr {LEAGUE_LR}")
    end = float(update.get("lr_end", lr))
    if not (0 < end <= lr):
        raise SystemExit(f"lr_end {end} must be positive and at most lr {lr}")
    epochs = int(update["epochs"])
    if epochs < 1:
        raise SystemExit("epochs must be at least 1")
    warm = float(update.get("warmup_epochs", 0))
    if not (0 <= warm < epochs):
        raise SystemExit(f"warmup_epochs {warm} must be at least 0 and under epochs {epochs}")
    if update["kl_coef"] <= 0:
        raise SystemExit("kl_coef must stay positive: this is not a pure behaviour clone")
    if not (update["kl_target"] > 0 and update["kl_stop"] >= 1):
        raise SystemExit("kl_target must be positive and kl_stop at least 1")
    cuts = update.get("kl_backoffs", 0)
    if isinstance(cuts, bool) or not isinstance(cuts, int) or cuts < 0:
        raise SystemExit(f"kl_backoffs {cuts!r} must be a whole number >= 0")
    if cuts and float(update.get("kl_backoff", 1.5)) <= 1:
        raise SystemExit("kl_backoff must be above 1 when kl_backoffs is set")


def lr_at(step: int, total: int, warmup: int, peak: float, end: float) -> float:
    """Rate of optimizer step ``step`` (from 0) of ``total``: linear warmup to ``peak``, then a cosine to ``end``."""
    if step < warmup:
        return peak * (step + 1) / warmup
    rest = total - warmup
    if rest <= 1:
        return peak
    p = min(1.0, (step - warmup) / (rest - 1))
    return end + (peak - end) * 0.5 * (1.0 + math.cos(math.pi * p))


def assert_weights(path: str, expect: str) -> np.ndarray:
    if not os.path.isfile(path):
        raise SystemExit(
            f"missing {path}\nexpected sha256 {expect}\n"
            "The finished Stage 2 file is $HOME/tank/runs/main1/weights/latest.bin "
            "from the 2e9 run. It is not in git."
        )
    digest = sha256_file(path)
    if digest != expect:
        raise SystemExit(f"weights sha256 {digest}\nexpected {expect}")
    blob = np.fromfile(path, dtype="<f4")
    return blob


def _label_chunk(payload: tuple) -> list:
    """Label a list of matches in one Node process. Spawn-safe."""
    spec, matches = payload
    from tank.sim.jshost import JsHost

    out = []
    with tempfile.TemporaryDirectory() as tmp, JsHost() as host:
        zero = os.path.join(tmp, "zero.bin")
        np.zeros(spec["params"], "<f4").tofile(zero)
        host.put("zero", zero)
        host.load("lab", file=AGENT_JS, shared={"V10_WEIGHTS": "zero"})
        for match in matches:
            try:
                host.call("lab", "v10_reset", {
                    "trace": True, "maxTicks": int(match["max_ticks"]),
                    "loadout": match.get("loadout") or LOADOUT, "mode": "argmax",
                })
                for row in match["rows"]:
                    host.call("lab", "v10_label", row["observation"], row["action"])
                rec = np.frombuffer(host.call("lab", "v10_take"), dtype="<f4").reshape(-1, spec["rec"]).copy()
                lab = np.frombuffer(host.call("lab", "v10_take_labels"), dtype="<f4").reshape(-1, spec["labelCols"]).copy()
                if len(rec) != len(match["rows"]) or len(lab) != len(rec):
                    raise RuntimeError(f"{len(rec)} labelled rows for {len(match['rows'])} decisions")
                out.append({"job_id": match["job_id"], "rec": rec, "lab": lab})
            except Exception as exc:
                out.append({"job_id": match["job_id"], "error": f"{type(exc).__name__}: {exc}"[:300]})
    return out


def label_matches(spec: dict, matches: list[dict], workers: int) -> tuple[list[dict], list[dict]]:
    if not matches:
        return [], []
    if workers <= 1:
        chunks = _label_chunk((spec, matches))
    else:
        import multiprocessing as mp

        n = min(workers, len(matches))
        chunks_in = [matches[i::n] for i in range(n)]
        with mp.get_context("spawn").Pool(n) as pool:
            parts = pool.map(_label_chunk, [(spec, chunk) for chunk in chunks_in])
        chunks = [row for part in parts for row in part]
    good, bad = [], []
    by_id = {row["job_id"]: row for row in chunks}
    for match in matches:
        row = by_id.get(match["job_id"])
        if not row or row.get("error"):
            bad.append({"job_id": match["job_id"], "why": (row or {}).get("error", "no label rows")})
            continue
        good.append({**{k: match[k] for k in ("job_id", "place", "created_at", "opponents")},
                     "rec": row["rec"], "lab": row["lab"]})
    return good, bad


def stack(labeled: list[dict], weights: dict[int, float]) -> dict:
    """Keep rows the option list can say and whose place weight is positive."""
    recs, labs, ws = [], [], []
    unsaid = zero = 0
    for match in labeled:
        lab = match["lab"]
        said = (lab[:, 2].astype(np.int64) & NOT_SAID) == 0
        unsaid += int((~said).sum())
        w = np.where(said, np.float32(weights[match["place"]]), np.float32(0))
        keep = w > 0
        zero += int((~keep & said).sum())
        if keep.any():
            recs.append(match["rec"][keep])
            labs.append(lab[keep])
            ws.append(w[keep])
    if not recs:
        return {"rec": np.zeros((0, 1), np.float32), "lab": np.zeros((0, 3), np.float32),
                "w": np.zeros((0,), np.float32), "unsaid": unsaid, "zero_weight": zero}
    return {"rec": np.concatenate(recs), "lab": np.concatenate(labs), "w": np.concatenate(ws),
            "unsaid": unsaid, "zero_weight": zero}


def policy_kl(actor: Actor, base: Actor, rec: torch.Tensor) -> torch.Tensor:
    """KL(actor || frozen base) per row: hull, turret given the recorded hull, legal coins.

    Illegal hull and turret slots are masked the same way in both actors, from
    the record, so their contribution is zero.
    """
    layout = actor.layout
    tail = rec[:, layout.tail :]
    h1, gh, lh = actor._trunk(rec)
    with torch.no_grad():
        h1b, ghb, lhb = base._trunk(rec)
    a_h = tail[:, 0].long()
    lt = actor._turret(rec, h1, gh, a_h)
    with torch.no_grad():
        ltb = base._turret(rec, h1b, ghb, a_h)

    def cat(logp, logq):
        p = logp.exp()
        return torch.where(p > 0, p * (logp - logq), torch.zeros_like(p)).sum(1)

    u = h1 @ actor.Wu.t() + actor.bu
    with torch.no_grad():
        ub = h1b @ base.Wu.t() + base.bu
    p = torch.sigmoid(u)
    legal = tail[:, [2, 4]]
    bern = p * (Fn.logsigmoid(u) - Fn.logsigmoid(ub)) + (1 - p) * (Fn.logsigmoid(-u) - Fn.logsigmoid(-ub))
    return cat(lh, lhb) + cat(lt, ltb) + (legal * bern).sum(1)


def weighted_nll(actor: Actor, rec: torch.Tensor, lab: torch.Tensor, weight: torch.Tensor) -> torch.Tensor:
    ll = actor.imitate(rec, lab)["ll"]
    mass = weight.sum()
    if float(mass.detach()) == 0:
        return ll.sum() * 0.0
    return -(ll * weight).sum() / mass


def measure(actor: Actor, rows: dict, device: torch.device, base: Actor | None = None, batch: int = 4096) -> dict:
    """Weighted NLL, the share of rows whose argmax decision is inside the label, and mean KL to ``base``.

    When the labels are this base's own argmax play, ``agree`` is the share of
    decisions the deployed (argmax) policy still makes the same way.
    """
    out = {"nll": None, "agree": None, "kl": None}
    if len(rows["w"]) == 0 or float(rows["w"].sum()) == 0:
        return out
    actor.eval()
    total = mass = agree = kl = 0.0
    with torch.no_grad():
        for i in range(0, len(rows["w"]), batch):
            rec = torch.from_numpy(rows["rec"][i : i + batch]).to(device)
            lab = torch.from_numpy(rows["lab"][i : i + batch]).to(device)
            w = torch.from_numpy(rows["w"][i : i + batch]).to(device)
            res = actor.imitate(rec, lab)
            total += float((-res["ll"] * w).sum())
            mass += float(w.sum())
            agree += float(res["agree_all"].sum())
            if base is not None:
                kl += float(policy_kl(actor, base, rec).sum())
    actor.train()
    n = len(rows["w"])
    out["nll"] = total / mass
    out["agree"] = agree / n
    if base is not None:
        out["kl"] = kl / n
    return out


def _cpu_state(actor: Actor) -> dict:
    return {k: v.detach().cpu().clone() for k, v in actor.state_dict().items()}


def train_loop(actor: Actor, base: Actor, train_rows: dict, hold_rows: dict, update: dict, device: torch.device, *,
               seed: int, rise: float, patience: int | None = None, deadline: float | None = None) -> dict:  # fmt: skip
    """Run the schedule in ``update`` and leave ``actor`` holding the weights to save.

    Returns the stop reason, the epoch rows and the schedule. With a holdout the
    kept weights are those of the epoch with the lowest holdout NLL (epoch 0 is
    the league weights). Without one they are the last weights.
    """
    n = len(train_rows["w"])
    mb = max(1, min(int(update["minibatch"]), n))
    per_epoch = n // mb
    epochs = int(update["epochs"])
    total = per_epoch * epochs
    warmup = int(round(float(update.get("warmup_epochs", 0)) * per_epoch))
    peak = float(update["lr"])
    end = float(update.get("lr_end", peak))
    kl_coef = float(update["kl_coef"])
    ceiling = float(update["kl_stop"]) * float(update["kl_target"])
    backoff = float(update.get("kl_backoff", 1.5))
    cuts = int(update.get("kl_backoffs", 0))
    clip = float(update["max_grad_norm"])
    opt = torch.optim.Adam(actor.parameters(), lr=lr_at(0, total, warmup, peak, end), eps=1e-5)
    rng = np.random.default_rng(seed)
    hold_before = measure(actor, hold_rows, device, base)
    best_nll, best_epoch, best_state = hold_before["nll"], 0, _cpu_state(actor)
    since_best = 0
    scale = 1.0
    undone = 0
    step = 0
    stop = None
    log = []
    t0 = time.monotonic()
    for epoch in range(epochs):
        if deadline is not None and time.monotonic() >= deadline:
            stop = "max_hours"
            break
        order = rng.permutation(n)
        actor.train()
        kls: list[float] = []
        last_kl = 0.0
        lr = 0.0
        steps = undone_epoch = 0
        for start in range(0, per_epoch * mb, mb):
            if deadline is not None and time.monotonic() >= deadline:
                stop = "max_hours"
                break
            idx = order[start : start + mb]
            rec = torch.from_numpy(train_rows["rec"][idx]).to(device)
            lab = torch.from_numpy(train_rows["lab"][idx]).to(device)
            w = torch.from_numpy(train_rows["w"][idx]).to(device)
            lr = lr_at(step, total, warmup, peak, end) * scale
            for g in opt.param_groups:
                g["lr"] = lr
            before = {k: v.detach().clone() for k, v in actor.state_dict().items()}
            opt_before = copy.deepcopy(opt.state_dict())
            opt.zero_grad(set_to_none=True)
            loss = weighted_nll(actor, rec, lab, w) + kl_coef * policy_kl(actor, base, rec).mean()
            loss.backward()
            torch.nn.utils.clip_grad_norm_(actor.parameters(), clip)
            opt.step()
            with torch.no_grad():
                stepped = float(policy_kl(actor, base, rec).mean())
            step += 1
            steps += 1
            last_kl = stepped
            if stepped > ceiling:
                actor.load_state_dict(before)
                opt.load_state_dict(opt_before)
                undone += 1
                undone_epoch += 1
                if undone > cuts:
                    stop = "kl"
                    break
                scale /= backoff
                continue
            kls.append(stepped)
        hold = measure(actor, hold_rows, device, base)
        row = {
            "epoch": epoch + 1, "steps": steps, "undone": undone_epoch, "lr": lr, "lr_scale": scale,
            "train_nll": measure(actor, train_rows, device)["nll"], "holdout_nll": hold["nll"],
            "holdout_agree": hold["agree"], "holdout_kl": hold["kl"], "minibatch_kl": last_kl,
            "kl_mean": sum(kls) / len(kls) if kls else None, "kl_max": max(kls) if kls else None,
            "seconds": round(time.monotonic() - t0, 3),
        }  # fmt: skip
        log.append(row)
        print(json.dumps(row), flush=True)
        if best_nll is None:
            best_epoch, best_state = epoch + 1, _cpu_state(actor)
        elif hold["nll"] > hold_before["nll"] * (1.0 + rise):
            stop = stop or "holdout_nll"
        elif hold["nll"] < best_nll:
            best_nll, best_epoch, best_state = hold["nll"], epoch + 1, _cpu_state(actor)
            since_best = 0
        else:
            since_best += 1
            if stop is None and patience and since_best >= patience:
                stop = "holdout_plateau"
        if stop:
            break
    actor.load_state_dict(best_state)
    actor.eval()
    return {
        "stop": stop, "epochs": len(log), "best_epoch": best_epoch, "log": log, "kl_undone": undone, "lr_scale": scale,
        "holdout_before": hold_before, "train_seconds": round(time.monotonic() - t0, 3),
        "schedule": {"minibatch": mb, "steps_per_epoch": per_epoch, "dropped_tail_rows": n - per_epoch * mb,
                     "total_steps": total, "warmup_steps": warmup, "lr_peak": peak, "lr_end": end,
                     "kl_ceiling": ceiling, "kl_backoff": backoff, "kl_backoffs": cuts, "holdout_patience": patience},
    }  # fmt: skip


def _device(name: str) -> torch.device:
    if name == "auto":
        return torch.device("cuda" if torch.cuda.is_available() else "cpu")
    return torch.device(name)


def run(cfg: dict, weights: str, data: str, out: str) -> dict:
    assert_bars()
    assert_out(out, weights)
    assert_fresh(out)
    update = cfg["update"]
    check_update(update)
    patience = cfg.get("holdout_patience")
    if patience is not None and (isinstance(patience, bool) or not isinstance(patience, int) or patience < 1):
        raise SystemExit(f"holdout_patience {patience!r} must be a whole number >= 1, or left out")
    spec = load()
    expect = cfg["weights_sha256"]
    blob = assert_weights(weights, expect)
    if blob.size != spec["params"]:
        raise SystemExit(f"{weights} has {blob.size} floats, the actor has {spec['params']}")
    table = place_weights(cfg["place_weight"])
    if cfg["rollout"]["workers"] != 4:
        raise SystemExit("rollout.workers is pinned at 4 for this farm (cpus-per-task 4, no bench winner in tree)")
    blocked = corpus_blocker(data)
    if blocked:
        raise SystemExit(blocked)
    matches, rejected = load_matches(data, cfg["code_hash"], cfg.get("loadout", LOADOUT))
    if not matches:
        raise SystemExit(f"no official MAIN matches in {data}; rejected {len(rejected)}")
    train_m, hold_m = split_holdout(matches, cfg.get("holdout_share", 0.2))
    workers = int(cfg["rollout"]["workers"])
    # unit tests label in-process; the sbatch does not set this
    if os.environ.get("TANK_FINETUNE_WORKERS") == "0":
        workers = 0
    t0 = time.monotonic()
    print(f"======== VERSION {VERSION} official finetune ========", flush=True)
    print(f"matches {len(matches)} train {len(train_m)} holdout {len(hold_m)} label_workers {workers}", flush=True)
    labeled, failed = label_matches(spec, train_m + hold_m, workers)
    label_seconds = round(time.monotonic() - t0, 3)
    failed_ids = {row["job_id"] for row in failed}
    train_rows = stack([m for m in labeled if m["job_id"] not in {x["job_id"] for x in hold_m} and m["job_id"] not in failed_ids], table)
    hold_rows = stack([m for m in labeled if m["job_id"] in {x["job_id"] for x in hold_m}], table)
    for match in train_m + hold_m:
        match.pop("rows", None)
    if len(train_rows["w"]) == 0:
        raise SystemExit("no positive-weight decisions to update")
    device = _device(cfg.get("device", "auto"))
    torch.manual_seed(int(cfg["seed"]))
    actor = Actor(spec, seed=int(cfg["seed"]))
    base = Actor(spec, seed=int(cfg["seed"]) + 1)
    actor.load_blob(blob)
    base.load_blob(blob)
    actor.to(device)
    base.to(device)
    base.eval()
    for p in base.parameters():
        p.requires_grad_(False)
    train_before = measure(actor, train_rows, device)
    result = train_loop(actor, base, train_rows, hold_rows, update, device, seed=int(cfg["seed"]),
                        rise=float(cfg["holdout_nll_rise"]), patience=patience,
                        deadline=t0 + float(update["max_hours"]) * 3600.0)  # fmt: skip
    hold_before = result["holdout_before"]
    hold_after = measure(actor, hold_rows, device, base)
    train_after = measure(actor, train_rows, device)
    log = result["log"]
    os.makedirs(os.path.join(out, "weights"), exist_ok=True)
    latest = actor.blob()
    weight_path = os.path.join(out, "weights", "latest.bin")
    latest.tofile(weight_path)
    finetune_rows = int(len(train_rows["w"]))
    trained = int(cfg.get("base_trained_decisions", BASE_DECISIONS)) + finetune_rows
    report = {
        "kind": "tank v10 official-trace fine-tune",
        "version": VERSION,
        "stage": "finetune",
        "loadout": cfg.get("loadout", LOADOUT),
        "mode": cfg.get("mode", "argmax"),
        "base_weights": os.path.abspath(weights),
        "base_weights_sha256": expect,
        "base_trained_decisions": int(cfg.get("base_trained_decisions", BASE_DECISIONS)),
        "finetune_rows": finetune_rows,
        "trained_decisions": trained,
        "latest_weights_sha256": hashlib.sha256(latest.tobytes()).hexdigest(),
        "code_hash": cfg["code_hash"],
        "data": os.path.abspath(data),
        "matches": len(matches),
        "place_counts": {str(place): sum(1 for m in matches if m["place"] == place) for place in (1, 2, 3, 4)},
        "train_matches": len(train_m),
        "holdout_matches": len(hold_m),
        "rejected": len(rejected),
        "label_failed": failed,
        "place_weight": {str(k): v for k, v in table.items()},
        "dropped_unsaid_train": train_rows["unsaid"],
        "dropped_zero_weight_train": train_rows["zero_weight"],
        "holdout_rows": int(len(hold_rows["w"])),
        "train_nll_before": train_before["nll"],
        "train_nll_after": train_after["nll"],
        "holdout_nll_before": hold_before["nll"],
        "holdout_nll_after": hold_after["nll"],
        "train_agree_before": train_before["agree"],
        "train_agree_after": train_after["agree"],
        "holdout_agree_before": hold_before["agree"],
        "holdout_agree_after": hold_after["agree"],
        "holdout_kl_after": hold_after["kl"],
        "train_coverage": coverage(np.concatenate([m["lab"] for m in labeled if m["job_id"] not in {x["job_id"] for x in hold_m}])) if any(m["job_id"] not in {x["job_id"] for x in hold_m} for m in labeled) else {},
        "stop": result["stop"],
        "epochs": result["epochs"],
        "best_epoch": result["best_epoch"],
        "kl_undone": result["kl_undone"],
        "lr_scale": result["lr_scale"],
        "schedule": result["schedule"],
        "seconds": round(time.monotonic() - t0, 3),
        "label_seconds": label_seconds,
        "train_seconds": result["train_seconds"],
        "device": str(device),
        "opponents": sorted({p["display_name"] for m in matches for p in m["opponents"] if p.get("display_name")}),
        "seat_bars": {k: LIMITS[k] for k in BARS},
        "submit": "no: this tool does not post and does not write tank/runscript.js",
    }
    run_doc = {
        "version": VERSION,
        "stage": "finetune",
        "trained_decisions": trained,
        "base_trained_decisions": report["base_trained_decisions"],
        "finetune_rows": finetune_rows,
        "latest_weights_sha256": report["latest_weights_sha256"],
        "config": cfg,
        "seed_stream_note": "official MAIN traces, not the smoke stream",
    }
    # export.py reads config.seed_stream off this object
    run_doc["config"] = {**cfg, "seed_stream": cfg.get("seed_stream", "official_main")}
    with open(os.path.join(out, "run.json"), "w") as f:
        json.dump(run_doc, f, indent=1)
        f.write("\n")
    with open(os.path.join(out, "finetune.json"), "w") as f:
        json.dump(report, f, indent=1)
        f.write("\n")
    with open(os.path.join(out, "log.jsonl"), "w") as f:
        for row in log:
            f.write(json.dumps(row) + "\n")
    print(json.dumps({k: report[k] for k in ("stop", "epochs", "best_epoch", "finetune_rows", "latest_weights_sha256", "holdout_nll_before",
                                             "holdout_nll_after", "holdout_agree_before", "holdout_agree_after")}), flush=True)  # fmt: skip
    return report


def main(argv: list[str] | None = None) -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--config", default=os.path.join(os.path.dirname(__file__), "config.finetune.json"))
    ap.add_argument("--weights")
    ap.add_argument("--data")
    ap.add_argument("--out")
    args = ap.parse_args(argv)
    with open(args.config) as f:
        cfg = json.load(f)
    weights = args.weights or cfg["weights"]
    data = args.data or cfg["data"]
    out = args.out or cfg["run"]
    run(cfg, weights, data, out)


if __name__ == "__main__":
    main(sys.argv[1:])
