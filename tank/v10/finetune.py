"""Outcome-weighted fine-tune of the finished tank v10 actor on our official MAIN traces.

The starting weights are the league checkpoint (``runs/main1/weights/latest.bin``,
sha256 ``a9759ab1…``). The update is actor-only. A frozen copy of that checkpoint
is the KL reference, so the step stays near the league policy. Place weights
upweight decisions from good official placements and put no pull on a last-place
match. Rows the option list cannot say are dropped. This supplements the
finished self-play run. It does not start a new league, does not call ``fit``,
and does not read another bot's actions or weights.

    python3 -m tank.v10.finetune --config tank/v10/config.finetune.json

A later official dump is the same command with ``--data`` pointed at the new
directory and ``--out`` pointed at a new run directory. The league directory
is never the output.
"""

from __future__ import annotations

import argparse
import hashlib
import json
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


def mean_nll(actor: Actor, rows: dict, device: torch.device, batch: int = 4096) -> float | None:
    if len(rows["w"]) == 0 or float(rows["w"].sum()) == 0:
        return None
    actor.eval()
    total = 0.0
    mass = 0.0
    with torch.no_grad():
        for i in range(0, len(rows["w"]), batch):
            rec = torch.from_numpy(rows["rec"][i : i + batch]).to(device)
            lab = torch.from_numpy(rows["lab"][i : i + batch]).to(device)
            w = torch.from_numpy(rows["w"][i : i + batch]).to(device)
            total += float((-(actor.imitate(rec, lab)["ll"]) * w).sum())
            mass += float(w.sum())
    actor.train()
    return total / mass


def _device(name: str) -> torch.device:
    if name == "auto":
        return torch.device("cuda" if torch.cuda.is_available() else "cpu")
    return torch.device(name)


def run(cfg: dict, weights: str, data: str, out: str) -> dict:
    assert_bars()
    assert_out(out, weights)
    spec = load()
    expect = cfg["weights_sha256"]
    blob = assert_weights(weights, expect)
    if blob.size != spec["params"]:
        raise SystemExit(f"{weights} has {blob.size} floats, the actor has {spec['params']}")
    table = place_weights(cfg["place_weight"])
    update = cfg["update"]
    if not (0 < update["lr"] < 3e-4):
        raise SystemExit(f"lr {update['lr']} is not a small step under the league actor lr 3e-4")
    if update["kl_coef"] <= 0:
        raise SystemExit("kl_coef must stay positive: this is not a pure behaviour clone")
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
    opt = torch.optim.Adam(actor.parameters(), lr=float(update["lr"]), eps=1e-5)
    hold_before = mean_nll(actor, hold_rows, device)
    train_before = mean_nll(actor, train_rows, device)
    best_state = {k: v.detach().cpu().clone() for k, v in actor.state_dict().items()}
    log = []
    stop = None
    rng = np.random.default_rng(int(cfg["seed"]))
    n = len(train_rows["w"])
    mb = max(1, min(int(update["minibatch"]), n))
    epochs_done = 0
    deadline = t0 + float(update["max_hours"]) * 3600.0
    for epoch in range(int(update["epochs"])):
        if time.monotonic() >= deadline:
            stop = "max_hours"
            break
        epoch_state = {k: v.detach().cpu().clone() for k, v in actor.state_dict().items()}
        order = rng.permutation(n)
        actor.train()
        last_kl = 0.0
        steps = 0
        for start in range(0, n, mb):
            if time.monotonic() >= deadline:
                stop = "max_hours"
                break
            idx = order[start : start + mb]
            rec = torch.from_numpy(train_rows["rec"][idx]).to(device)
            lab = torch.from_numpy(train_rows["lab"][idx]).to(device)
            w = torch.from_numpy(train_rows["w"][idx]).to(device)
            before = {k: v.detach().clone() for k, v in actor.state_dict().items()}
            opt.zero_grad(set_to_none=True)
            nll = weighted_nll(actor, rec, lab, w)
            kl = policy_kl(actor, base, rec)
            loss = nll + float(update["kl_coef"]) * kl.mean()
            loss.backward()
            torch.nn.utils.clip_grad_norm_(actor.parameters(), float(update["max_grad_norm"]))
            opt.step()
            with torch.no_grad():
                stepped = float(policy_kl(actor, base, rec).mean())
            last_kl = stepped
            steps += 1
            if stepped > float(update["kl_stop"]) * float(update["kl_target"]):
                actor.load_state_dict(before)
                stop = "kl"
            best_state = {k: v.detach().cpu().clone() for k, v in actor.state_dict().items()}
            if stop == "kl":
                break
        epochs_done += 1
        hold_now = mean_nll(actor, hold_rows, device)
        row = {"epoch": epoch + 1, "steps": steps, "train_nll": mean_nll(actor, train_rows, device),
               "holdout_nll": hold_now, "minibatch_kl": last_kl, "seconds": round(time.monotonic() - t0, 3)}
        log.append(row)
        print(json.dumps(row), flush=True)
        if stop == "kl" or stop == "max_hours":
            break
        if hold_before is not None and hold_now is not None and hold_now > hold_before * (1.0 + float(cfg["holdout_nll_rise"])):
            actor.load_state_dict(epoch_state)
            best_state = epoch_state
            stop = "holdout_nll"
            break
        best_state = {k: v.detach().cpu().clone() for k, v in actor.state_dict().items()}
    actor.load_state_dict(best_state)
    actor.eval()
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
        "train_nll_before": train_before,
        "holdout_nll_before": hold_before,
        "holdout_nll_after": mean_nll(actor, hold_rows, device),
        "train_coverage": coverage(np.concatenate([m["lab"] for m in labeled if m["job_id"] not in {x["job_id"] for x in hold_m}])) if any(m["job_id"] not in {x["job_id"] for x in hold_m} for m in labeled) else {},
        "stop": stop,
        "epochs": epochs_done,
        "seconds": round(time.monotonic() - t0, 3),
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
    print(json.dumps({k: report[k] for k in ("stop", "epochs", "finetune_rows", "latest_weights_sha256", "holdout_nll_before", "holdout_nll_after")}), flush=True)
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
