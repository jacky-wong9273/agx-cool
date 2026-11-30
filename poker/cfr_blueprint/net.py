"""Small MLP. Weight layout is (out, in), the same layout as torch.nn.Linear.

The review VM does not need torch. The farm trainer copies these arrays into
Linear layers and runs AdamW on CUDA. `forward` is the act() math.
"""

from __future__ import annotations

import numpy as np

from poker.cfr_blueprint.locked import ACTIONS, DISTILL_LR, DISTILL_WEIGHT_DECAY, FEAT_DIM, HIDDEN


def init_weights(seed: int) -> dict[str, np.ndarray]:
    rng = np.random.default_rng(seed)
    def layer(out: int, inn: int) -> tuple[np.ndarray, np.ndarray]:
        weight = rng.normal(0.0, 1.0 / np.sqrt(inn), size=(out, inn)).astype(np.float64)
        bias = np.zeros(out, dtype=np.float64)
        return weight, bias

    w1, b1 = layer(HIDDEN, FEAT_DIM)
    w2, b2 = layer(HIDDEN, HIDDEN)
    w3, b3 = layer(len(ACTIONS), HIDDEN)
    return {"w1": w1, "b1": b1, "w2": w2, "b2": b2, "w3": w3, "b3": b3}


def forward(weights: dict[str, np.ndarray], features: np.ndarray) -> np.ndarray:
    """features is (batch, FEAT_DIM) or (FEAT_DIM,). Returns logits."""
    single = features.ndim == 1
    x = features.reshape(1, -1) if single else features
    h1 = np.maximum(0.0, x @ weights["w1"].T + weights["b1"])
    h2 = np.maximum(0.0, h1 @ weights["w2"].T + weights["b2"])
    logits = h2 @ weights["w3"].T + weights["b3"]
    return logits[0] if single else logits


def masked_logits(logits: np.ndarray, names: list[str]) -> np.ndarray:
    allowed = set(names)
    out = np.array(logits, dtype=np.float64, copy=True)
    for index, name in enumerate(ACTIONS):
        if name not in allowed:
            out[index] = -1.0e9
    return out


def greedy_index(logits: np.ndarray, names: list[str]) -> str:
    masked = masked_logits(logits, names)
    best = None
    best_value = -1.0e300
    for name in names:
        value = float(masked[ACTIONS.index(name)])
        if value > best_value:
            best = name
            best_value = value
    if best is None:
        raise RuntimeError("no legal abstract action")
    return best


def numpy_cross_entropy(weights: dict[str, np.ndarray], features: np.ndarray, target: np.ndarray, legal: np.ndarray) -> float:
    """Mean cross-entropy. `legal` is 1 where the abstract action is offered."""
    logits = forward(weights, features)
    masked = np.where(legal > 0, logits, -1.0e9)
    shifted = masked - masked.max(axis=1, keepdims=True)
    exp = np.exp(shifted) * (legal > 0)
    probs = exp / np.maximum(exp.sum(axis=1, keepdims=True), 1e-12)
    picked = np.clip(np.sum(target * probs, axis=1), 1e-12, 1.0)
    return float(-np.mean(np.log(picked)))


def train_numpy(weights: dict[str, np.ndarray], features: np.ndarray, target: np.ndarray, legal: np.ndarray, epochs: int, batch: int, seed: int, lr: float = DISTILL_LR):
    """SGD used by the CPU construction probe. The farm run uses AdamW."""
    owned = {key: value.copy() for key, value in weights.items()}
    rng = np.random.default_rng(seed + 1)
    n = features.shape[0]
    last = None
    for _epoch in range(epochs):
        order = rng.permutation(n)
        total = 0.0
        seen = 0
        for start in range(0, n, batch):
            idx = order[start : start + batch]
            loss, grads = _batch_grads(owned, features[idx], target[idx], legal[idx])
            for key in owned:
                owned[key] = owned[key] - lr * grads[key]
            total += loss * int(idx.shape[0])
            seen += int(idx.shape[0])
        last = total / max(seen, 1)
    return owned, last


