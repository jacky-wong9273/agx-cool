"""Factored actor-critic. One MLP trunk, in_dim -> fc1 -> fc2, independent categorical heads.

Policy gradient is PPO on
  log π = log π(move) + log π(aim) + log π(fire) + log π(util)
with illegal actions masked. A loadout head is sampled once per match for
the six unlocked networks. Value head is the critic.
"""

from __future__ import annotations

import argparse
import math

import torch
import torch.nn as nn

from tank.v8.constants import HIDDEN, N_AIM, N_FIRE, N_LOADOUT, N_MOVE, N_UTIL

POLICY_HEADS = ("move", "aim", "fire", "util", "loadout")
# Small policy-logit weights start every head near uniform (PPO practice).
POLICY_HEAD_STD = 0.01
# Small too: at sqrt(1/fan_in) the untrained critic is ~13 return points of noise
# per state (after --value-scale 50), and GAE passes that into every advantage.
VALUE_HEAD_STD = 0.01


def init_std(name: str, fan_in: int) -> float:
    """Std of the Gaussian each weight matrix is drawn from. Biases start at 0.

    fc1 / fc2 feed a ReLU: Kaiming (He) normal, sqrt(2 / fan_in).
    Policy heads: POLICY_HEAD_STD. Value head: VALUE_HEAD_STD.
    """
    if name in ("fc1", "fc2"):
        return math.sqrt(2.0 / fan_in)
    if name in POLICY_HEADS:
        return POLICY_HEAD_STD
    if name == "value":
        return VALUE_HEAD_STD
    raise KeyError(name)


def trunk_widths(hidden) -> tuple[int, int]:
    """``(fc1, fc2)`` widths from one width (a square trunk) or a pair."""
    if isinstance(hidden, int):
        return hidden, hidden
    widths = tuple(int(v) for v in hidden)
    if len(widths) == 1:
        return widths[0], widths[0]
    if len(widths) != 2:
        raise ValueError(f"a trunk is one or two widths, got {list(widths)}")
    return widths


def hidden_spec(hidden):
    """One width for a square trunk (as v8.3 stored it), else ``(fc1, fc2)``."""
    h1, h2 = trunk_widths(hidden)
    return h1 if h1 == h2 else (h1, h2)


def hidden_text(hidden) -> str:
    spec = hidden_spec(hidden)
    return str(spec) if isinstance(spec, int) else f"{spec[0]},{spec[1]}"


def parse_hidden(text: str):
    """``--hidden`` value: ``256`` is a square trunk, ``256,128`` is fc1 256 then fc2 128."""
    try:
        widths = [int(part) for part in str(text).split(",")]
        if not 1 <= len(widths) <= 2 or min(widths) < 1:
            raise ValueError
    except ValueError:
        raise argparse.ArgumentTypeError(f"--hidden is one or two widths >= 1, like 256 or 256,128; got {text!r}") from None
    return hidden_spec(widths)


def param_count(in_dim: int, hidden) -> int:
    h1, h2 = trunk_widths(hidden)
    heads = N_MOVE + N_AIM + N_FIRE + N_UTIL + N_LOADOUT + 1
    return h1 * (in_dim + 1) + h2 * (h1 + 1) + heads * (h2 + 1)


class DecisionNet(nn.Module):
    def __init__(self, in_dim: int, hidden=HIDDEN):
        super().__init__()
        h1, h2 = trunk_widths(hidden)
        self.in_dim = in_dim
        self.hidden = hidden_spec(hidden)
        self.fc1 = nn.Linear(in_dim, h1)
        self.fc2 = nn.Linear(h1, h2)
        self.move = nn.Linear(h2, N_MOVE)
        self.aim = nn.Linear(h2, N_AIM)
        self.fire = nn.Linear(h2, N_FIRE)
        self.util = nn.Linear(h2, N_UTIL)
        self.loadout = nn.Linear(h2, N_LOADOUT)
        self.value = nn.Linear(h2, 1)
        self.reset_parameters()

    def reset_parameters(self) -> None:
        """Gaussian N(0, init_std²) for every weight matrix, zero biases. Never all-zero weights."""
        with torch.no_grad():
            for name in ("fc1", "fc2", *POLICY_HEADS, "value"):
                layer = getattr(self, name)
                layer.weight.normal_(0.0, init_std(name, layer.in_features))
                layer.bias.zero_()

    def trunk(self, x: torch.Tensor) -> torch.Tensor:
        return torch.relu(self.fc2(torch.relu(self.fc1(x))))

    def forward(self, x: torch.Tensor) -> dict[str, torch.Tensor]:
        h = self.trunk(x)
        return {
            "move": self.move(h),
            "aim": self.aim(h),
            "fire": self.fire(h),
            "util": self.util(h),
            "loadout": self.loadout(h),
            "value": self.value(h).squeeze(-1),
        }


def masked_logits(logits: torch.Tensor, mask: torch.Tensor) -> torch.Tensor:
    """mask is 1 for legal actions."""
    neg = torch.full_like(logits, -1.0e9)
    return torch.where(mask > 0.5, logits, neg)


def head_logp(logits: torch.Tensor, mask: torch.Tensor, action: torch.Tensor) -> tuple[torch.Tensor, torch.Tensor]:
    dist = torch.distributions.Categorical(logits=masked_logits(logits, mask))
    return dist.log_prob(action), dist.entropy()


def export_state(net: DecisionNet) -> dict:
    """JSON-ready float lists. Values are the exact float32 parameters."""
    blobs = {}
    for name, tensor in net.state_dict().items():
        blobs[name] = tensor.detach().float().cpu().reshape(-1).tolist()
        blobs[name + "_shape"] = list(tensor.shape)
    blobs["in_dim"] = net.in_dim
    blobs["hidden"] = net.hidden if isinstance(net.hidden, int) else list(net.hidden)
    return blobs


def load_state(blobs: dict, device: str = "cpu") -> DecisionNet:
    net = DecisionNet(int(blobs["in_dim"]), blobs["hidden"])
    state = {}
    for name, tensor in net.state_dict().items():
        vals = blobs[name]
        state[name] = torch.tensor(vals, dtype=torch.float32).reshape(tensor.shape)
    net.load_state_dict(state)
    return net.to(device)


def weights_sha256(net: DecisionNet) -> str:
    """sha256 of parameter names plus little-endian float32 bytes, state_dict order."""
    import hashlib
    import struct

    h = hashlib.sha256()
    for name, tensor in net.state_dict().items():
        h.update(name.encode())
        flat = tensor.detach().float().cpu().reshape(-1).tolist()
        for i in range(0, len(flat), 512):
            chunk = flat[i : i + 512]
            h.update(struct.pack("<" + "f" * len(chunk), *chunk))
    return h.hexdigest()
