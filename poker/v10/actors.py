"""Learnable continuous actors and frozen opponents (v8, discrete v1, H1-v7, best3, escalators).

The learnable policy is the GRU trunk: 4-way class plus a latent raise size.
Hidden state is per hand and is passed in by the table loop; this module
does not keep it on the actor. Illegal classes are probability 0. A sampled
raise is mapped with the same z→chips function the exporter uses, which
clamps into [minRaiseTo, maxRaiseTo - 1].

Frozen MAIN v8 snapshots are the old ReLU MLP (`ContinuousMLP`). A GRU
best3 snapshot stays recurrent and carries h the same way a learnable net
does.

Frozen continuous opponents play greedy (argmax, z = μ), which is how the
MAIN v8 tip acts. The discrete TEST v1 net stays a 6-way head and is only an
opponent: its 0.5 / 1 / 2 pot buckets are converted to a legal street total.
It is never a resume source for a learnable net.
"""
import json

import numpy as np
import torch

import bootstrap  # noqa: F401
import h1v7
from gae import legal_behavior_probs
from model import ContinuousMLP, PokerNet, masked_logits
from poker import ALLIN, CHECK_CALL, FOLD, RAISE
from sizing import EXPLORE_STD, behavior_size_log_prob, latent_to_chips, pot_fraction, split_size


DISC_FOLD, DISC_CC, DISC_R05, DISC_R1, DISC_R2, DISC_ALLIN = 0, 1, 2, 3, 4, 5
DISC_FRACS = ((DISC_R05, 0.5), (DISC_R1, 1.0), (DISC_R2, 2.0))


class DiscreteNet(torch.nn.Module):
    """6-way discrete head from the pre-continuous trainer. Opponent only."""

    def __init__(self, d_in, hidden, n_act=6):
        super().__init__()
        self.fc1 = torch.nn.Linear(d_in, hidden)
        self.fc2 = torch.nn.Linear(hidden, hidden)
        self.pi = torch.nn.Linear(hidden, n_act)
        self.v = torch.nn.Linear(hidden, 1)

    def forward(self, x):
        h = torch.relu(self.fc2(torch.relu(self.fc1(x))))
        return self.pi(h)


def discrete_mask_and_targets(view):
    """Same bucket rule as the discrete trainer's play_hand.

    t = int(curbet + frac * (pot + toCall)), then max(t, minRaiseTo), and the
    bucket is legal only when that total is strictly below all-in and unique.
    curbet is me.bet + toCall when a sized raise exists (the call does not
    ship the stack, which is what canRaise means).
    """
    mask = [False] * 6
    to_call = int(view["toCall"])
    stack = int(view["me"]["stack"])
    mask[DISC_CC] = True
    mask[DISC_FOLD] = to_call > 0
    mask[DISC_ALLIN] = stack > 0 or ("allin" in (view.get("legal") or []))
    targets = {}
    if view.get("canRaise"):
        seen = set()
        cur = int(view["me"]["bet"]) + to_call
        pot = int(view["pot"])
        min_to = int(view["minRaiseTo"])
        max_to = int(view["maxRaiseTo"])
        for a, frac in DISC_FRACS:
            t = int(cur + frac * (pot + to_call))
            if t < min_to:
                t = min_to
            if t < max_to and t not in seen:
                seen.add(t)
                mask[a] = True
                targets[a] = t
    return mask, targets


def action_to_engine(view, mask, act):
    """Platform {type,to} → (class, raise_to) or None when the mask forbids it."""
    if not isinstance(act, dict):
        return None
    t = act.get("type")
    legal = view.get("legal") or []
    if t == "fold":
        if mask[FOLD] and "fold" in legal:
            return (FOLD, None)
    elif t == "check":
        if mask[CHECK_CALL] and "check" in legal and (view.get("toCall") or 0) == 0:
            return (CHECK_CALL, None)
    elif t == "call":
        if mask[CHECK_CALL] and "call" in legal:
            return (CHECK_CALL, None)
    elif t == "allin":
        if mask[ALLIN] and ("allin" in legal or int(view["me"].get("stack") or 0) > 0):
            return (ALLIN, None)
    elif t in ("raise", "bet"):
        if mask[RAISE] and t in legal:
            to = act.get("to")
            if isinstance(to, bool) or not isinstance(to, (int, float)):
                return None
            to = int(to)
            lo = int(view["minRaiseTo"])
            hi = int(view["maxRaiseTo"]) - 1
            if lo <= to <= hi:
                return (RAISE, to)
    return None