def _batch_grads(weights, features, target, legal):
    x = features
    z1 = x @ weights["w1"].T + weights["b1"]
    h1 = np.maximum(0.0, z1)
    z2 = h1 @ weights["w2"].T + weights["b2"]
    h2 = np.maximum(0.0, z2)
    logits = h2 @ weights["w3"].T + weights["b3"]
    masked = np.where(legal > 0, logits, -1.0e9)
    shifted = masked - masked.max(axis=1, keepdims=True)
    exp = np.exp(np.clip(shifted, -80.0, 80.0)) * (legal > 0)
    probs = exp / np.maximum(exp.sum(axis=1, keepdims=True), 1e-12)
    batch = max(x.shape[0], 1)
    dlogits = (probs - target) / batch
    dlogits = dlogits * (legal > 0)
    gw3 = dlogits.T @ h2
    gb3 = dlogits.sum(axis=0)
    dh2 = dlogits @ weights["w3"]
    dz2 = dh2 * (z2 > 0)
    gw2 = dz2.T @ h1
    gb2 = dz2.sum(axis=0)
    dh1 = dz2 @ weights["w2"]
    dz1 = dh1 * (z1 > 0)
    gw1 = dz1.T @ x
    gb1 = dz1.sum(axis=0)
    picked = np.clip(np.sum(target * probs, axis=1), 1e-12, 1.0)
    loss = float(-np.mean(np.log(picked)))
    grads = {"w1": gw1, "b1": gb1, "w2": gw2, "b2": gb2, "w3": gw3, "b3": gb3}
    return loss, grads


def train_torch(weights: dict[str, np.ndarray], features: np.ndarray, target: np.ndarray, legal: np.ndarray, epochs: int, batch: int, seed: int):
    """AdamW on CUDA. Returns the same weight dict layout. Caller already checked CUDA."""
    import torch

    torch.manual_seed(seed)
    device = torch.device("cuda")
    model = torch.nn.Sequential(
        torch.nn.Linear(FEAT_DIM, HIDDEN),
        torch.nn.ReLU(),
        torch.nn.Linear(HIDDEN, HIDDEN),
        torch.nn.ReLU(),
        torch.nn.Linear(HIDDEN, len(ACTIONS)),
    ).to(device)
    with torch.no_grad():
        model[0].weight.copy_(torch.tensor(weights["w1"], device=device))
        model[0].bias.copy_(torch.tensor(weights["b1"], device=device))
        model[2].weight.copy_(torch.tensor(weights["w2"], device=device))
        model[2].bias.copy_(torch.tensor(weights["b2"], device=device))
        model[4].weight.copy_(torch.tensor(weights["w3"], device=device))
        model[4].bias.copy_(torch.tensor(weights["b3"], device=device))
    opt = torch.optim.AdamW(model.parameters(), lr=DISTILL_LR, weight_decay=DISTILL_WEIGHT_DECAY)
    x = torch.tensor(features, dtype=torch.float32, device=device)
    y = torch.tensor(target, dtype=torch.float32, device=device)
    m = torch.tensor(legal, dtype=torch.float32, device=device)
    n = x.shape[0]
    if n == 0:
        raise RuntimeError("distill set is empty")
    model.train()
    last = None
    for _epoch in range(epochs):
        order = torch.randperm(n, device=device)
        total = 0.0
        seen = 0
        for start in range(0, n, batch):
            idx = order[start : start + batch]
            logits = model(x[idx])
            masked = logits.masked_fill(m[idx] <= 0, -1.0e9)
            log_probs = torch.log_softmax(masked, dim=-1)
            loss = -(y[idx] * log_probs).sum(dim=-1).mean()
            opt.zero_grad(set_to_none=True)
            loss.backward()
            opt.step()
            total += float(loss.detach().cpu()) * int(idx.shape[0])
            seen += int(idx.shape[0])
        last = total / max(seen, 1)
    model.eval()
    with torch.no_grad():
        out = {
            "w1": model[0].weight.detach().cpu().numpy().astype(np.float64),
            "b1": model[0].bias.detach().cpu().numpy().astype(np.float64),
            "w2": model[2].weight.detach().cpu().numpy().astype(np.float64),
            "b2": model[2].bias.detach().cpu().numpy().astype(np.float64),
            "w3": model[4].weight.detach().cpu().numpy().astype(np.float64),
            "b3": model[4].bias.detach().cpu().numpy().astype(np.float64),
        }
    return out, last
