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

from tank.v8.constants import (
    HIDDEN,
    N_AIM,
    N_BOMB,
    N_CAST,
    N_FIRE,
    N_LOADOUT,
    N_MOVE,
    N_UTIL,
    V89_ABILITY_HIDDEN,
    V89_MOVE_HIDDEN,
    V89_SHOOT_HIDDEN,
    V811_ABILITY_HIDDEN,
    V811_ENC_HIDDEN,
    V811_MOVE_HIDDEN,
    V811_SHOOT_HIDDEN,
)

POLICY_HEADS = ("move", "aim", "fire", "util", "loadout")
SPLIT_POLICY = ("move", "aim", "fire", "bomb", "cast", "loadout")
# Two extra inputs on the v8.9 move and shoot trunks: the ability gate, then the raw logit.
GATE_DIM = 2
# v8.11 move and shoot read one extra number after the shared encoder: ability-on.
ABILITY_ON_DIM = 1
# Small policy-logit weights start every head near uniform (PPO practice).
POLICY_HEAD_STD = 0.01
# Small too: at sqrt(1/fan_in) the untrained critic is ~13 return points of noise
# per state (after --value-scale 50), and GAE passes that into every advantage.
VALUE_HEAD_STD = 0.01


def init_std(name: str, fan_in: int) -> float:
    """Std of the Gaussian each weight matrix is drawn from. Biases start at 0.

    fc1 / fc2 feed a ReLU: Kaiming (He) normal, sqrt(2 / fan_in).
    Policy heads: POLICY_HEAD_STD. Value head: VALUE_HEAD_STD.
    A v8.9 trunk uses the same rule on ``move_fc1`` / ``value_move`` / ``cast``.
    """
    base = name.rsplit(".", 1)[-1]
    if base in ("fc1", "fc2") or base.endswith("_fc1") or base.endswith("_fc2"):
        return math.sqrt(2.0 / fan_in)
    if base in POLICY_HEADS or base in SPLIT_POLICY:
        return POLICY_HEAD_STD
    if base == "value" or base.startswith("value"):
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


def _trunk_params(in_dim: int, hidden, heads: int) -> int:
    h1, h2 = trunk_widths(hidden)
    return h1 * (in_dim + 1) + h2 * (h1 + 1) + heads * (h2 + 1)


def split_param_counts(in_dim: int = 348) -> dict[str, int]:
    """Parameters in each v8.9 trunk. The two gate inputs sit on move and shoot only.

    Ability is cast (2) + loadout (4) + value. Move is the 5-way head + value.
    Shoot is aim (8) + fire (2) + bomb (2) + value. Widths are
    ``V89_*_HIDDEN`` and land near 60% / 30% / 10% of the old 64,151.
    """
    move = _trunk_params(in_dim + GATE_DIM, V89_MOVE_HIDDEN, N_MOVE + 1)
    shoot = _trunk_params(in_dim + GATE_DIM, V89_SHOOT_HIDDEN, N_AIM + N_FIRE + N_BOMB + 1)
    ability = _trunk_params(in_dim, V89_ABILITY_HIDDEN, N_CAST + N_LOADOUT + 1)
    return {"move": move, "shoot": shoot, "ability": ability, "total": move + shoot + ability}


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


