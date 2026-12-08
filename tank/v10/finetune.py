"""Outcome-directed fine-tune of a live tank v10 actor on our official MAIN traces, and the
audit that decides whether those traces can train it.

The starting weights must be the actor that played the traces. ``official.LIVE_ACTORS``
maps each live MAIN export to the weights it plays (v12 ``0330b221…`` plays ``a9759ab1…``,
v13 ``3f7fbae5…`` plays ``582b829e…``); a config that pairs other weights with the traces
is refused. After the label pass, ``provenance`` compares the base actor's argmax with every
logged decision. Every live export so far is ``--mode argmax``. For those, an agreement below
``PROVENANCE_MIN_AGREE`` is refused (these weights did not play the traces), and otherwise the
run writes the audit with verdict ``unidentified`` and does not update: argmax traces show
no option other than the one taken, so no objective on them can tell a better policy from a
worse one (docs/tank/V10_FINETUNE_PARADIGM.md section 4.1). The update below runs only for
an export registered as ``sample``, whose logged options have probabilities above 0.

The update is actor-only. A frozen copy of the starting weights is the KL reference, so the
step stays near them. It does not start a new league, does not call ``fit``, and does not
read another bot's actions or weights.

The labels of an argmax export are the actor's own play, so likelihood alone only sharpens
choices the actor already makes; the
second fly (docs/tank/V10_FINETUNE_REVIEW.md) lowered holdout NLL by 0.9% and
changed 2.9% of held-out decisions with nothing pointing those changes at better
play. The default ``objective`` is therefore ``advantage``:

* The reward is the league's: the change of the score potential Phi between our
  decisions, and the place utility u at the end (``ppo.py``, ``state.py``). Phi is
  rebuilt from every seat's points in the observation ``board``
  (``official.outcome_track``). The critic is Phi itself (the league critic with
  its residual at zero), and A is ``ppo.gae`` with the league's lambda.
* A is centred and scaled on the train rows, so decisions followed by a worse
  outcome than Phi expected are pushed down and better ones up; place-4 matches
  are kept and mostly pushed down. The step is the league's clipped surrogate,
  ``-min(r A, clip(r) A)`` with ``r = pi / pi_league`` on the logged decision.
* The KL penalty starts at ``kl_coef`` and follows a proportional controller
  toward ``kl_target`` (``kl_adapt``); it never drops below ``kl_coef``. A step past
  ``kl_stop * kl_target`` is still undone and cuts the schedule by ``kl_backoff``.

``objective: "nll"`` is the place-weighted likelihood of the first two flies.

An epoch is a candidate only when it beats its starting weights on held-out
official matches: a positive held-out surrogate gain ``mean((r - 1) A)`` for
``advantage`` (lower NLL for ``nll``), without a 5% holdout-NLL rise. The one
candidate is the best of them on that held-out score, chosen before any play.
The pre-registered ``check`` (``playcheck.py``, docs/tank/V10_CONTINUATION_CHECK.md)
then reads it once against the starting weights on dev seeds, as it would be
exported: head to head and against the calibration pool. It becomes
``weights/latest.bin`` only when the check passes (head-to-head ``ub < 0``, pool
not significantly worse, every match clean); otherwise the verdict is
``keep_league`` and nothing is written as the output. The best-of-three dev
screen that came before it (``screen``) is retired: it chose among epochs on
the seeds that judged them. The tip bar is outside this tool: 1200 validation
seeds against the league weights ``a9759ab1…`` with ``ub < 0``, whatever the
start (``finetune.json`` ``confirm``).

    python3 -m tank.v10.finetune --config tank/v10/config.finetune.json
    python3 -m tank.v10.finetune --check-only --out <run>     # resume a check that died
    python3 -m tank.v10.finetune --signal --data <traces>      # the reward signal, no weights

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
import shutil
import sys
import tempfile
import time

import numpy as np
import torch
import torch.nn.functional as Fn

from . import VERSION, playcheck
from .export import FORBIDDEN, LIMITS
from .fit import NOT_SAID, coverage
from .model import Actor, TraceCritic, count
from .official import (
    LIVE_ACTORS,
    LOADOUT,
    SPLIT_MODES,
    corpus_blocker,
    data_dirs,
    load_matches,
    outcome_track,
    place_weights,
    split_holdout,
)
from .ppo import gae
from .spec import AGENT_JS, REPO, load

# the league weights: the reference of the tip bar
BASE_SHA256 = "a9759ab1ae8184c249c0b667e3ada868e8746ad70192cdc0f096f96493fc2ad4"
BASE_DECISIONS = 2000107094
LEAGUE_WEIGHTS = "runs/main1/weights/latest.bin"
# an argmax export of the base agrees with its traces on every row up to float ties
# (0.999946 held-out and 1.0 train for a9759ab1 on the v12 traces, docs/tank/traces/2026-12-02_finetune_warm)
PROVENANCE_MIN_AGREE = 0.999
PARADIGM_DOC = "docs/tank/V10_FINETUNE_PARADIGM.md"
BARS = {"seat_cpu_s": 5.0, "call_ms": 50.0, "init_s": 1.0}
# config.json ppo.lr_actor, the league actor's starting rate
LEAGUE_LR = 3e-4
# config.json ppo.lambda and ppo.clip: the advantage and the surrogate the league trained with
LEAGUE_LAMBDA = 0.98
LEAGUE_CLIP = 0.2
OBJECTIVES = ("advantage", "nll")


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


def _whole(value, name: str, low: int) -> int:
    if isinstance(value, bool) or not isinstance(value, int) or value < low:
        raise SystemExit(f"{name} {value!r} must be a whole number >= {low}")
    return value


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
    cuts = _whole(update.get("kl_backoffs", 0), "kl_backoffs", 0)
    if cuts and float(update.get("kl_backoff", 1.5)) <= 1:
        raise SystemExit("kl_backoff must be above 1 when kl_backoffs is set")
    adapt = update.get("kl_adapt", 0)
    if isinstance(adapt, bool) or not isinstance(adapt, (int, float)) or not (0 <= adapt < 1):
        raise SystemExit(f"kl_adapt {adapt!r} must be in [0, 1)")
    if adapt and float(update.get("kl_coef_max", update["kl_coef"])) < float(update["kl_coef"]):
        raise SystemExit("kl_coef_max must be at least kl_coef")


def check_objective(cfg: dict) -> dict:
    """The objective and its advantage settings, refused outside the league's envelope."""
    objective = cfg.get("objective", "nll")
    if objective not in OBJECTIVES:
        raise SystemExit(f"objective {objective!r}: one of {list(OBJECTIVES)}")
    raw_adv = cfg.get("advantage") or {}
    adv = {"lambda": LEAGUE_LAMBDA, "clip": LEAGUE_CLIP, **raw_adv}
    if not (0 < float(adv["lambda"]) <= 1):
        raise SystemExit(f"advantage lambda {adv['lambda']} must be in (0, 1]")
    if not (0 < float(adv["clip"]) < 1):
        raise SystemExit(f"advantage clip {adv['clip']} must be in (0, 1)")
    out = {"objective": objective, "lambda": float(adv["lambda"]), "clip": float(adv["clip"])}
    if "value_warmup_epochs" in raw_adv:
        out["value_warmup_epochs"] = _whole(raw_adv["value_warmup_epochs"], "advantage.value_warmup_epochs", 0)
    if "value_lr" in raw_adv:
        vlr = raw_adv["value_lr"]
        if isinstance(vlr, bool) or not isinstance(vlr, (int, float)) or not (0 < float(vlr) < LEAGUE_LR):
            raise SystemExit(f"advantage.value_lr {vlr!r} must lie in (0, {LEAGUE_LR})")
        out["value_lr"] = float(vlr)
    if "value_hidden" in raw_adv:
        out["value_hidden"] = _whole(raw_adv["value_hidden"], "advantage.value_hidden", 8)
    if "gain_z" in raw_adv:
        gz = raw_adv["gain_z"]
        if isinstance(gz, bool) or not isinstance(gz, (int, float)) or float(gz) < 0:
            raise SystemExit(f"advantage.gain_z {gz!r} must be >= 0")
        out["gain_z"] = float(gz)
    return out


