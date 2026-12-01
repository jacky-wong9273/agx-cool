"""PPO learner for the self-play trainer.

Objective per minibatch (all terms averaged over decisions):

    loss = policy_loss + value_coef * huber(V, G) - entropy_coef * H(pi)
           + magnet_coef * KL(pi || magnet)

- `policy_loss` is the clipped PPO surrogate with a dual clip on negative
  advantages (the surrogate never exceeds `dual_clip * |A|`), which bounds the
  step taken on a stale, very unlikely action with a large loss.
- Advantages are GAE(lambda) with gamma = 1 over one seat's decisions in one
  hand; the only reward is the terminal chip result in stack units.
- `G` (value target) is advantage + value, with a Huber loss because chip
  results are heavy-tailed.
- The magnet starts as the uniform distribution over legal actions and is
  replaced by a frozen copy of the policy every `magnet_minutes`. The KL term
  pulls each update toward the last magnet, which damps self-play cycling.

Values and magnet log-probabilities are recomputed by the learner on the whole
batch before the epochs start, so GAE uses the current critic rather than the
actor's stale copy.
"""

from __future__ import annotations

import math
import time
from contextlib import nullcontext

import numpy as np
import torch
import torch.nn.functional as F

from poker.train.config import TrainConfig, lerp
from poker.train.model import ModelConfig, build_model

DATA_KEYS = ("scalars", "hand_class", "tokens", "token_mask", "legal", "action", "logp", "version", "reward", "last")


def assemble(chunks: list[dict], current_version: int, max_lag: int) -> tuple[dict, dict]:
    """Concatenate actor chunks and drop episodes that are too far behind the learner."""
    arrays = {key: np.concatenate([chunk[key] for chunk in chunks]) for key in DATA_KEYS}
    total = arrays["action"].shape[0]
    last = arrays["last"]
    starts = np.flatnonzero(np.concatenate([[True], last[:-1]]))
    lengths = np.diff(np.concatenate([starts, [total]]))
    min_version = np.minimum.reduceat(arrays["version"], starts)
    keep_episode = (current_version - min_version) <= max_lag
    keep = np.repeat(keep_episode, lengths)
    data = {key: value[keep] for key, value in arrays.items()}
    info = {
        "steps": int(total),
        "kept_steps": int(keep.sum()),
        "episodes": int(starts.size),
        "dropped_episodes": int((~keep_episode).sum()),
        "mean_lag": float(np.mean(current_version - arrays["version"])) if total else 0.0,
    }
    return data, info


def gae(values: np.ndarray, rewards: np.ndarray, last: np.ndarray, lam: float) -> tuple[np.ndarray, np.ndarray]:
    """GAE(lambda), gamma = 1, for contiguous episodes. `last` marks each episode's final step."""
    total = values.shape[0]
    next_values = np.concatenate([values[1:], [0.0]]).astype(np.float64)
    next_values[last] = 0.0
    deltas = rewards.astype(np.float64) + next_values - values
    ends = np.flatnonzero(last)
    episode_of = np.searchsorted(ends, np.arange(total))
    from_end = ends[episode_of] - np.arange(total)
    advantages = np.zeros(total, dtype=np.float64)
    finals = from_end == 0
    advantages[finals] = deltas[finals]
    for distance in range(1, int(from_end.max(initial=0)) + 1):
        index = np.flatnonzero(from_end == distance)
        advantages[index] = deltas[index] + lam * advantages[index + 1]
    returns = advantages + values
    return advantages.astype(np.float32), returns.astype(np.float32)


def schedule(cfg: TrainConfig, progress: float) -> dict:
    """Learning rate and regularizer weights at a point in the budget."""
    if progress < cfg.warmup_fraction:
        lr = cfg.lr * max(progress / max(cfg.warmup_fraction, 1e-9), 0.05)
    else:
        span = (progress - cfg.warmup_fraction) / max(1.0 - cfg.warmup_fraction, 1e-9)
        lr = cfg.lr_final + 0.5 * (cfg.lr - cfg.lr_final) * (1.0 + math.cos(math.pi * min(span, 1.0)))
    return {
        "lr": lr,
        "entropy_coef": lerp(cfg.entropy_start, cfg.entropy_end, progress),
        "magnet_coef": lerp(cfg.magnet_start, cfg.magnet_end, progress),
    }


