"""Factored actor-critic. One MLP trunk, independent categorical heads.

Policy gradient is PPO on
  log π = log π(move) + log π(aim) + log π(fire) + log π(util)
with illegal actions masked. A loadout head is sampled once per match for
the six unlocked networks. Value head is the critic.
"""

from __future__ import annotations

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


class DecisionNet(nn.Module):
    def __init__(self, in_dim: int, hidden: int = HIDDEN):
        super().__init__()
        self.in_dim = in_dim
        self.hidden = hidden
        self.fc1 = nn.Linear(in_dim, hidden)
        self.fc2 = nn.Linear(hidden, hidden)
        self.move = nn.Linear(hidden, N_MOVE)
        self.aim = nn.Linear(hidden, N_AIM)
        self.fire = nn.Linear(hidden, N_FIRE)
        self.util = nn.Linear(hidden, N_UTIL)
        self.loadout = nn.Linear(hidden, N_LOADOUT)
        self.value = nn.Linear(hidden, 1)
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
    blobs["hidden"] = net.hidden
    return blobs


def load_state(blobs: dict, device: str = "cpu") -> DecisionNet:
    net = DecisionNet(int(blobs["in_dim"]), int(blobs["hidden"]))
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