class SplitNet(nn.Module):
    """Three trunks. Ability runs first; its gate and raw logit feed move and shoot.

    The shared map is the 348-vector from ``encode_obs``. Move and shoot then
    read two more numbers: index 348 is the gate (1 when the skill is ready
    and the cast probability is above 0.5, else 0) and index 349 is the raw
    cast logit (cast minus none). Both are detached, so a move or shoot
    update does not step the ability trunk. Each trunk has its own value head.
    Action spaces stay independent: cast does not mask bomb, and bomb does
    not mask cast.
    """

    def __init__(self, in_dim: int = 348):
        super().__init__()
        self.in_dim = int(in_dim)
        self.arch = "v89"
        self.move_h = trunk_widths(V89_MOVE_HIDDEN)
        self.shoot_h = trunk_widths(V89_SHOOT_HIDDEN)
        self.ability_h = trunk_widths(V89_ABILITY_HIDDEN)
        ah1, ah2 = self.ability_h
        mh1, mh2 = self.move_h
        sh1, sh2 = self.shoot_h
        self.ability_fc1 = nn.Linear(self.in_dim, ah1)
        self.ability_fc2 = nn.Linear(ah1, ah2)
        self.cast = nn.Linear(ah2, N_CAST)
        self.loadout = nn.Linear(ah2, N_LOADOUT)
        self.value_ability = nn.Linear(ah2, 1)
        body = self.in_dim + GATE_DIM
        self.move_fc1 = nn.Linear(body, mh1)
        self.move_fc2 = nn.Linear(mh1, mh2)
        self.move = nn.Linear(mh2, N_MOVE)
        self.value_move = nn.Linear(mh2, 1)
        self.shoot_fc1 = nn.Linear(body, sh1)
        self.shoot_fc2 = nn.Linear(sh1, sh2)
        self.aim = nn.Linear(sh2, N_AIM)
        self.fire = nn.Linear(sh2, N_FIRE)
        self.bomb = nn.Linear(sh2, N_BOMB)
        self.value_shoot = nn.Linear(sh2, 1)
        self.reset_parameters()

    def reset_parameters(self) -> None:
        """Gaussian N(0, init_std²) on every weight matrix, zero biases."""
        names = (
            "ability_fc1",
            "ability_fc2",
            "cast",
            "loadout",
            "value_ability",
            "move_fc1",
            "move_fc2",
            "move",
            "value_move",
            "shoot_fc1",
            "shoot_fc2",
            "aim",
            "fire",
            "bomb",
            "value_shoot",
        )
        with torch.no_grad():
            for name in names:
                layer = getattr(self, name)
                layer.weight.normal_(0.0, init_std(name, layer.in_features))
                layer.bias.zero_()

    def ability_forward(self, x: torch.Tensor, skill_ready: torch.Tensor | None):
        """Cast logits, ability value, and the detached gate pair.

        ``skill_ready`` is 1 when ``skillCd`` is 0. Missing means ready, which
        is what the parity probe uses when it only has the 348-vector.
        """
        h = torch.relu(self.ability_fc2(torch.relu(self.ability_fc1(x))))
        cast = self.cast(h)
        raw = cast[:, 1] - cast[:, 0]
        if skill_ready is None:
            ready = torch.ones(x.shape[0], dtype=x.dtype, device=x.device)
        else:
            ready = skill_ready.reshape(-1).to(dtype=x.dtype, device=x.device)
        gate = ((ready > 0.5) & (torch.sigmoid(raw) > 0.5)).to(dtype=x.dtype)
        extra = torch.stack((gate, raw), dim=-1).detach()
        return h, cast, extra

    def forward(self, x: torch.Tensor, skill_ready: torch.Tensor | None = None, extra: torch.Tensor | None = None) -> dict[str, torch.Tensor]:
        """Full step. Pass ``extra`` (gate, raw) to replay a stored gate in PPO.

        When ``extra`` is set the ability trunk still runs, so the cast log-prob
        matches the current ability weights, but move and shoot see the gate
        from the decision, not a gate recomputed after an ability update.
        """
        h_a, cast, live = self.ability_forward(x, skill_ready)
        used = live if extra is None else extra.detach()
        body = torch.cat((x, used), dim=-1)
        h_m = torch.relu(self.move_fc2(torch.relu(self.move_fc1(body))))
        h_s = torch.relu(self.shoot_fc2(torch.relu(self.shoot_fc1(body))))
        return {
            "move": self.move(h_m),
            "aim": self.aim(h_s),
            "fire": self.fire(h_s),
            "bomb": self.bomb(h_s),
            "cast": cast,
            "loadout": self.loadout(h_a),
            "value_move": self.value_move(h_m).squeeze(-1),
            "value_shoot": self.value_shoot(h_s).squeeze(-1),
            "value_ability": self.value_ability(h_a).squeeze(-1),
            "gate": used[:, 0],
            "raw_logit": used[:, 1],
        }