def check_plan(cfg: dict) -> dict:
    """The pre-registered play check of the candidate (``playcheck``). A fine-tune without one is refused."""
    if "screen" in cfg:
        raise SystemExit("config.screen is retired: the best of three epochs on 200 dev seeds chose on the seeds that judged it "
                         "(docs/tank/V10_CONTINUATION_CHECK.md). The candidate is the best held-out epoch; config.check reads it")  # fmt: skip
    plan = cfg.get("check")
    bad = playcheck.check_plan(plan, interim=False)
    if bad:
        raise SystemExit("config.check: " + "; ".join(bad))
    return plan


def lr_at(step: int, total: int, warmup: int, peak: float, end: float) -> float:
    """Rate of optimizer step ``step`` (from 0) of ``total``: linear warmup to ``peak``, then a cosine to ``end``."""
    if step < warmup:
        return peak * (step + 1) / warmup
    rest = total - warmup
    if rest <= 1:
        return peak
    p = min(1.0, (step - warmup) / (rest - 1))
    return end + (peak - end) * 0.5 * (1.0 + math.cos(math.pi * p))


def kl_control(beta: float, kl: float, target: float, gain: float, floor: float, cap: float) -> float:
    """One step of the proportional KL controller of Ziegler et al. (2019), held in [floor, cap]."""
    if not gain:
        return beta
    err = max(-0.2, min(0.2, (kl - target) / target))
    return min(cap, max(floor, beta * (1.0 + gain * err)))


def assert_weights(path: str, expect: str) -> np.ndarray:
    if not os.path.isfile(path):
        raise SystemExit(
            f"missing {path}\nexpected sha256 {expect}\n"
            "The league file (a9759ab1…, MAIN v12) is $HOME/tank/runs/main1/weights/latest.bin from the 2e9 run; "
            "the MAIN v13 file (582b829e…) is $HOME/tank/runs/finetune_official_2026-12-01_adv/weights/latest.bin. "
            "Neither is in git."
        )
    digest = sha256_file(path)
    if digest != expect:
        raise SystemExit(f"weights sha256 {digest}\nexpected {expect}")
    blob = np.fromfile(path, dtype="<f4")
    return blob


def live_actor(cfg: dict) -> dict:
    """The registered actor that played the traces of ``cfg["code_hash"]``; the base must be it."""
    played_by = LIVE_ACTORS.get(cfg["code_hash"])
    if played_by is None:
        raise SystemExit(f"code_hash {cfg['code_hash']} is not a live MAIN export in official.LIVE_ACTORS; "
                         "register the export and the weights it plays before reading its traces")  # fmt: skip
    if cfg["weights_sha256"] != played_by["weights_sha256"]:
        raise SystemExit(f"the traces of export {cfg['code_hash'][:12]}… were played by weights {played_by['weights_sha256'][:12]}…, "
                         f"not by the base {cfg['weights_sha256'][:12]}…: a fine-tune reads the decisions of the actor it starts from")  # fmt: skip
    if cfg.get("loadout", LOADOUT) != played_by["loadout"]:
        raise SystemExit(f"loadout {cfg.get('loadout', LOADOUT)!r} is not the live export's {played_by['loadout']!r}")
    trained = cfg.get("base_trained_decisions", played_by["trained_decisions"])
    if int(trained) != played_by["trained_decisions"]:
        raise SystemExit(f"base_trained_decisions {trained} is not the live actor's {played_by['trained_decisions']}")
    return {"code_hash": cfg["code_hash"], **played_by}


def advantages(track: dict, lam: float, residual: np.ndarray | None = None) -> np.ndarray:
    """``ppo.gae`` with U = Phi (+ optional learned observation-space residual)."""
    n = len(track["tick"])
    U = track["phi"] if residual is None else (track["phi"] + np.asarray(residual, np.float32))
    adv, _ = gae(U, np.zeros(n, np.int32), track["tick"], np.full(n, track["u"], np.float32), lam)
    return adv