def _raise_to_or_none(cls, z, view, mask):
    if cls != RAISE:
        if not mask[cls]:
            return None
        return None
    if not mask[RAISE]:
        return None
    to = latent_to_chips(z, view)
    lo = int(view["minRaiseTo"])
    hi = int(view["maxRaiseTo"]) - 1
    if to < lo or to > hi:
        return None
    return to


def _stack_hidden(net, h, batch):
    """[B, H] float32 on CPU. None rows are the hand reset (zeros)."""
    rows = []
    items = h if h is not None else [None] * batch
    if len(items) != batch:
        raise RuntimeError(f"hidden batch {len(items)} != decisions {batch}")
    for item in items:
        if item is None:
            rows.append(torch.zeros(net.hidden))
        else:
            rows.append(item.detach().float().cpu().view(-1))
    return torch.stack(rows, 0)


def act_continuous(net, feats, masks, views, temp, eps, greedy, collect_logp, h=None):
    """One batched continuous forward. Returns a list of decision dicts.

    A decision the mask cannot legally send has 'illegal': True. The table
    loop aborts on that. collect_logp stores the behavior log-prob of the
    sampled (class, z), which PPO uses as log π_old.

    Recurrent nets consume `h` (one vector per row, or None for a new hand)
    and return the next h on the decision. MLP opponents ignore h.
    """
    x = torch.from_numpy(np.stack(feats))
    m = torch.tensor(np.asarray(masks, dtype=bool))
    recurrent = bool(getattr(net, "recurrent", False))
    h_tensor = _stack_hidden(net, h, len(feats)) if recurrent else None
    with torch.no_grad():
        if recurrent:
            logits, size, value, h_out = net(x, h_tensor)
        else:
            logits, size, value = net(x)
            h_out = None
        mu, std = split_size(size)
        probs = legal_behavior_probs(logits, m, float(temp), float(eps))
        if float(probs[~m].abs().sum()) != 0.0:
            raise RuntimeError("illegal class probability was not exactly zero")
        if greedy:
            cls = masked_logits(logits, m).argmax(-1)
            z = mu
        else:
            cls = torch.multinomial(probs, 1).squeeze(-1)
            explore = torch.rand(cls.shape[0]) < float(eps)
            z_exp = torch.randn(cls.shape[0]) * EXPLORE_STD
            z_gau = mu + std * float(temp) * torch.randn(cls.shape[0])
            z = torch.where(explore, z_exp, z_gau)
        if collect_logp:
            logp_c = torch.log(probs.gather(1, cls.unsqueeze(1)).squeeze(1).clamp_min(1e-8))
            logp_z = behavior_size_log_prob(z, mu, std * float(temp), float(eps))
            logp = logp_c + (cls == RAISE).to(dtype=logp_c.dtype) * logp_z
        else:
            logp = torch.zeros(cls.shape[0])
    out = []
    for j, view in enumerate(views):
        ai = int(cls[j])
        zj = float(z[j])
        to = _raise_to_or_none(ai, zj, view, masks[j])
        illegal = (ai == RAISE and to is None) or (ai != RAISE and not masks[j][ai])
        rec = {
            "cls": ai,
            "to": to,
            "z": zj if ai == RAISE else 0.0,
            "logp": float(logp[j]),
            "value": float(value[j]),
            "illegal": illegal,
            "pot_frac": pot_fraction(to, view) if (ai == RAISE and to is not None) else None,
        }
        if h_out is not None:
            rec["h"] = h_out[j].detach().cpu()
        out.append(rec)
    return out


class LearnableActor:
    def __init__(self, net):
        self.net = net
        self.net.eval()

    def sync_from(self, device_net):
        self.net.load_state_dict({k: v.detach().cpu() for k, v in device_net.state_dict().items()})

    def act(self, feats, masks, views, temp, eps, greedy, collect_logp, h=None):
        return act_continuous(
            self.net, feats, masks, views, temp, eps, greedy, collect_logp and not greedy, h,
        )