def parallel_param_counts(in_dim: int = 348) -> dict[str, int]:
    """Parameters in the v8.11 shared encoder and the three trunks.

    The encoder reads the 348-vector once. Ability reads that encoding.
    Move and shoot read it plus the ability-on bit. The encoder is counted
    on its own so a trunk update is not mistaken for a second copy of the map.
    """
    eh1, eh2 = trunk_widths(V811_ENC_HIDDEN)
    enc = eh1 * (in_dim + 1) + eh2 * (eh1 + 1)
    move = _trunk_params(eh2 + ABILITY_ON_DIM, V811_MOVE_HIDDEN, N_MOVE + 1)
    shoot = _trunk_params(eh2 + ABILITY_ON_DIM, V811_SHOOT_HIDDEN, N_AIM + N_FIRE + N_BOMB + 1)
    ability = _trunk_params(eh2, V811_ABILITY_HIDDEN, N_CAST + N_LOADOUT + 1)
    return {
        "encoder": enc,
        "move": move,
        "shoot": shoot,
        "ability": ability,
        "total": enc + move + shoot + ability,
    }


class ParallelNet(nn.Module):
    """Shared encoder and three parallel trunks. Map features are not sequential.

    The encoder reads the 348-vector. Ability, move, and shoot all read that
    encoding in the same forward. Move and shoot also read ability-on
    (1 while any timed effect is up, else 0). They do not read the cast
    logit. The ability trunk is not executed on rows whose skill is on
    cooldown, so those rows cannot sample a logit from this forward or from
    a previous one. Each trunk has its own value head.
    """

    def __init__(self, in_dim: int = 348):
        super().__init__()
        self.in_dim = int(in_dim)
        self.arch = "v811"
        self.enc_h = trunk_widths(V811_ENC_HIDDEN)
        self.move_h = trunk_widths(V811_MOVE_HIDDEN)
        self.shoot_h = trunk_widths(V811_SHOOT_HIDDEN)
        self.ability_h = trunk_widths(V811_ABILITY_HIDDEN)
        eh1, eh2 = self.enc_h
        ah1, ah2 = self.ability_h
        mh1, mh2 = self.move_h
        sh1, sh2 = self.shoot_h
        self.enc_fc1 = nn.Linear(self.in_dim, eh1)
        self.enc_fc2 = nn.Linear(eh1, eh2)
        self.ability_fc1 = nn.Linear(eh2, ah1)
        self.ability_fc2 = nn.Linear(ah1, ah2)
        self.cast = nn.Linear(ah2, N_CAST)
        self.loadout = nn.Linear(ah2, N_LOADOUT)
        self.value_ability = nn.Linear(ah2, 1)
        body = eh2 + ABILITY_ON_DIM
        self.move_fc1 = nn.Linear(body, mh1)
        self.move_fc2 = nn.Linear(mh1, mh2)
        self.move = nn.Linear(mh2, N_MOVE)
        self.value_move = nn.Linear(mh2, 1)
        self.shoot_fc1 = nn.Linear(body, sh1)
        self.shoot_fc2 = nn.Linear(sh1, sh2)
        self.aim = nn.Linear(sh2, N_AIM)
        self.fire = nn.Linear(sh2, N_FIRE)
        self.bomb = nn.Linear(sh2, N_BOMB)
        self.value_shoot = nn.Linear(sh2, 1)
        self.reset_parameters()

    def reset_parameters(self) -> None:
        names = (
            "enc_fc1",
            "enc_fc2",
            "ability_fc1",
            "ability_fc2",
            "cast",
            "loadout",
            "value_ability",
            "move_fc1",
            "move_fc2",
            "move",
            "value_move",
            "shoot_fc1",
            "shoot_fc2",
            "aim",
            "fire",
            "bomb",
            "value_shoot",
        )
        with torch.no_grad():
            for name in names:
                layer = getattr(self, name)
                layer.weight.normal_(0.0, init_std(name, layer.in_features))
                layer.bias.zero_()

    def encode(self, x: torch.Tensor) -> torch.Tensor:
        return torch.relu(self.enc_fc2(torch.relu(self.enc_fc1(x))))

    def _ability(self, h: torch.Tensor, live: torch.Tensor | None):
        """Cast, loadout, and value. ``live`` None runs every row.

        A row that is not live gets zeros and does not enter the ability
        trunk. There is no stored logit to sample later.
        """
        n = h.shape[0]
        if live is not None and not bool(live.any().item()):
            return h.new_zeros(n, N_CAST), h.new_zeros(n, N_LOADOUT), h.new_zeros(n)
        if live is None:
            ha = torch.relu(self.ability_fc2(torch.relu(self.ability_fc1(h))))
            return self.cast(ha), self.loadout(ha), self.value_ability(ha).squeeze(-1)
        idx = live.nonzero(as_tuple=False).flatten()
        ha = torch.relu(self.ability_fc2(torch.relu(self.ability_fc1(h.index_select(0, idx)))))
        cast = h.new_zeros(n, N_CAST).index_copy(0, idx, self.cast(ha))
        loadout = h.new_zeros(n, N_LOADOUT).index_copy(0, idx, self.loadout(ha))
        value = h.new_zeros(n).index_copy(0, idx, self.value_ability(ha).squeeze(-1))
        return cast, loadout, value

    def forward(
        self,
        x: torch.Tensor,
        skill_ready: torch.Tensor | None = None,
        ability_on: torch.Tensor | None = None,
    ) -> dict[str, torch.Tensor]:
        """Parallel step. ``skill_ready`` 0 skips the ability trunk on that row.

        Missing ``skill_ready`` means ready (the parity probe passes only the
        348-vector). Missing ``ability_on`` is 0. Move and shoot always run.
        """
        h = self.encode(x)
        n = x.shape[0]
        if ability_on is None:
            on = x.new_zeros(n, 1)
        else:
            on = ability_on.reshape(-1, 1).to(dtype=x.dtype, device=x.device)
        body = torch.cat((h, on), dim=-1)
        h_m = torch.relu(self.move_fc2(torch.relu(self.move_fc1(body))))
        h_s = torch.relu(self.shoot_fc2(torch.relu(self.shoot_fc1(body))))
        if skill_ready is None:
            live = None
        else:
            live = skill_ready.reshape(-1).to(device=x.device) > 0.5
        cast, loadout, value_a = self._ability(h, live)
        return {
            "move": self.move(h_m),
            "aim": self.aim(h_s),
            "fire": self.fire(h_s),
            "bomb": self.bomb(h_s),
            "cast": cast,
            "loadout": loadout,
            "value_move": self.value_move(h_m).squeeze(-1),
            "value_shoot": self.value_shoot(h_s).squeeze(-1),
            "value_ability": value_a,
            "ability_on": on.squeeze(-1),
        }


