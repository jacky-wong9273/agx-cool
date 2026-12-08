"""Advantage estimation and the PPO update.

Reward is the change of the score potential Phi and the match ends with Phi = u (the place
utility), with no discount. The critic predicts U = E[u | state] as Phi + residual, so the
temporal difference of a seat between two of its decisions is simply U' - U and the rewards
telescope to u whatever the potential is.
"""

from __future__ import annotations

import copy

import numpy as np
import torch
import torch.nn.functional as Fn

CRITIC_KEYS = ("grid", "cells", "planes", "vals", "vec", "own")


def gae(U: np.ndarray, traj: np.ndarray, tick: np.ndarray, u_final: np.ndarray, lam: float):
    """Advantages and lambda-returns per seat trajectory.

    Rows of one trajectory are contiguous and ordered by tick. ``lam`` is per tick: between two
    decisions ``dt`` ticks apart the trace decays by ``lam ** dt``, which also bridges dead time.
    """
    n = len(U)
    adv = np.zeros(n, dtype=np.float32)
    nxt_adv = 0.0
    for i in range(n - 1, -1, -1):
        last = i == n - 1 or traj[i + 1] != traj[i]
        if last:
            adv[i] = u_final[i] - U[i]
        else:
            adv[i] = (U[i + 1] - U[i]) + (lam ** float(tick[i + 1] - tick[i])) * nxt_adv
        nxt_adv = adv[i]
    return adv, adv + U


def to_device(data: dict, keys, idx, device):
    return [torch.from_numpy(data[k][idx]).to(device, non_blocking=True) for k in keys]


@torch.no_grad()
def evaluate(actor, critic, data: dict, device, potential: bool, chunk: int = 8192):
    """Old log-probabilities (recomputed in torch) and critic values U for every row."""
    n = len(data["tick"])
    logp = np.zeros(n, dtype=np.float32)
    U = np.zeros(n, dtype=np.float32)
    actor.eval()
    critic.eval()
    for s in range(0, n, chunk):
        idx = slice(s, min(n, s + chunk))
        rec = torch.from_numpy(data["rec"][idx]).to(device)
        out = actor(rec)
        logp[idx] = out["logp"].float().cpu().numpy()
        v, _, _ = critic(*to_device(data, CRITIC_KEYS, idx, device))
        U[idx] = v.float().cpu().numpy() + (data["phi"][idx] if potential else 0.0)
        del rec, out, v
    return logp, U


