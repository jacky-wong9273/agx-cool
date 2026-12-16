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

cash-rnn (`arch` "rnn", DESIGN_cash_rnn_distill.md) adds, on the same loop:

- per-decision street chip-flow rewards (`selfplay_rnn.py`), and GAE whose
  lambda across a street boundary is `street_lambda` (0: a street's last
  decision bootstraps from the critic at the seat's next decision instead of
  taking later streets' realized results)
- advantages normalized per street when `street_adv_norm` is set
- on decisions from teacher-level phases, `distill_coef * KL(teacher || pi)`
  with the frozen cash-nn v1 teacher's policy renormalized on the learner's
  legal mask, and `teacher_value_coef * huber(V, V_teacher)` with the
  teacher's value moved to the learner's return-to-go units. The teacher runs
  once per batch in the prepass, on the v1 inputs the actors stored.
"""

from __future__ import annotations

import math
import time
from contextlib import nullcontext

import numpy as np
import torch
import torch.nn.functional as F

from poker.train.config import TrainConfig, lerp, ramp
from poker.train.model import ModelConfig, build_model

DATA_KEYS = ("scalars", "hand_class", "tokens", "token_mask", "legal", "action", "logp", "version", "reward", "last")
RNN_DATA_KEYS = ("scalars", "hand_class", "street", "tokens", "token_mask", "legal", "action", "logp", "version",
                 "reward", "last", "cut", "invested", "teacher")
TEACHER_KEYS = ("t_scalars", "t_hand_class", "t_tokens", "t_token_mask", "t_legal")


def assemble(chunks: list[dict], current_version: int, max_lag: int, keys: tuple = DATA_KEYS) -> tuple[dict, dict]:
    """Concatenate actor chunks and drop episodes that are too far behind the learner.

    With `teacher` among `keys`, the teacher arrays (`t_*`, one row per `teacher` row,
    in row order) are concatenated and filtered the same way.
    """
    arrays = {key: np.concatenate([chunk[key] for chunk in chunks]) for key in keys}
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
    if "teacher" in arrays:
        parts = [chunk for chunk in chunks if chunk.get("t_legal") is not None]
        if parts:
            teacher_keep = keep[arrays["teacher"]]
            for key in TEACHER_KEYS:
                data[key] = np.concatenate([chunk[key] for chunk in parts])[teacher_keep]
        info["teacher_steps"] = int(data["teacher"].sum())
    return data, info


def gae(values: np.ndarray, rewards: np.ndarray, last: np.ndarray, lam) -> tuple[np.ndarray, np.ndarray]:
    """GAE(lambda), gamma = 1, for contiguous episodes. `last` marks each episode's final step.

    `lam` is one lambda or one per step; step t's entry scales the advantage carried
    back from step t + 1.
    """
    lam = np.broadcast_to(np.asarray(lam, dtype=np.float64), values.shape)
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
        advantages[index] = deltas[index] + lam[index] * advantages[index + 1]
    returns = advantages + values
    return advantages.astype(np.float32), returns.astype(np.float32)


def schedule(cfg: TrainConfig, progress: float) -> dict:
    """Learning rate and regularizer weights at a point in the budget."""
    if progress < cfg.warmup_fraction:
        lr = cfg.lr * max(progress / max(cfg.warmup_fraction, 1e-9), 0.05)
    else:
        span = (progress - cfg.warmup_fraction) / max(1.0 - cfg.warmup_fraction, 1e-9)
        lr = cfg.lr_final + 0.5 * (cfg.lr - cfg.lr_final) * (1.0 + math.cos(math.pi * min(span, 1.0)))
    coefs = {
        "lr": lr,
        "entropy_coef": lerp(cfg.entropy_start, cfg.entropy_end, progress),
        "magnet_coef": lerp(cfg.magnet_start, cfg.magnet_end, progress),
    }
    if cfg.arch == "rnn":
        coefs["distill_coef"] = ramp(cfg.distill_start, cfg.distill_end, cfg.distill_until, progress)
        coefs["teacher_value_coef"] = ramp(cfg.teacher_value_start, cfg.teacher_value_end, cfg.teacher_value_until,
                                           progress)
    return coefs


class PPOLearner:
    def __init__(self, cfg: TrainConfig, model_config: ModelConfig, device: torch.device, teacher=None) -> None:
        self.cfg = cfg
        self.device = device
        self.arch = getattr(model_config, "arch", "mlp")
        self.inputs = RNN_NET_INPUTS if self.arch == "rnn" else NET_INPUTS
        self.teacher = teacher.to(device) if teacher is not None else None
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

    @torch.no_grad()
    def _teacher_prepass(self, data: dict) -> tuple[torch.Tensor, torch.Tensor, torch.Tensor] | None:
        """Row -> teacher position (-1 off teacher rows), teacher log-probs on the learner's
        legal mask, and the teacher's value in return-to-go units, for every teacher row."""
        if self.teacher is None or "t_legal" not in data or not data["teacher"].any():
            return None
        from poker.train.selfplay_rnn import reward_unit

        rows = np.flatnonzero(data["teacher"])
        position = np.full(data["teacher"].shape[0], -1, dtype=np.int64)
        position[rows] = np.arange(rows.size)
        student_legal = torch.as_tensor(data["legal"][rows], device=self.device).bool()
        logp = torch.zeros(rows.size, student_legal.shape[1], device=self.device)
        target = torch.zeros(rows.size, device=self.device)
        unit = reward_unit(self.cfg, self.cfg.teacher_blinds[1])
        invested = torch.as_tensor(data["invested"][rows], device=self.device).float()
        step = self.cfg.minibatch
        for start in range(0, rows.size, step):
            index = slice(start, min(start + step, rows.size))
            inputs = {
                "scalars": torch.as_tensor(data["t_scalars"][index], device=self.device).float(),
                "hand_class": torch.as_tensor(data["t_hand_class"][index], device=self.device).long(),
                "tokens": torch.as_tensor(data["t_tokens"][index], device=self.device).float(),
                "token_mask": torch.as_tensor(data["t_token_mask"][index], device=self.device).bool(),
                "legal": torch.as_tensor(data["t_legal"][index], device=self.device).bool(),
            }
            with self.autocast():
                logits, value = self.teacher(**inputs)
            logits = torch.where(student_legal[index], logits.float(), torch.full_like(logits.float(), -1e9))
            logp[index] = torch.log_softmax(logits, dim=-1)
            target[index] = value.float() * STACK_CHIPS / unit + invested[index]
        return torch.as_tensor(position, device=self.device), logp, target

    def _normalize(self, advantages: np.ndarray, data: dict) -> tuple[np.ndarray, float, float]:
        adv_mean, adv_std = float(advantages.mean()), float(advantages.std() + 1e-8)
        if not (self.cfg.street_adv_norm and "street" in data):
            return (advantages - adv_mean) / adv_std, adv_mean, adv_std
        out = np.zeros_like(advantages)
        for street in np.unique(data["street"]):
            mask = data["street"] == street
            part = advantages[mask]
            out[mask] = (part - part.mean()) / (part.std() + 1e-8)
        return out, adv_mean, adv_std

    def update(self, data: dict, progress: float) -> dict:
        started = time.time()
        coefs = schedule(self.cfg, progress)
        for group in self.optimizer.param_groups:
            group["lr"] = coefs["lr"]
        total = data["action"].shape[0]
        resident = resident_inputs(data, self.device, self.inputs)
        values, magnet_logp = self._prepass(resident)
        lam = self.cfg.gae_lambda
        if "cut" in data and self.cfg.street_lambda >= 0:
            lam = np.where(data["cut"], self.cfg.street_lambda, self.cfg.gae_lambda)
        advantages, returns = gae(values, data["reward"], data["last"], lam)
        normalized, adv_mean, adv_std = self._normalize(advantages, data)
        norm_adv = torch.as_tensor(normalized, device=self.device)
        returns_t = torch.as_tensor(returns, device=self.device)
        actions_t = torch.as_tensor(data["action"].astype(np.int64), device=self.device)
        old_logp_t = torch.as_tensor(data["logp"], device=self.device)
        taught = self._teacher_prepass(data)
        sums = {key: 0.0 for key in ("policy_loss", "value_loss", "entropy", "magnet_kl", "approx_kl", "clip_frac", "grad_norm")}
        if self.arch == "rnn":
            sums.update(distill_kl=0.0, teacher_value_loss=0.0)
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
                if taught is not None:
                    where = taught[0][index_t]
                    hit = where >= 0
                    if bool(hit.any()):
                        rows = where[hit]
                        teacher_logp = taught[1][rows]
                        distill_kl = torch.where(
                            legal[hit], teacher_logp.exp() * (teacher_logp - log_probs[hit]), torch.zeros_like(teacher_logp)
                        ).sum(dim=1).mean()
                        teacher_value_loss = F.huber_loss(value.float()[hit], taught[2][rows], delta=self.cfg.huber_delta)
                        loss = loss + coefs["distill_coef"] * distill_kl + coefs["teacher_value_coef"] * teacher_value_loss
                        sums["distill_kl"] += distill_kl.item()
                        sums["teacher_value_loss"] += teacher_value_loss.item()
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
RNN_NET_INPUTS = ("scalars", "hand_class", "street", "tokens", "token_mask", "legal")
STACK_CHIPS = 10000.0  # the v1 teacher's value unit (terminal chips / STACK)


def resident_inputs(data: dict, device: torch.device, keys: tuple = NET_INPUTS) -> dict:
    """The whole batch on the learner device; float16 features stay float16 until a minibatch is taken."""
    return {key: torch.as_tensor(data[key]).to(device) for key in keys}


def _take(resident: dict, index: torch.Tensor | slice) -> dict:
    out = {
        "scalars": resident["scalars"][index].float(),
        "hand_class": resident["hand_class"][index].long(),
        "tokens": resident["tokens"][index].float(),
        "token_mask": resident["token_mask"][index].bool(),
        "legal": resident["legal"][index].bool(),
    }
    if "street" in resident:
        out["street"] = resident["street"][index].long()
    return out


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
    if learner.arch == "rnn":
        resident["street"] = torch.randint(0, 4, (rows,), device=device)
    magnet_logp = torch.zeros(rows, num_actions, device=device)
    if learner.teacher is not None:
        from poker.train.features import MAX_TOKENS, SCALAR_DIM, TOKEN_DIM

        count = min(learner.cfg.minibatch, rows)
        with torch.no_grad(), learner.autocast():
            learner.teacher(
                scalars=torch.rand(count, SCALAR_DIM, device=device),
                hand_class=torch.randint(0, 169, (count,), device=device),
                tokens=torch.rand(count, MAX_TOKENS, TOKEN_DIM, device=device),
                token_mask=torch.ones(count, MAX_TOKENS, dtype=torch.bool, device=device),
                legal=torch.ones(count, num_actions, dtype=torch.bool, device=device),
            )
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