class FrozenContinuousActor:
    """Greedy continuous snapshot. Ignores exploration — this is a tipped net or a best3 copy."""

    def __init__(self, net, name):
        self.net = net
        self.net.eval()
        self.name = name

    def act(self, feats, masks, views, temp, eps, greedy, collect_logp, h=None):
        return act_continuous(self.net, feats, masks, views, 1.0, 0.0, True, False, h)


class FrozenDiscreteActor:
    def __init__(self, net, name):
        self.net = net
        self.net.eval()
        self.name = name

    def act(self, feats, masks, views, temp, eps, greedy, collect_logp, h=None):
        x = torch.from_numpy(np.stack(feats))
        with torch.no_grad():
            logits = self.net(x)
        out = []
        for j, view in enumerate(views):
            dmask, targets = discrete_mask_and_targets(view)
            row = logits[j].clone()
            row = row.masked_fill(~torch.tensor(dmask), -1e9)
            ai = int(row.argmax())
            spec = _discrete_to_engine(ai, targets, masks[j], view)
            out.append(spec)
        return out


def _discrete_to_engine(ai, targets, engine_mask, view):
    if ai == DISC_FOLD and engine_mask[FOLD]:
        return _plain(FOLD)
    if ai == DISC_CC and engine_mask[CHECK_CALL]:
        return _plain(CHECK_CALL)
    if ai == DISC_ALLIN and engine_mask[ALLIN]:
        return _plain(ALLIN)
    if ai in targets and engine_mask[RAISE]:
        to = int(targets[ai])
        lo = int(view["minRaiseTo"])
        hi = int(view["maxRaiseTo"]) - 1
        if lo <= to <= hi:
            return {
                "cls": RAISE, "to": to, "z": 0.0, "logp": 0.0, "value": 0.0,
                "illegal": False, "pot_frac": pot_fraction(to, view),
            }
    return {
        "cls": CHECK_CALL if engine_mask[CHECK_CALL] else FOLD,
        "to": None, "z": 0.0, "logp": 0.0, "value": 0.0,
        "illegal": True, "pot_frac": None,
    }


def _plain(cls):
    return {
        "cls": cls, "to": None, "z": 0.0, "logp": 0.0, "value": 0.0,
        "illegal": False, "pot_frac": None,
    }


class RuleActor:
    """Deterministic chart. `act_fn` defaults to H1-v7; escalators pass their own."""

    def __init__(self, name="h1v7", act_fn=None):
        self.name = name
        self.act_fn = act_fn or h1v7.act

    def act(self, feats, masks, views, temp, eps, greedy, collect_logp, h=None):
        out = []
        for view, mask in zip(views, masks):
            js = self.act_fn(view)
            mapped = action_to_engine(view, mask, js)
            if mapped is None:
                out.append({
                    "cls": CHECK_CALL if mask[CHECK_CALL] else FOLD,
                    "to": None, "z": 0.0, "logp": 0.0, "value": 0.0,
                    "illegal": True, "pot_frac": None,
                })
                continue
            cls, to = mapped
            out.append({
                "cls": cls,
                "to": to,
                "z": 0.0,
                "logp": 0.0,
                "value": 0.0,
                "illegal": False,
                "pot_frac": pot_fraction(to, view) if cls == RAISE else None,
            })
        return out


