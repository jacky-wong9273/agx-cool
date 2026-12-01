"""Fit the actor to recorded decisions of another strategy (used by probe.py and clones.py).

The rows come from ``label`` in agent.js: the features and options the v10 front end computes
for an observation, and the options the other strategy's packet corresponds to. Nothing here
is reinforcement learning, and nothing fitted here may initialise a v10 training run: the
probe answers whether the actor can represent a strategy, and a clone is an opponent.
"""

from __future__ import annotations

import time

import numpy as np
import torch

from .model import Actor

FLAGS = {"hull": 1, "aim": 2, "beyond": 4, "unavailable": 8, "turnOnly": 16, "fireDropped": 32, "fireUnavailable": 64}
NOT_SAID = 1 | 2 | 64  # the option list has no entry for what the strategy did


def coverage(lab: np.ndarray) -> dict:
    """How much of the strategy's play the option list can say (shares of labelled decisions)."""
    f = lab[:, 2].astype(np.int64)
    n = max(len(f), 1)
    out = {"decisions": int(len(f)), "one_step_exact": round(float((f == 0).sum()) / n, 4),
           "hull_and_turret_on_offer": round(float(((f & NOT_SAID) == 0).sum()) / n, 4)}  # fmt: skip
    for name, bit in FLAGS.items():
        out["flag_" + name] = round(float(((f & bit) > 0).sum()) / n, 4)
    return out


def metrics(actor: Actor, rec: np.ndarray, lab: np.ndarray, device: torch.device, batch: int = 8192) -> dict:
    """Mean negative log-likelihood and argmax agreement of ``actor`` on labelled rows."""
    keys = ("agree_hull", "agree_turret", "agree_skill", "agree_bomb", "agree_all")
    tot = dict.fromkeys(keys, 0.0)
    nll = 0.0
    said = said_ok = 0
    actor.eval()
    with torch.no_grad():
        for i in range(0, len(rec), batch):
            r = torch.from_numpy(rec[i : i + batch]).to(device)
            la = torch.from_numpy(lab[i : i + batch]).to(device)
            out = actor.imitate(r, la)
            nll -= float(out["ll"].sum())
            for k in keys:
                tot[k] += float(out[k].sum())
            clean = (la[:, 2].long() & NOT_SAID) == 0
            said += int(clean.sum())
            said_ok += int((out["agree_all"] & clean).sum())
    n = max(len(rec), 1)
    res = {"rows": int(len(rec)), "nll": round(nll / n, 4)}
    res.update({k: round(v / n, 4) for k, v in tot.items()})
    res["agree_all_where_on_offer"] = round(said_ok / max(said, 1), 4)
    return res


def fit(spec: dict, train: dict, held: dict, *, seed: int = 0, epochs: int = 20, batch: int = 1024, lr: float = 2e-3,
        device: torch.device | None = None, max_seconds: float | None = None, log=None) -> tuple[Actor, dict]:  # fmt: skip
    """Maximum likelihood from a random initialisation. Returns the actor and a report."""
    device = device or torch.device("cpu")
    torch.manual_seed(seed)
    rng = np.random.default_rng(seed)
    actor = Actor(spec, seed=seed).to(device)
    start = metrics(actor, held["rec"], held["lab"], device)
    opt = torch.optim.Adam(actor.parameters(), lr=lr, eps=1e-5)
    n = len(train["rec"])
    steps = max(1, epochs * ((n + batch - 1) // batch))
    sched = torch.optim.lr_scheduler.OneCycleLR(opt, max_lr=lr, total_steps=steps, pct_start=0.1)
    curve = []
    t0 = time.time()
    done = 0
    for epoch in range(epochs):
        actor.train()
        order = rng.permutation(n)
        loss_sum = 0.0
        for i in range(0, n, batch):
            idx = np.sort(order[i : i + batch])
            out = actor.imitate(torch.from_numpy(train["rec"][idx]).to(device), torch.from_numpy(train["lab"][idx]).to(device))
            loss = -out["ll"].mean()
            opt.zero_grad(set_to_none=True)
            loss.backward()
            torch.nn.utils.clip_grad_norm_(actor.parameters(), 5.0)
            opt.step()
            sched.step()
            loss_sum += float(loss.detach()) * len(idx)
            done += 1
        m = metrics(actor, held["rec"], held["lab"], device)
        row = {"epoch": epoch + 1, "train_nll": round(loss_sum / n, 4), "held_nll": m["nll"], "held_agree_all": m["agree_all"],
               "seconds": round(time.time() - t0, 1)}  # fmt: skip
        curve.append(row)
        if log:
            log(row)
        if max_seconds is not None and time.time() - t0 > max_seconds:
            break
    report = {
        "initialization": f"random (seed {seed})", "epochs_run": len(curve), "epochs_asked": epochs, "steps": done, "batch": batch,
        "lr_max": lr, "train_rows": int(n), "seconds": round(time.time() - t0, 1), "device": str(device),
        "held_out_before": start, "held_out_after": metrics(actor, held["rec"], held["lab"], device),
        "train_after": metrics(actor, train["rec"][: min(n, 50000)], train["lab"][: min(n, 50000)], device),
        "curve": curve,
    }  # fmt: skip
    return actor, report