def update(actor, critic, opt_a, opt_c, data: dict, cfg: dict, device, rng: np.random.Generator, entropy_coef: float,
           scaler=None, train_actor: bool = True, lr_scale: float = 1.0) -> dict:  # fmt: skip
    """One PPO iteration over ``data`` (from rollout.concat). Returns statistics.

    ``scaler`` (a torch GradScaler) turns on mixed precision for the critic; it is only meant for CUDA.
    ``train_actor`` False trains the critic only: the actor, its optimizer and its learning rate are left as they are.
    ``lr_scale`` scales the actor step size during ``continuation.actor_warmup_iterations`` without mutating the base adaptive lr.
    """
    potential = cfg.get("potential", True)
    undo_kl = bool(cfg.get("undo_kl_breach", False))
    n = len(data["tick"])
    old_logp, U = evaluate(actor, critic, data, device, potential)
    adv, ret = gae(U, data["traj"], data["tick"], data["u"], cfg["lambda"])
    js_logp = data["rec"][:, -1]
    stats = {
        "rows": int(n),
        "logp_js_torch_max_abs": float(np.abs(js_logp - old_logp).max()) if n else 0.0,
        # share of the variance of the final utility that the critic explains before this update
        "value_explained": float(1.0 - np.var(data["u"] - U) / max(np.var(data["u"]), 1e-8)),
        "potential_explained": float(1.0 - np.var(data["u"] - data["phi"]) / max(np.var(data["u"]), 1e-8)),
        "U_mean": float(U.mean()), "adv_std": float(adv.std()), "return_mean": float(ret.mean()),
    }  # fmt: skip
    adv_n = (adv - adv.mean()) / (adv.std() + 1e-8)
    t_adv = torch.from_numpy(adv_n)
    t_ret = torch.from_numpy(ret)
    t_old = torch.from_numpy(old_logp)
    t_phi = torch.from_numpy(data["phi"])
    t_place = torch.from_numpy(data["place"].astype(np.int64))
    t_points = torch.from_numpy(data["points"] / 30.0)
    mb = min(cfg["minibatch"], n)
    clip, kl_target = cfg["clip"], cfg["kl_target"]
    amp = scaler is not None and device.type == "cuda"
    base_lr = opt_a.param_groups[0]["lr"]
    step_lr = base_lr * lr_scale if (train_actor and lr_scale < 1.0) else base_lr
    if train_actor and lr_scale < 1.0:
        for g in opt_a.param_groups:
            g["lr"] = step_lr
    actor.train()
    critic.train()
    sums = {"pi": 0.0, "v": 0.0, "ent": 0.0, "kl": 0.0, "clipfrac": 0.0, "aux_place": 0.0, "aux_points": 0.0}
    steps = actor_steps = actor_undone = 0
    breach_kl: float | None = None
    stop_actor = not train_actor
    for epoch in range(cfg["epochs"]):
        perm = rng.permutation(n)
        for s in range(0, n - mb + 1, mb):
            idx = np.sort(perm[s : s + mb])
            ti = torch.from_numpy(idx)
            # ---- critic
            with torch.autocast(device.type, enabled=amp):
                batch = to_device(data, CRITIC_KEYS, idx, device)
                v, place, points = critic(*batch)
            v = v.float() + (t_phi[ti].to(device) if potential else 0.0)
            loss_v = Fn.smooth_l1_loss(v, t_ret[ti].to(device), beta=0.5)
            loss_place = Fn.cross_entropy(place.float(), t_place[ti].to(device))
            loss_points = Fn.smooth_l1_loss(points.float(), t_points[ti].to(device))
            loss_c = loss_v + cfg["aux_place"] * loss_place + cfg["aux_points"] * loss_points
            opt_c.zero_grad(set_to_none=True)
            if amp:
                scaler.scale(loss_c).backward()
                scaler.unscale_(opt_c)
                torch.nn.utils.clip_grad_norm_(critic.parameters(), cfg["max_grad_norm"])
                scaler.step(opt_c)
                scaler.update()
            else:
                loss_c.backward()
                torch.nn.utils.clip_grad_norm_(critic.parameters(), cfg["max_grad_norm"])
                opt_c.step()
            sums["v"] += loss_v.item()
            sums["aux_place"] += loss_place.item()
            sums["aux_points"] += loss_points.item()
            steps += 1
            del batch, v, place, points, loss_v, loss_place, loss_points, loss_c
            # ---- actor
            if stop_actor:
                continue
            rec_mb = torch.from_numpy(data["rec"][idx]).to(device)
            out = actor(rec_mb)
            a = t_adv[ti].to(device)
            old = t_old[ti].to(device)
            ratio = torch.exp(out["logp"] - old)
            loss_pi = -torch.min(ratio * a, torch.clamp(ratio, 1 - clip, 1 + clip) * a).mean()
            ent = out["entropy"].mean()
            actor_before = {k: v.detach().clone() for k, v in actor.state_dict().items()} if undo_kl else None
            opt_a_before = copy.deepcopy(opt_a.state_dict()) if undo_kl else None
            opt_a.zero_grad(set_to_none=True)
            (loss_pi - entropy_coef * ent).backward()
            torch.nn.utils.clip_grad_norm_(actor.parameters(), cfg["max_grad_norm"])
            opt_a.step()
            if undo_kl:
                with torch.no_grad():
                    post_logp = actor(rec_mb)["logp"]
                    dlp = post_logp - old
                    approx_kl = (torch.exp(dlp) - 1.0 - dlp).mean().item()
                    kl = max((old - post_logp).mean().item(), approx_kl)
                if kl > 1.5 * kl_target:
                    actor.load_state_dict(actor_before)
                    opt_a.load_state_dict(opt_a_before)
                    actor_undone += 1
                    breach_kl = kl
                    stop_actor = True
                    del rec_mb, out, a, old, ratio, loss_pi, ent, actor_before, opt_a_before
                    continue
                with torch.no_grad():
                    sums["clipfrac"] += ((torch.exp(dlp) - 1).abs() > clip).float().mean().item()
            else:
                with torch.no_grad():
                    kl = (old - out["logp"]).mean().item()
                    sums["clipfrac"] += ((ratio - 1).abs() > clip).float().mean().item()
            sums["pi"] += loss_pi.item()
            sums["ent"] += ent.item()
            sums["kl"] += kl
            actor_steps += 1
            del rec_mb, out, a, old, ratio, loss_pi, ent, actor_before, opt_a_before
            if kl > 1.5 * kl_target:
                stop_actor = True  # the critic keeps training on the remaining minibatches
    for k in ("v", "aux_place", "aux_points"):
        stats[k] = sums[k] / max(steps, 1)
    for k in ("pi", "ent", "kl", "clipfrac"):
        stats[k] = sums[k] / max(actor_steps, 1)
    if undo_kl:
        stats["actor_kl_undone"] = actor_undone
        if actor_steps == 0 and breach_kl is not None:
            stats["kl"] = breach_kl
    stats["critic_steps"] = steps
    stats["actor_steps"] = actor_steps
    stats["actor_stopped_on_kl"] = stop_actor and train_actor
    # learning-rate rule: shrink after an early stop, grow when the policy barely moved (after actor warmup)
    lr = base_lr
    if train_actor and stop_actor:
        lr = max(lr / 1.5, cfg.get("lr_min", 1e-5))
    elif train_actor and lr_scale >= 1.0 and stats["kl"] < kl_target / 2:
        lr = min(lr * 1.1, cfg.get("lr_max", 1e-3))
    for g in opt_a.param_groups:
        g["lr"] = lr
    stats["lr_actor"] = step_lr if (train_actor and lr_scale < 1.0 and not stop_actor) else (lr * lr_scale if (train_actor and lr_scale < 1.0) else lr)
    return stats