def _gru_shapes(sd):
    w = sd["gru.weight_ih_l0"]
    hidden = int(w.shape[0] // 3)
    d_in = int(w.shape[1])
    return d_in, hidden


def load_continuous(path):
    path = str(path)
    if path.endswith(".js"):
        net = net_from_js(path)
        trunk = "gru" if getattr(net, "recurrent", False) else "mlp"
        return net, {"arch": "continuous-js", "source": path, "rounded": True, "trunk": trunk}
    ck = torch.load(path, map_location="cpu", weights_only=False)
    sd = ck["state_dict"] if isinstance(ck, dict) and "state_dict" in ck else ck
    if "size.weight" not in sd or tuple(sd["pi.weight"].shape)[0] != 4:
        raise ValueError(f"{path} is not a continuous 4-way net (refusing a discrete head)")
    if "gru.weight_ih_l0" in sd:
        d_in, hidden = _gru_shapes(sd)
        if isinstance(ck, dict):
            d_in = int(ck.get("d_in", d_in))
            hidden = int(ck.get("hidden", hidden))
        net = PokerNet(d_in, hidden)
    elif "fc1.weight" in sd:
        d_in = int(ck.get("d_in", sd["fc1.weight"].shape[1])) if isinstance(ck, dict) else int(sd["fc1.weight"].shape[1])
        hidden = int(ck.get("hidden", sd["fc1.weight"].shape[0])) if isinstance(ck, dict) else int(sd["fc1.weight"].shape[0])
        net = ContinuousMLP(d_in, hidden)
    else:
        raise ValueError(f"{path} is neither a GRU trunk nor a continuous MLP")
    net.load_state_dict(sd)
    net.eval()
    return net, ck if isinstance(ck, dict) else {"state_dict": sd}


def load_discrete(path):
    ck = torch.load(path, map_location="cpu", weights_only=False)
    sd = ck["state_dict"]
    if "size.weight" in sd or tuple(sd["pi.weight"].shape)[0] != 6:
        raise ValueError(f"{path} is not the 6-way discrete TEST v1 head")
    net = DiscreteNet(int(sd["fc1.weight"].shape[1]), int(sd["fc1.weight"].shape[0]))
    net.load_state_dict(sd)
    net.eval()
    return net, ck


def net_from_js(path):
    """Rebuild a continuous trunk from an AGX export. Value head stays at init.

    Export weights are printed with 6 significant digits, so this copy is not
    bit-identical to the .pt. Prefer the checkpoint when both exist.
    """
    text = open(path, encoding="utf-8").read()
    i = text.index("const W = ")
    j = text.index(";", i)
    W = json.loads(text[i + len("const W = "):j])
    hidden = int(W["h"])
    with torch.no_grad():
        if "w_ih" in W:
            d_in = len(W["w_ih"]) // (3 * hidden)
            net = PokerNet(d_in, hidden)
            net.gru.weight_ih_l0.copy_(torch.tensor(W["w_ih"], dtype=torch.float32).reshape(3 * hidden, d_in))
            net.gru.weight_hh_l0.copy_(torch.tensor(W["w_hh"], dtype=torch.float32).reshape(3 * hidden, hidden))
            net.gru.bias_ih_l0.copy_(torch.tensor(W["b_ih"], dtype=torch.float32))
            net.gru.bias_hh_l0.copy_(torch.tensor(W["b_hh"], dtype=torch.float32))
            net.proj.weight.copy_(torch.tensor(W["w_proj"], dtype=torch.float32).reshape(hidden, hidden))
            net.proj.bias.copy_(torch.tensor(W["b_proj"], dtype=torch.float32))
            net.pi.weight.copy_(torch.tensor(W["wp"], dtype=torch.float32).reshape(4, hidden))
            net.pi.bias.copy_(torch.tensor(W["bp"], dtype=torch.float32))
            net.size.weight.copy_(torch.tensor(W["ws"], dtype=torch.float32).reshape(2, hidden))
            net.size.bias.copy_(torch.tensor(W["bs"], dtype=torch.float32))
        else:
            d_in = len(W["w1"]) // hidden
            net = ContinuousMLP(d_in, hidden)
            net.fc1.weight.copy_(torch.tensor(W["w1"], dtype=torch.float32).reshape(hidden, d_in))
            net.fc1.bias.copy_(torch.tensor(W["b1"], dtype=torch.float32))
            net.fc2.weight.copy_(torch.tensor(W["w2"], dtype=torch.float32).reshape(hidden, hidden))
            net.fc2.bias.copy_(torch.tensor(W["b2"], dtype=torch.float32))
            net.pi.weight.copy_(torch.tensor(W["wp"], dtype=torch.float32).reshape(4, hidden))
            net.pi.bias.copy_(torch.tensor(W["bp"], dtype=torch.float32))
            net.size.weight.copy_(torch.tensor(W["ws"], dtype=torch.float32).reshape(2, hidden))
            net.size.bias.copy_(torch.tensor(W["bs"], dtype=torch.float32))
    net.eval()
    return net


class Population:
    def __init__(self):
        self.actors = {}

    def put(self, kind, ident, actor):
        self.actors[(kind, ident)] = actor

    def act(self, key, feats, masks, views, temp, eps, greedy, collect_logp, h=None):
        return self.actors[key].act(feats, masks, views, temp, eps, greedy, collect_logp, h)