def fit_trace_critic(spec: dict, train_lab: list[dict], hold_lab: list[dict], lam: float, *,
                     epochs: int, lr: float = 2e-4, hidden: int = 64, minibatch: int = 1024,
                     seed: int = 0, device: torch.device) -> dict:  # fmt: skip
    """Fit ``TraceCritic`` on ``train_lab`` returns only, then recompute ``adv`` with U = Phi + v_psi."""
    torch.manual_seed(seed)
    critic = TraceCritic(spec, hidden=hidden).to(device)
    rng = np.random.default_rng(seed)

    def pack(matches: list[dict]):
        if not matches:
            return None
        recs = np.concatenate([m["rec"] for m in matches])
        phis = np.concatenate([m["track"]["phi"] for m in matches])
        us = np.concatenate([np.full(len(m["rec"]), m["track"]["u"], np.float32) for m in matches])
        return recs, phis, us

    tr_pack = pack(train_lab)
    ho_pack = pack(hold_lab)
    if tr_pack is None or len(tr_pack[0]) == 0:
        return {"epochs": 0, "parameters": count(critic)}

    @torch.no_grad()
    def eval_pack(packed) -> tuple[float, float] | tuple[None, None]:
        if packed is None or len(packed[0]) == 0:
            return None, None
        recs, phis, us = packed
        critic.eval()
        preds = np.zeros(len(recs), np.float32)
        for s in range(0, len(recs), 4096):
            preds[s : s + 4096] = critic(torch.from_numpy(recs[s : s + 4096]).to(device)).float().cpu().numpy()
        mse = float(np.mean((us - (phis + preds)) ** 2))
        var_u = max(float(np.var(us)), 1e-8)
        r2 = 1.0 - mse / var_u
        return mse, r2

    tr_mse0, tr_r2_0 = eval_pack(tr_pack)
    ho_mse0, ho_r2_0 = eval_pack(ho_pack)
    best_epoch = 0
    best_score = ho_mse0 if ho_mse0 is not None else tr_mse0
    best_state = {k: v.detach().cpu().clone() for k, v in critic.state_dict().items()}
    opt = torch.optim.Adam(critic.parameters(), lr=lr, eps=1e-5)
    recs, phis, us = tr_pack
    n = len(recs)
    mb = max(1, min(minibatch, n))
    for ep in range(epochs):
        critic.train()
        order = rng.permutation(n)
        for start in range(0, (n // mb) * mb or n, mb):
            idx = order[start : start + mb]
            rec_b = torch.from_numpy(recs[idx]).to(device)
            phi_b = torch.from_numpy(phis[idx]).to(device)
            u_b = torch.from_numpy(us[idx]).to(device)
            opt.zero_grad(set_to_none=True)
            loss = Fn.smooth_l1_loss(phi_b + critic(rec_b), u_b, beta=0.5)
            loss.backward()
            torch.nn.utils.clip_grad_norm_(critic.parameters(), 1.0)
            opt.step()
        ho_mse, _ = eval_pack(ho_pack)
        tr_mse, _ = eval_pack(tr_pack)
        cur = ho_mse if ho_mse is not None else tr_mse
        if cur < best_score:
            best_score = cur
            best_epoch = ep + 1
            best_state = {k: v.detach().cpu().clone() for k, v in critic.state_dict().items()}
    critic.load_state_dict(best_state)
    critic.eval()
    _, tr_r2_1 = eval_pack(tr_pack)
    _, ho_r2_1 = eval_pack(ho_pack)
    with torch.no_grad():
        for m in train_lab + hold_lab:
            v = np.zeros(len(m["rec"]), np.float32)
            for s in range(0, len(v), 4096):
                v[s : s + 4096] = critic(torch.from_numpy(m["rec"][s : s + 4096]).to(device)).float().cpu().numpy()
            m["adv"] = advantages(m["track"], lam, residual=v)
    return {
        "epochs": epochs, "best_epoch": best_epoch, "lr": lr, "hidden": hidden, "parameters": count(critic),
        "train_r2_before": tr_r2_0, "train_r2_after": tr_r2_1,
        "holdout_r2_before": ho_r2_0, "holdout_r2_after": ho_r2_1,
    }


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
    slim = [{k: m[k] for k in ("job_id", "max_ticks", "loadout", "rows") if k in m} for m in matches]
    if workers <= 1:
        chunks = _label_chunk((spec, slim))
    else:
        import multiprocessing as mp

        n = min(workers, len(slim))
        chunks_in = [slim[i::n] for i in range(n)]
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
        good.append({**{k: match[k] for k in ("job_id", "place", "created_at", "opponents", "adv", "track") if k in match},
                     "rec": row["rec"], "lab": row["lab"]})  # fmt: skip
    return good, bad


def stack(labeled: list[dict], weights: dict[int, float], keep_zero: bool = False) -> dict:
    """Rows the option list can say. ``w`` is the place weight; zero-weight rows stay only with ``keep_zero``."""
    recs, labs, ws, advs, mids = [], [], [], [], []
    unsaid = zero = kept_zero = 0
    for mid, match in enumerate(labeled):
        lab = match["lab"]
        said = (lab[:, 2].astype(np.int64) & NOT_SAID) == 0
        unsaid += int((~said).sum())
        w = np.where(said, np.float32(weights[match["place"]]), np.float32(0))
        keep = said if keep_zero else w > 0
        zero += int((~keep & said).sum())
        kept_zero += int((keep & (w == 0)).sum())
        if keep.any():
            n_keep = int(keep.sum())
            recs.append(match["rec"][keep])
            labs.append(lab[keep])
            ws.append(w[keep])
            mids.append(np.full(n_keep, mid, np.int32))
            if "adv" in match:
                advs.append(np.asarray(match["adv"], np.float32)[keep])
    if not recs:
        return {"rec": np.zeros((0, 1), np.float32), "lab": np.zeros((0, 3), np.float32),
                "w": np.zeros((0,), np.float32), "match_id": np.zeros((0,), np.int32),
                "unsaid": unsaid, "zero_weight": zero, "zero_weight_kept": kept_zero}  # fmt: skip
    out = {"rec": np.concatenate(recs), "lab": np.concatenate(labs), "w": np.concatenate(ws),
           "match_id": np.concatenate(mids), "unsaid": unsaid, "zero_weight": zero, "zero_weight_kept": kept_zero}  # fmt: skip
    if len(advs) == len(recs):
        out["adv"] = np.concatenate(advs)
    return out


def normalize(train: dict, *others: dict) -> dict:
    """Centre and scale ``adv`` by the train rows (as ``ppo.update`` does per batch) into ``a``."""
    if "adv" not in train or not len(train["adv"]):
        return {}
    mu, sd = float(train["adv"].mean()), float(train["adv"].std())
    for rows in (train, *others):
        if "adv" in rows:
            rows["a"] = ((rows["adv"] - mu) / (sd + 1e-8)).astype(np.float32)
    return {"raw_mean": mu, "raw_std": sd}


def policy_kl(actor: Actor, base: Actor, rec: torch.Tensor, *, marginal: bool = False, temperature: float = 1.0) -> torch.Tensor:
    """KL(actor || frozen base) per row.

    With ``marginal=False`` (default), turret KL is conditioned on ``tail[:, 0]``. With
    ``marginal=True``, turret KL is marginalized over ``actor``'s hull distribution
    ``sum_i P_pi(a_h = i) KL(P_pi(a_t | i) || P_base(a_t | i))``, giving the exact chain-rule KL.
    """
    layout = actor.layout
    tail = rec[:, layout.tail :]
    h1, gh, lh = actor._trunk(rec, temperature=temperature)
    with torch.no_grad():
        h1b, ghb, lhb = base._trunk(rec, temperature=temperature)

    def cat(logp, logq):
        p = logp.exp()
        return torch.where(p > 0, p * (logp - logq), torch.zeros_like(p)).sum(1)

    if marginal:
        lt_all = actor._turret_all(rec, h1, gh, temperature=temperature)
        with torch.no_grad():
            ltb_all = base._turret_all(rec, h1b, ghb, temperature=temperature)
        pt = lt_all.exp()
        kl_t_given_h = torch.where(pt > 0, pt * (lt_all - ltb_all), torch.zeros_like(pt)).sum(2)
        kl_t = (lh.exp() * kl_t_given_h).sum(1)
    else:
        a_h = tail[:, 0].long()
        lt = actor._turret(rec, h1, gh, a_h, temperature=temperature)
        with torch.no_grad():
            ltb = base._turret(rec, h1b, ghb, a_h, temperature=temperature)
        kl_t = cat(lt, ltb)

    u = h1 @ actor.Wu.t() + actor.bu
    with torch.no_grad():
        ub = h1b @ base.Wu.t() + base.bu
    if temperature != 1.0:
        u = u / temperature
        ub = ub / temperature
    p = torch.sigmoid(u)
    legal = tail[:, [2, 4]]
    bern = p * (Fn.logsigmoid(u) - Fn.logsigmoid(ub)) + (1 - p) * (Fn.logsigmoid(-u) - Fn.logsigmoid(-ub))
    return cat(lh, lhb) + kl_t + (legal * bern).sum(1)


def weighted_nll(actor: Actor, rec: torch.Tensor, lab: torch.Tensor, weight: torch.Tensor, *,
                 marginal: bool = False, temperature: float = 1.0) -> torch.Tensor:  # fmt: skip
    ll = actor.imitate(rec, lab, marginal=marginal, temperature=temperature)["ll"]
    mass = weight.sum()
    if float(mass.detach()) == 0:
        return ll.sum() * 0.0
    return -(ll * weight).sum() / mass


def surrogate(actor: Actor, rec: torch.Tensor, lab: torch.Tensor, ll0: torch.Tensor, a: torch.Tensor, clip: float, *,
              marginal: bool = False, temperature: float = 1.0) -> torch.Tensor:  # fmt: skip
    """The league's clipped surrogate on the logged decision, ``r = pi / pi_league``."""
    ratio = torch.exp(actor.imitate(rec, lab, marginal=marginal, temperature=temperature)["ll"] - ll0)
    return -torch.min(ratio * a, torch.clamp(ratio, 1 - clip, 1 + clip) * a).mean()


def base_ll(base: Actor, rows: dict, device: torch.device, batch: int = 4096, *,
            marginal: bool = False, temperature: float = 1.0) -> np.ndarray:  # fmt: skip
    out = np.zeros(len(rows["w"]), np.float32)
    with torch.no_grad():
        for i in range(0, len(out), batch):
            rec = torch.from_numpy(rows["rec"][i : i + batch]).to(device)
            lab = torch.from_numpy(rows["lab"][i : i + batch]).to(device)
            out[i : i + batch] = base.imitate(rec, lab, marginal=marginal, temperature=temperature)["ll"].float().cpu().numpy()
    return out


def measure(actor: Actor, rows: dict, device: torch.device, base: Actor | None = None, batch: int = 4096, *,
            marginal: bool = False, temperature: float = 1.0, trunc_max: float = 2.0) -> dict:  # fmt: skip
    """Diagnostics of ``actor`` on ``rows``.

    ``nll``: place-weighted NLL (``w``). ``agree``: share of rows whose argmax decision is inside
    the label. ``kl``: mean KL to ``base``. With advantages: ``gain`` is the surrogate gain
    ``mean((r - 1) a)``, ``trunc_gain`` caps importance ratios at ``trunc_max`` with match-clustered
    ``gain_se`` when ``match_id`` spans at least two matches, and ``changed_adv`` is the mean ``a``
    on rows whose argmax changed.
    """
    out = {"nll": None, "agree": None, "kl": None, "gain": None, "trunc_gain": None, "gain_se": None, "changed_adv": None}
    n = len(rows["w"])
    if n == 0:
        return out
    actor.eval()
    total = mass = agree = kl = gain = changed = changed_a = 0.0
    trunc_parts: list[np.ndarray] = []
    with torch.no_grad():
        for i in range(0, n, batch):
            rec = torch.from_numpy(rows["rec"][i : i + batch]).to(device)
            lab = torch.from_numpy(rows["lab"][i : i + batch]).to(device)
            w = torch.from_numpy(rows["w"][i : i + batch]).to(device)
            res = actor.imitate(rec, lab, marginal=marginal, temperature=temperature)
            total += float((-res["ll"] * w).sum())
            mass += float(w.sum())
            agree += float(res["agree_all"].sum())
            if base is not None:
                kl += float(policy_kl(actor, base, rec, marginal=marginal, temperature=temperature).sum())
            if "a" in rows and "ll0" in rows:
                a = torch.from_numpy(rows["a"][i : i + batch]).to(device)
                ll0 = torch.from_numpy(rows["ll0"][i : i + batch]).to(device)
                ratio = torch.exp(res["ll"] - ll0)
                gain += float(((ratio - 1.0) * a).sum())
                trunc_parts.append(((torch.clamp(ratio, max=trunc_max) - 1.0) * a).float().cpu().numpy())
                off = ~res["agree_all"]
                changed += float(off.sum())
                changed_a += float(a[off].sum())
    actor.train()
    out["nll"] = total / mass if mass > 0 else None
    out["agree"] = agree / n
    if base is not None:
        out["kl"] = kl / n
    if "a" in rows and "ll0" in rows:
        out["gain"] = gain / n
        tg = np.concatenate(trunc_parts)
        out["trunc_gain"] = float(tg.mean())
        if "match_id" in rows:
            mids = rows["match_id"]
            uniq = np.unique(mids)
            if len(uniq) >= 2:
                per_match = np.array([float(tg[mids == m].mean()) for m in uniq], dtype=np.float64)
                out["gain_se"] = float(per_match.std(ddof=1) / math.sqrt(len(uniq)))
        out["changed_adv"] = changed_a / changed if changed else None
    return out


def provenance(base: Actor, labeled: list[dict], device: torch.device, batch: int = 4096, keep: int = 20) -> dict:
    """How often the base actor's own argmax is the logged decision, on every said row, per head.

    The first ``keep`` rows where it is not are listed by job and decision index (the
    ``training.jsonl`` line is the index + 2).
    """
    heads = ("agree_all", "agree_hull", "agree_turret", "agree_skill", "agree_bomb")
    hits = dict.fromkeys(heads, 0)
    rows, first = 0, []
    base.eval()
    with torch.no_grad():
        for m in labeled:
            said = np.nonzero((m["lab"][:, 2].astype(np.int64) & NOT_SAID) == 0)[0]
            for i in range(0, len(said), batch):
                idx = said[i : i + batch]
                res = base.imitate(torch.from_numpy(m["rec"][idx]).to(device), torch.from_numpy(m["lab"][idx]).to(device))
                for h in heads:
                    hits[h] += int(res[h].sum())
                for k in idx[~res["agree_all"].cpu().numpy()][: max(0, keep - len(first))]:
                    first.append({"job_id": m["job_id"], "decision": int(k)})
            rows += len(said)
    return {"matches": len(labeled), "rows": rows, **{h: hits[h] / rows if rows else None for h in heads},
            "disagree_rows": rows - hits["agree_all"], "first_disagreements": first}  # fmt: skip


def identification(played_by: dict, audit: dict) -> dict:
    """Whether the traces can tell the base actor's options apart. Refuses traces the base did not play.

    An argmax export logs only its own top option. No other option appears in any logged state,
    the true advantage of every logged decision is 0, and the behaviour probability of every
    other option is 0, so no update on these rows is identified. A sampled export logs options
    with probabilities above 0, and the surrogate's ratio is then an importance weight.
    """
    agree = audit["agree_all"]
    if played_by["mode"] == "argmax":
        if agree is None or agree < PROVENANCE_MIN_AGREE:
            raise SystemExit(f"the base weights choose the logged decision on {agree} of {audit['rows']} rows; their argmax export "
                             f"{played_by['code_hash'][:12]}… would on at least {PROVENANCE_MIN_AGREE}. These traces were not played "
                             "by these weights with this agent.js")  # fmt: skip
        return {"identified": False, "mode": "argmax",
                "reason": "every logged decision is the base actor's own argmax: no other option was played in any logged state, "
                          "so the traces cannot say whether any change of the policy is better; no update is made",
                "doc": PARADIGM_DOC}  # fmt: skip
    return {"identified": True, "mode": played_by["mode"],
            "reason": "the export samples its options, so every option has a logged probability above 0", "doc": PARADIGM_DOC}  # fmt: skip


def _live_place(matches: list[dict]) -> dict:
    places = np.array([m["place"] for m in matches], float)
    n = len(places)
    sd = float(places.std(ddof=1)) if n > 1 else None
    return {"matches": n, "mean": float(places.mean()) if n else None, "se": sd / math.sqrt(n) if sd is not None else None,
            "win_rate": float((places == 1).mean()) if n else None}  # fmt: skip


def _cpu_state(actor: Actor) -> dict:
    return {k: v.detach().cpu().clone() for k, v in actor.state_dict().items()}


def train_loop(actor: Actor, base: Actor, train_rows: dict, hold_rows: dict, update: dict, device: torch.device, *,
               seed: int, rise: float, patience: int | None = None, deadline: float | None = None,
               objective: str = "nll", clip: float = LEAGUE_CLIP, keep: int = 3,
               marginal: bool = False, temperature: float = 1.0, gain_z: float = 0.0) -> dict:  # fmt: skip
    """Run the schedule in ``update`` and leave ``actor`` holding the best epoch's weights.

    The holdout score is the surrogate gain for ``advantage`` (or the match-clustered truncated-IS
    lower bound ``trunc_gain - gain_z * gain_se`` when ``gain_z > 0``) and minus the NLL for ``nll``;
    epoch 0 (the league weights) scores 0 gain or its own NLL. ``candidates`` are the at most
    ``keep`` epochs that beat epoch 0 on that score without the 5% NLL blow-up, best first.
    Without a holdout the last epoch is the only candidate.
    """
    if objective == "advantage" and "a" not in train_rows:
        raise ValueError("the advantage objective needs advantages on the train rows")
    n = len(train_rows["w"])
    mb = max(1, min(int(update["minibatch"]), n))
    per_epoch = n // mb
    epochs = int(update["epochs"])
    total = per_epoch * epochs
    warmup = int(round(float(update.get("warmup_epochs", 0)) * per_epoch))
    peak = float(update["lr"])
    end = float(update.get("lr_end", peak))
    floor = float(update["kl_coef"])
    beta = floor
    target = float(update["kl_target"])
    ceiling = float(update["kl_stop"]) * target
    adapt = float(update.get("kl_adapt", 0))
    cap = float(update.get("kl_coef_max", floor))
    backoff = float(update.get("kl_backoff", 1.5))
    cuts = int(update.get("kl_backoffs", 0))
    clip_grad = float(update["max_grad_norm"])
    opt = torch.optim.Adam(actor.parameters(), lr=lr_at(0, total, warmup, peak, end), eps=1e-5)
    rng = np.random.default_rng(seed)
    mkw = {"marginal": marginal, "temperature": temperature}

    def score(m: dict):
        if objective == "advantage":
            if gain_z > 0:
                if m["trunc_gain"] is None:
                    return None
                return m["trunc_gain"] - gain_z * (m["gain_se"] or 0.0)
            return m["gain"]
        return None if m["nll"] is None else -m["nll"]

    hold_before = measure(actor, hold_rows, device, base, **mkw)
    s0 = score(hold_before)
    best_score, best_epoch, best_state = s0, 0, _cpu_state(actor)
    candidates: list[dict] = []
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
            lr = lr_at(step, total, warmup, peak, end) * scale
            for g in opt.param_groups:
                g["lr"] = lr
            before = {k: v.detach().clone() for k, v in actor.state_dict().items()}
            opt_before = copy.deepcopy(opt.state_dict())
            opt.zero_grad(set_to_none=True)
            if objective == "advantage":
                a = torch.from_numpy(train_rows["a"][idx]).to(device)
                ll0 = torch.from_numpy(train_rows["ll0"][idx]).to(device)
                core = surrogate(actor, rec, lab, ll0, a, clip, **mkw)
            else:
                core = weighted_nll(actor, rec, lab, torch.from_numpy(train_rows["w"][idx]).to(device), **mkw)
            loss = core + beta * policy_kl(actor, base, rec, **mkw).mean()
            loss.backward()
            torch.nn.utils.clip_grad_norm_(actor.parameters(), clip_grad)
            opt.step()
            with torch.no_grad():
                stepped = float(policy_kl(actor, base, rec, **mkw).mean())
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
            beta = kl_control(beta, stepped, target, adapt, floor, cap)
        hold = measure(actor, hold_rows, device, base, **mkw)
        train_m = measure(actor, train_rows, device, **mkw)
        s = score(hold)
        row = {
            "epoch": epoch + 1, "steps": steps, "undone": undone_epoch, "lr": lr, "lr_scale": scale, "kl_coef": beta,
            "train_nll": train_m["nll"], "train_gain": train_m["gain"], "holdout_nll": hold["nll"], "holdout_gain": hold["gain"],
            "holdout_trunc_gain": hold["trunc_gain"], "holdout_gain_se": hold["gain_se"],
            "holdout_agree": hold["agree"], "holdout_changed": None if hold["agree"] is None else 1.0 - hold["agree"],
            "holdout_changed_adv": hold["changed_adv"], "holdout_kl": hold["kl"], "minibatch_kl": last_kl,
            "kl_mean": sum(kls) / len(kls) if kls else None, "kl_max": max(kls) if kls else None,
            "seconds": round(time.monotonic() - t0, 3),
        }  # fmt: skip
        log.append(row)
        print(json.dumps(row), flush=True)
        blown = hold["nll"] is not None and hold_before["nll"] is not None and hold["nll"] > hold_before["nll"] * (1.0 + rise)
        if s is None or s0 is None:
            best_epoch, best_state = epoch + 1, _cpu_state(actor)
            candidates = [{"epoch": epoch + 1, "score": s, "hold": hold, "state": best_state}]
        elif blown:
            stop = stop or "holdout_nll"
        else:
            if s > best_score:
                best_score, best_epoch, best_state = s, epoch + 1, _cpu_state(actor)
                since_best = 0
            else:
                since_best += 1
                if stop is None and patience and since_best >= patience:
                    stop = "holdout_plateau"
            if s > s0:
                state = best_state if best_epoch == epoch + 1 else _cpu_state(actor)
                candidates.append({"epoch": epoch + 1, "score": s, "hold": hold, "state": state})
        if stop:
            break
    if s0 is not None:
        candidates = sorted(candidates, key=lambda c: (-c["score"], c["epoch"]))[:keep]
    actor.load_state_dict(best_state)
    actor.eval()
    score_name = ("holdout_trunc_gain_lb" if gain_z > 0 else "holdout_gain") if objective == "advantage" else "holdout_nll"
    return {
        "stop": stop, "epochs": len(log), "best_epoch": best_epoch, "log": log, "kl_undone": undone, "lr_scale": scale,
        "kl_coef_end": beta, "holdout_before": hold_before, "train_seconds": round(time.monotonic() - t0, 3),
        "candidates": candidates, "score": score_name,
        "schedule": {"minibatch": mb, "steps_per_epoch": per_epoch, "dropped_tail_rows": n - per_epoch * mb,
                     "total_steps": total, "warmup_steps": warmup, "lr_peak": peak, "lr_end": end,
                     "kl_ceiling": ceiling, "kl_backoff": backoff, "kl_backoffs": cuts, "holdout_patience": patience,
                     "kl_coef": floor, "kl_adapt": adapt, "kl_coef_max": cap,
                     "marginal": marginal, "temperature": temperature, "gain_z": gain_z},
    }  # fmt: skip


def _device(name: str) -> torch.device:
    if name == "auto":
        return torch.device("cuda" if torch.cuda.is_available() else "cpu")
    return torch.device(name)


def _workers(cfg: dict) -> int:
    # unit tests label and check in-process; the sbatch does not set this
    if os.environ.get("TANK_FINETUNE_WORKERS") == "0":
        return 0
    return int(cfg["rollout"]["workers"])


def _write(path: str, doc: dict) -> None:
    tmp = path + ".tmp"
    with open(tmp, "w") as f:
        json.dump(doc, f, indent=1)
        f.write("\n")
    os.replace(tmp, path)


def _format_data(data: str | list[str] | tuple[str, ...], *, rel: bool = False):
    dirs = data_dirs(data)
    conv = (lambda d: os.path.relpath(os.path.abspath(d), REPO)) if rel else os.path.abspath
    mapped = [conv(d) for d in dirs]
    return mapped[0] if (isinstance(data, str) and len(mapped) == 1) else mapped


def _place_means(labeled: list[dict]) -> dict:
    """Mean normalised advantage and share above 0, by official place, over every decision of ``labeled``."""
    out = {}
    for place in (1, 2, 3, 4):
        vals = [m["a"] for m in labeled if m["place"] == place and "a" in m]
        if vals:
            v = np.concatenate(vals)
            out[str(place)] = {"rows": int(len(v)), "mean": float(v.mean()), "share_above_0": float((v > 0).mean())}
    return out


def signal_report(data: str | list[str] | tuple[str, ...], code_hash: str, loadout: str = LOADOUT,
                  lambdas=(LEAGUE_LAMBDA, 1.0), share: float = 0.2, split_mode: str = "chronological") -> dict:  # fmt: skip
    """The reward signal of one or more trace directories, with no weights: Phi, u and the advantage by place."""
    matches, rejected = load_matches(data, code_hash, loadout)
    tracks, bad = [], []
    for m in matches:
        try:
            tracks.append((m, outcome_track(m)))
        except ValueError as exc:
            bad.append({"job_id": m["job_id"], "why": f"board: {exc}"})
    train_m, hold_m = split_holdout([m for m, _ in tracks], share, mode=split_mode)
    held = {m["job_id"] for m in hold_m}
    rows = sum(len(t["tick"]) for _, t in tracks)
    report = {"data": _format_data(data, rel=True), "code_hash": code_hash, "split_mode": split_mode, "matches": len(tracks),
              "rejected": len(rejected), "board_rejected": bad, "rows": rows, "train_matches": len(train_m),
              "holdout_matches": len(hold_m),
              "decisions_followed_by_a_phi_change": float(np.mean(np.concatenate([np.diff(t["phi"]) != 0 for _, t in tracks]))),
              "u_minus_last_phi": {"mean": float(np.mean([t["u"] - t["phi"][-1] for _, t in tracks])),
                                   "std": float(np.std([t["u"] - t["phi"][-1] for _, t in tracks]))},
              "by_lambda": {}}  # fmt: skip
    for lam in lambdas:
        per = [(m, advantages(t, lam)) for m, t in tracks]
        a_train = np.concatenate([a for m, a in per if m["job_id"] not in held])
        mu, sd = float(a_train.mean()), float(a_train.std())
        everything = np.concatenate([a for _, a in per])
        means = np.concatenate([np.full(len(a), a.mean()) for _, a in per])
        block = {"raw_train_mean": mu, "raw_train_std": sd, "between_match_var": float(np.var(means)),
                 "within_match_var": float(np.mean((everything - means) ** 2)), "by_place": {}}  # fmt: skip
        for place in (1, 2, 3, 4):
            v = np.concatenate([(a - mu) / (sd + 1e-8) for m, a in per if m["place"] == place] or [np.zeros(0)])
            if len(v):
                block["by_place"][str(place)] = {"rows": int(len(v)), "normalised_mean": float(v.mean()),
                                                 "share_above_0": float((v > 0).mean())}  # fmt: skip
        report["by_lambda"][str(lam)] = block
    return report


def confirm_command(out: str, weights: str, sha256: str, loadout: str, mode: str) -> str:
    """The tip bar: 1200 validation seeds against the league weights; read ``ub`` < 0.

    A start other than ``a9759ab1…`` is the check's reference, not the bar's.
    """
    ref = weights if sha256 == BASE_SHA256 else LEAGUE_WEIGHTS
    return (f"python3 -m tank.v10.evaluate --candidate v10:{os.path.join(out, 'weights', 'latest.bin')}:{loadout}:{mode} "
            f"--reference v10:{ref}:{loadout}:{mode} --split validation --allow-validation --seeds 1200 "
            f"--pool calibration --workers 2 --out {os.path.join(out, 'val_vs_league.json')}")  # fmt: skip


def check(out: str, *, workers: int | None = None) -> dict:
    """Read the candidate of ``out`` against its starting weights with the plan of ``config.check``; write the verdict.

    One final look (``playcheck.look``): rows go to ``check/`` as seeds finish, so a check that died is resumed by
    running this again.
    """
    with open(os.path.join(out, "finetune.json")) as f:
        report = json.load(f)
    with open(os.path.join(out, "run.json")) as f:
        run_doc = json.load(f)
    cfg = run_doc["config"]
    plan = check_plan(cfg)
    if report.get("verdict") not in ("check_pending", "candidate", "keep_league") or len(report.get("candidates") or []) != 1:
        raise SystemExit(f"{out} has no single candidate to check (verdict {report.get('verdict')})")
    weights = report["base_weights"]
    assert_weights(weights, report["base_weights_sha256"])
    loadout, mode = report["loadout"], report["mode"]
    (c,) = report["candidates"]
    path = os.path.join(out, c["file"])
    if sha256_file(path) != c["sha256"]:
        raise SystemExit(f"{path} is not the candidate the trainer wrote")
    rec = playcheck.look(plan, playcheck.arm(weights, loadout, mode, "start"), playcheck.arm(path, loadout, mode, f"epoch {c['epoch']}"),
                         os.path.join(out, "check"), "final", final=True,
                         workers=_workers(cfg) if workers is None else workers)  # fmt: skip
    keep = rec["decision"] == "pass"
    report["check"] = {
        **rec, "epoch": c["epoch"], "plan": plan, "rows_dir": "check",
        "rule": "head_to_head ub < 0, pool lb <= 0, every match clean (playcheck.decide, final look)",
        "reading": "delta = candidate - start mean place on dev seeds, the candidate fixed before any play; "
                   "a pass is not the tip bar, which is 1200 validation seeds against the league weights",
    }  # fmt: skip
    latest = os.path.join(out, "weights", "latest.bin")
    if keep:
        shutil.copyfile(path, latest)
        report["verdict"] = "candidate"
        report["selected_epoch"] = c["epoch"]
        report["latest_weights_sha256"] = sha256_file(latest)
        report["trained_decisions"] = report["base_trained_decisions"] + report["finetune_rows"]
        report["confirm"] = confirm_command(out, weights, report["base_weights_sha256"], loadout, mode)
    else:
        if os.path.exists(latest):
            os.remove(latest)
        report["verdict"] = "keep_league"
        report["selected_epoch"] = None
        report["latest_weights_sha256"] = None
        report["trained_decisions"] = report["base_trained_decisions"]
        report["confirm"] = None
    run_doc["latest_weights_sha256"] = report["latest_weights_sha256"]
    run_doc["trained_decisions"] = report["trained_decisions"]
    _write(os.path.join(out, "run.json"), run_doc)
    _write(os.path.join(out, "finetune.json"), report)
    print(json.dumps({"verdict": report["verdict"], "selected_epoch": report["selected_epoch"], "decision": rec["decision"],
                      "reason": rec["reason"], **{n: {k: r[k] for k in ("delta", "se", "ub", "lb", "clean")}
                                                  for n, r in rec["readings"].items()}}), flush=True)  # fmt: skip
    return report


def run(cfg: dict, weights: str, data: str | list[str] | tuple[str, ...], out: str, check_now: bool = True) -> dict:
    assert_bars()
    assert_out(out, weights)
    assert_fresh(out)
    update = cfg["update"]
    check_update(update)
    obj = check_objective(cfg)
    check_plan(cfg)
    patience = cfg.get("holdout_patience")
    if patience is not None:
        _whole(patience, "holdout_patience", 1)
    split_mode = cfg.get("split_mode", "chronological")
    if split_mode not in SPLIT_MODES:
        raise SystemExit(f"split_mode {split_mode!r}: expected one of {list(SPLIT_MODES)}")
    spec = load()
    expect = cfg["weights_sha256"]
    played_by = live_actor(cfg)
    raw_temp = played_by.get("temperature", cfg.get("temperature", 1.0))
    if isinstance(raw_temp, bool) or not isinstance(raw_temp, (int, float)) or float(raw_temp) <= 0:
        raise SystemExit(f"temperature {raw_temp!r} must be positive")
    temperature = float(raw_temp)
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
    kept = []
    for match in matches:
        try:
            track = outcome_track(match)
            match["track"] = track
            match["adv"] = advantages(track, obj["lambda"])
            kept.append(match)
        except ValueError as exc:
            rejected.append({"file": os.path.basename(match["file"]), "job_id": match["job_id"], "why": f"board: {exc}"})
    matches = kept
    if not matches:
        raise SystemExit(f"no official MAIN matches in {data}; rejected {len(rejected)}")
    train_m, hold_m = split_holdout(matches, cfg.get("holdout_share", 0.2), mode=split_mode)
    workers = _workers(cfg)
    t0 = time.monotonic()
    print(f"======== VERSION {VERSION} official finetune ({obj['objective']}) ========", flush=True)
    print(f"matches {len(matches)} train {len(train_m)} holdout {len(hold_m)} split {split_mode} label_workers {workers}", flush=True)
    labeled, failed = label_matches(spec, train_m + hold_m, workers)
    label_seconds = round(time.monotonic() - t0, 3)
    hold_ids = {x["job_id"] for x in hold_m}
    failed_ids = {row["job_id"] for row in failed}
    keep_zero = obj["objective"] == "advantage"
    train_lab = [m for m in labeled if m["job_id"] not in hold_ids and m["job_id"] not in failed_ids]
    hold_lab = [m for m in labeled if m["job_id"] in hold_ids]
    for match in train_m + hold_m:
        match.pop("rows", None)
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
    audit = provenance(base, train_lab + hold_lab, device)
    ident = identification(played_by, audit)
    base_trained = int(played_by["trained_decisions"])
    common = {
        "kind": "tank v10 official-trace fine-tune",
        "version": VERSION,
        "stage": "finetune",
        "objective": obj["objective"],
        "loadout": cfg.get("loadout", LOADOUT),
        "mode": cfg.get("mode", "argmax"),
        "base_weights": os.path.abspath(weights),
        "base_weights_sha256": expect,
        "base_trained_decisions": base_trained,
        "trace_code_hash": cfg["code_hash"],
        "trace_code_hash_note": "the live MAIN export that played the traces; not the hash of any export of this fine-tune",
        "trace_actor": {k: played_by[k] for k in ("version", "weights_sha256", "mode", "loadout")},
        "identification": ident,
        "audit": audit,
        "live_place": _live_place(matches),
        "data": _format_data(data),
        "split_mode": split_mode,
        "matches": len(matches),
        "place_counts": {str(place): sum(1 for m in matches if m["place"] == place) for place in (1, 2, 3, 4)},
        "train_matches": len(train_m),
        "holdout_matches": len(hold_m),
        "rejected": len(rejected),
        "rejected_board": [r for r in rejected if str(r.get("why", "")).startswith("board")],
        "label_failed": failed,
    }
    if not ident["identified"]:
        report = {
            **common,
            "verdict": "unidentified",
            "finetune_rows": 0,
            "trained_decisions": base_trained,
            "candidates": [],
            "selected_epoch": None,
            "latest_weights_sha256": None,
            "confirm": None,
            "seconds": round(time.monotonic() - t0, 3),
            "label_seconds": label_seconds,
            "device": str(device),
            "opponents": sorted({p["display_name"] for m in matches for p in m["opponents"] if p.get("display_name")}),
            "seat_bars": {k: LIMITS[k] for k in BARS},
            "submit": "no: this tool does not post and does not write tank/runscript.js",
        }
        os.makedirs(out, exist_ok=True)
        _write(os.path.join(out, "run.json"), {
            "version": VERSION, "stage": "finetune", "trained_decisions": base_trained, "base_trained_decisions": base_trained,
            "finetune_rows": 0, "latest_weights_sha256": None, "config": {**cfg, "seed_stream": cfg.get("seed_stream", "official_main")},
            "seed_stream_note": "official MAIN traces, not the smoke stream",
        })  # fmt: skip
        _write(os.path.join(out, "finetune.json"), report)
        print(json.dumps({"verdict": report["verdict"], "matches": report["matches"], "live_place": report["live_place"],
                          **{k: audit[k] for k in ("rows", "agree_all", "disagree_rows")}}), flush=True)  # fmt: skip
        return report
    critic_note: str | dict = "Phi (the league critic with its residual at 0)"
    val_epochs = obj.get("value_warmup_epochs", 0)
    if obj["objective"] == "advantage" and val_epochs > 0:
        critic_note = fit_trace_critic(
            spec, train_lab, hold_lab, obj["lambda"], epochs=val_epochs,
            lr=obj.get("value_lr", 2e-4), hidden=obj.get("value_hidden", 64),
            minibatch=int(update["minibatch"]), seed=int(cfg["seed"]), device=device,
        )
    train_rows = stack(train_lab, table, keep_zero)
    hold_rows = stack(hold_lab, table, keep_zero)
    if len(train_rows["w"]) == 0:
        raise SystemExit("no decisions to update")
    adv_stats = normalize(train_rows, hold_rows)
    marginal = bool(cfg.get("marginal_likelihood", True))
    mkw = {"marginal": marginal, "temperature": temperature}
    for rows in (train_rows, hold_rows):
        if "a" in rows:
            rows["ll0"] = base_ll(base, rows, device, **mkw)
    train_before = measure(actor, train_rows, device, **mkw)
    result = train_loop(actor, base, train_rows, hold_rows, update, device, seed=int(cfg["seed"]),
                        rise=float(cfg["holdout_nll_rise"]), patience=patience,
                        deadline=t0 + float(update["max_hours"]) * 3600.0, objective=obj["objective"],
                        clip=obj["clip"], keep=1, marginal=marginal, temperature=temperature,
                        gain_z=obj.get("gain_z", 0.0))  # fmt: skip
    hold_before = result["holdout_before"]
    hold_after = measure(actor, hold_rows, device, base, **mkw)
    train_after = measure(actor, train_rows, device, **mkw)
    log = result["log"]
    os.makedirs(os.path.join(out, "weights"), exist_ok=True)
    probe = Actor(spec, seed=0)
    cands = []
    for c in result["candidates"]:
        probe.load_state_dict(c["state"])
        name = os.path.join("weights", f"epoch_{c['epoch']}.bin")
        probe.blob().tofile(os.path.join(out, name))
        h = c["hold"]
        cands.append({"epoch": c["epoch"], "file": name, "sha256": sha256_file(os.path.join(out, name)),
                      "holdout_score": c["score"], "holdout_gain": h["gain"], "holdout_trunc_gain": h["trunc_gain"],
                      "holdout_gain_se": h["gain_se"], "holdout_nll": h["nll"],
                      "holdout_agree": h["agree"], "holdout_changed_adv": h["changed_adv"], "holdout_kl": h["kl"]})  # fmt: skip
    finetune_rows = int(len(train_rows["w"]))
    if adv_stats:
        for m in train_lab:
            m["a"] = (np.asarray(m["adv"], np.float32) - adv_stats["raw_mean"]) / (adv_stats["raw_std"] + 1e-8)
    report = {
        **common,
        "advantage": {"lambda": obj["lambda"], "clip": obj["clip"], "critic": critic_note,
                      **adv_stats, "train_by_place": _place_means(train_lab) if adv_stats else {}},  # fmt: skip
        "finetune_rows": finetune_rows,
        "trained_decisions": base_trained,
        "place_weight": {str(k): v for k, v in table.items()},
        "dropped_unsaid_train": train_rows["unsaid"],
        "dropped_zero_weight_train": train_rows["zero_weight"],
        "zero_weight_rows_in_update": train_rows["zero_weight_kept"],
        "holdout_rows": int(len(hold_rows["w"])),
        "train_nll_before": train_before["nll"],
        "train_nll_after": train_after["nll"],
        "holdout_nll_before": hold_before["nll"],
        "holdout_nll_after": hold_after["nll"],
        "train_agree_before": train_before["agree"],
        "train_agree_after": train_after["agree"],
        "holdout_agree_before": hold_before["agree"],
        "holdout_agree_after": hold_after["agree"],
        "holdout_gain_after": hold_after["gain"],
        "holdout_trunc_gain_after": hold_after["trunc_gain"],
        "holdout_gain_se_after": hold_after["gain_se"],
        "holdout_changed_adv_after": hold_after["changed_adv"],
        "holdout_kl_after": hold_after["kl"],
        "train_coverage": coverage(np.concatenate([m["lab"] for m in train_lab])) if train_lab else {},
        "stop": result["stop"],
        "epochs": result["epochs"],
        "selection_score": result["score"],
        "best_epoch": result["best_epoch"],
        "candidates": cands,
        "kl_undone": result["kl_undone"],
        "lr_scale": result["lr_scale"],
        "kl_coef_end": result["kl_coef_end"],
        "schedule": result["schedule"],
        "seconds": round(time.monotonic() - t0, 3),
        "label_seconds": label_seconds,
        "train_seconds": result["train_seconds"],
        "device": str(device),
        "opponents": sorted({p["display_name"] for m in matches for p in m["opponents"] if p.get("display_name")}),
        "seat_bars": {k: LIMITS[k] for k in BARS},
        "verdict": "check_pending" if cands else "keep_league",
        "selected_epoch": None,
        "latest_weights_sha256": None,
        "confirm": None,
        "submit": "no: this tool does not post and does not write tank/runscript.js",
    }
    run_doc = {
        "version": VERSION,
        "stage": "finetune",
        "trained_decisions": base_trained,
        "base_trained_decisions": base_trained,
        "finetune_rows": finetune_rows,
        "latest_weights_sha256": None,
        # export.py reads config.seed_stream off this object
        "config": {**cfg, "seed_stream": cfg.get("seed_stream", "official_main")},
        "seed_stream_note": "official MAIN traces, not the smoke stream",
    }
    _write(os.path.join(out, "run.json"), run_doc)
    _write(os.path.join(out, "finetune.json"), report)
    with open(os.path.join(out, "log.jsonl"), "w") as f:
        for row in log:
            f.write(json.dumps(row) + "\n")
    print(json.dumps({k: report[k] for k in ("objective", "stop", "epochs", "best_epoch", "finetune_rows", "holdout_nll_before",
                                             "holdout_nll_after", "holdout_agree_before", "holdout_agree_after",
                                             "holdout_gain_after", "verdict")}), flush=True)  # fmt: skip
    if cands and check_now:
        report = check(out)
    return report


def main(argv: list[str] | None = None) -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--config", default=os.path.join(os.path.dirname(__file__), "config.finetune.json"))
    ap.add_argument("--weights")
    ap.add_argument("--data")
    ap.add_argument("--out")
    ap.add_argument("--no-check", action="store_true", help="train and write the candidate; check it later with --check-only")
    ap.add_argument("--check-only", action="store_true", help="check the candidate of --out (resumes the rows in <out>/check)")
    ap.add_argument("--signal", action="store_true", help="print the reward signal of --data; no weights, no training")
    args = ap.parse_args(argv)
    with open(args.config) as f:
        cfg = json.load(f)
    data = args.data or cfg["data"]
    out = args.out or cfg["run"]
    if args.signal:
        lam = check_objective(cfg)["lambda"]
        print(json.dumps(signal_report(data, cfg["code_hash"], cfg.get("loadout", LOADOUT), (lam, 1.0),
                                       cfg.get("holdout_share", 0.2), cfg.get("split_mode", "chronological")), indent=1))  # fmt: skip
        return
    if args.check_only:
        check(out)
        return
    weights = args.weights or cfg["weights"]
    run(cfg, weights, data, out, check_now=not args.no_check)


if __name__ == "__main__":
    main(sys.argv[1:])