def masked_logits(logits: torch.Tensor, mask: torch.Tensor) -> torch.Tensor:
    """mask is 1 for legal actions."""
    neg = torch.full_like(logits, -1.0e9)
    return torch.where(mask > 0.5, logits, neg)


def head_logp(logits: torch.Tensor, mask: torch.Tensor, action: torch.Tensor) -> tuple[torch.Tensor, torch.Tensor]:
    dist = torch.distributions.Categorical(logits=masked_logits(logits, mask))
    return dist.log_prob(action), dist.entropy()


def export_state(net: DecisionNet | SplitNet | ParallelNet) -> dict:
    """JSON-ready float lists. Values are the exact float32 parameters."""
    blobs = {}
    for name, tensor in net.state_dict().items():
        blobs[name] = tensor.detach().float().cpu().reshape(-1).tolist()
        blobs[name + "_shape"] = list(tensor.shape)
    blobs["in_dim"] = net.in_dim
    if isinstance(net, ParallelNet):
        blobs["arch"] = "v811"
        blobs["hidden"] = {
            "encoder": list(net.enc_h),
            "move": list(net.move_h),
            "shoot": list(net.shoot_h),
            "ability": list(net.ability_h),
        }
    elif isinstance(net, SplitNet):
        blobs["arch"] = "v89"
        blobs["hidden"] = {
            "move": list(net.move_h),
            "shoot": list(net.shoot_h),
            "ability": list(net.ability_h),
        }
    else:
        blobs["hidden"] = net.hidden if isinstance(net.hidden, int) else list(net.hidden)
    return blobs


def load_state(blobs: dict, device: str = "cpu") -> DecisionNet | SplitNet | ParallelNet:
    if blobs.get("arch") == "v811":
        net = ParallelNet(int(blobs["in_dim"]))
    elif blobs.get("arch") == "v89":
        net = SplitNet(int(blobs["in_dim"]))
    else:
        net = DecisionNet(int(blobs["in_dim"]), blobs["hidden"])
    state = {}
    for name, tensor in net.state_dict().items():
        vals = blobs[name]
        state[name] = torch.tensor(vals, dtype=torch.float32).reshape(tensor.shape)
    net.load_state_dict(state)
    return net.to(device)


def weights_sha256(net: DecisionNet | SplitNet | ParallelNet) -> str:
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