class PPOLearner:
    def __init__(self, cfg: TrainConfig, model_config: ModelConfig, device: torch.device) -> None:
        self.cfg = cfg
        self.device = device
        self.model = build_model(model_config).to(device)
        self.magnet = build_model(model_config).to(device)
        self.magnet.load_state_dict(self.model.state_dict())
        self.magnet.eval()
        for parameter in self.magnet.parameters():
            parameter.requires_grad_(False)
        self.magnet_uniform = True
        self.optimizer = torch.optim.AdamW(
            self.model.parameters(), lr=cfg.lr, weight_decay=cfg.weight_decay, eps=1e-5
        )
        self.use_amp = bool(cfg.amp and device.type == "cuda")

    def autocast(self):
        if self.use_amp:
            return torch.autocast(device_type="cuda", dtype=torch.bfloat16)
        return nullcontext()

    def refresh_magnet(self) -> None:
        self.magnet.load_state_dict(self.model.state_dict())
        self.magnet_uniform = False

    def state_dict(self) -> dict:
        return {
            "model": self.model.state_dict(),
            "magnet": self.magnet.state_dict(),
            "magnet_uniform": self.magnet_uniform,
            "optimizer": self.optimizer.state_dict(),
        }

    def load_state_dict(self, state: dict) -> None:
        self.model.load_state_dict(state["model"])
        self.magnet.load_state_dict(state["magnet"])
        self.magnet_uniform = bool(state["magnet_uniform"])
        self.optimizer.load_state_dict(state["optimizer"])

    @torch.no_grad()
    def _prepass(self, resident: dict) -> tuple[np.ndarray, torch.Tensor]:
        total = resident["legal"].shape[0]
        values = np.zeros(total, dtype=np.float32)
        magnet_logp = torch.zeros(total, resident["legal"].shape[1], device=self.device)
        self.model.eval()
        step = self.cfg.minibatch
        for start in range(0, total, step):
            index = slice(start, min(start + step, total))
            inputs = _take(resident, index)
            with self.autocast():
                _, value = self.model(**inputs)
                if self.magnet_uniform:
                    legal = inputs["legal"].float()
                    magnet_logits = torch.where(inputs["legal"], torch.zeros_like(legal), torch.full_like(legal, -1e9))
                else:
                    magnet_logits, _ = self.magnet(**inputs)
            values[index] = value.float().cpu().numpy()
            magnet_logp[index] = torch.log_softmax(magnet_logits.float(), dim=-1)
        return values, magnet_logp

    def update(self, data: dict, progress: float) -> dict:
        started = time.time()
        coefs = schedule(self.cfg, progress)
        for group in self.optimizer.param_groups:
            group["lr"] = coefs["lr"]
        total = data["action"].shape[0]
        resident = resident_inputs(data, self.device)
        values, magnet_logp = self._prepass(resident)
        advantages, returns = gae(values, data["reward"], data["last"], self.cfg.gae_lambda)
        adv_mean, adv_std = float(advantages.mean()), float(advantages.std() + 1e-8)
        norm_adv = torch.as_tensor((advantages - adv_mean) / adv_std, device=self.device)
        returns_t = torch.as_tensor(returns, device=self.device)
        actions_t = torch.as_tensor(data["action"].astype(np.int64), device=self.device)
        old_logp_t = torch.as_tensor(data["logp"], device=self.device)
        sums = {key: 0.0 for key in ("policy_loss", "value_loss", "entropy", "magnet_kl", "approx_kl", "clip_frac", "grad_norm")}
        steps = 0
        self.model.train()
        generator = torch.Generator().manual_seed(int(time.time() * 1000) % (2**31))
        for _ in range(self.cfg.epochs):
            order = torch.randperm(total, generator=generator).to(self.device)
            for start in range(0, total, self.cfg.minibatch):
                index_t = order[start:start + self.cfg.minibatch]
                if index_t.numel() < max(self.cfg.minibatch // 4, 1) and start > 0:
                    continue
                inputs = _take(resident, index_t)
                with self.autocast():
                    logits, value = self.model(**inputs)
                log_probs = torch.log_softmax(logits.float(), dim=-1)
                probs = log_probs.exp()
                legal = inputs["legal"]
                new_logp = log_probs.gather(1, actions_t[index_t].unsqueeze(1)).squeeze(1)
                ratio = torch.exp(new_logp - old_logp_t[index_t])
                adv = norm_adv[index_t]
                surrogate = torch.min(ratio * adv, torch.clamp(ratio, 1 - self.cfg.clip, 1 + self.cfg.clip) * adv)
                surrogate = torch.where(adv < 0, torch.max(surrogate, self.cfg.dual_clip * adv), surrogate)
                policy_loss = -surrogate.mean()
                value_loss = F.huber_loss(value.float(), returns_t[index_t], delta=self.cfg.huber_delta)
                entropy = -torch.where(legal, probs * log_probs, torch.zeros_like(probs)).sum(dim=1).mean()
                magnet_kl = torch.where(
                    legal, probs * (log_probs - magnet_logp[index_t]), torch.zeros_like(probs)
                ).sum(dim=1).mean()
                loss = (
                    policy_loss
                    + self.cfg.value_coef * value_loss
                    - coefs["entropy_coef"] * entropy
                    + coefs["magnet_coef"] * magnet_kl
                )
                self.optimizer.zero_grad(set_to_none=True)
                loss.backward()
                grad_norm = torch.nn.utils.clip_grad_norm_(self.model.parameters(), self.cfg.max_grad_norm)
                self.optimizer.step()
                with torch.no_grad():
                    log_ratio = new_logp - old_logp_t[index_t]
                    sums["approx_kl"] += float(((ratio - 1) - log_ratio).mean())
                    sums["clip_frac"] += float(((ratio - 1).abs() > self.cfg.clip).float().mean())
                sums["policy_loss"] += policy_loss.item()
                sums["value_loss"] += value_loss.item()
                sums["entropy"] += entropy.item()
                sums["magnet_kl"] += magnet_kl.item()
                sums["grad_norm"] += grad_norm.item()
                steps += 1
        self.model.eval()
        variance = float(np.var(returns))
        explained = 1.0 - float(np.var(returns - values)) / variance if variance > 1e-12 else 0.0
        stats = {key: value / max(steps, 1) for key, value in sums.items()}
        stats.update(
            {
                "decisions": int(total),
                "gradient_steps": steps,
                "explained_variance": explained,
                "value_mean": float(values.mean()),
                "return_mean": float(returns.mean()),
                "reward_mean_stack": float(data["reward"][data["last"]].mean()) if data["last"].any() else 0.0,
                "advantage_std": adv_std,
                "update_seconds": time.time() - started,
                **coefs,
            }
        )
        return stats


NET_INPUTS = ("scalars", "hand_class", "tokens", "token_mask", "legal")


def resident_inputs(data: dict, device: torch.device) -> dict:
    """The whole batch on the learner device; float16 features stay float16 until a minibatch is taken."""
    return {key: torch.as_tensor(data[key]).to(device) for key in NET_INPUTS}


def _take(resident: dict, index: torch.Tensor | slice) -> dict:
    return {
        "scalars": resident["scalars"][index].float(),
        "hand_class": resident["hand_class"][index].long(),
        "tokens": resident["tokens"][index].float(),
        "token_mask": resident["token_mask"][index].bool(),
        "legal": resident["legal"][index].bool(),
    }


def gpu_memory_probe(learner: PPOLearner, scalar_dim: int, token_shape: tuple[int, int], num_actions: int) -> float:
    """Peak CUDA memory (GB): a resident batch 1.5x `batch_decisions` plus one full-size minibatch
    forward/backward with every token slot filled. AdamW state (2 x parameters) is added analytically."""
    if learner.device.type != "cuda":
        return 0.0
    device = learner.device
    rows = int(learner.cfg.batch_decisions * 1.5)
    torch.cuda.reset_peak_memory_stats(device)
    resident = {
        "scalars": torch.rand(rows, scalar_dim, device=device).half(),
        "hand_class": torch.randint(0, 169, (rows,), device=device),
        "tokens": torch.rand(rows, *token_shape, device=device).half(),
        "token_mask": torch.ones(rows, token_shape[0], dtype=torch.bool, device=device),
        "legal": torch.ones(rows, num_actions, dtype=torch.bool, device=device),
    }
    magnet_logp = torch.zeros(rows, num_actions, device=device)
    inputs = _take(resident, torch.arange(min(learner.cfg.minibatch, rows), device=device))
    learner.model.train()
    with learner.autocast():
        logits, value = learner.model(**inputs)
    loss = torch.log_softmax(logits.float(), dim=-1).mean() + value.float().pow(2).mean()
    loss.backward()
    learner.optimizer.zero_grad(set_to_none=True)
    learner.model.eval()
    torch.cuda.synchronize(device)
    optimizer_bytes = 2 * 4 * sum(parameter.numel() for parameter in learner.model.parameters())
    peak = (torch.cuda.max_memory_allocated(device) + optimizer_bytes) / 2**30
    del resident, magnet_logp, inputs, logits, value, loss
    torch.cuda.empty_cache()
    return peak
