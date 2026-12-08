"""Actor (the network evaluated in agent.js) and the training-only critic.

``Actor`` holds exactly the parameters agent.js reads, in the layout of ``spec.json``;
``Actor.blob()`` is the float32 file the JavaScript side loads. Its forward pass repeats
the arithmetic of agent.js on recorded features and options; tests/test_frontend.py checks
that the two give the same log-probabilities.
"""

from __future__ import annotations

import math

import numpy as np
import torch
import torch.nn.functional as Fn
from torch import nn

from . import state as S
from .spec import Layout

NEG = -1e9
# Value head of a fresh critic: small, so that U starts close to the potential Phi.
CRITIC_VALUE_STD = 0.01


def critic_std(fan_in: int) -> float:
    """Std of the Gaussian a fresh critic weight is drawn from (every layer but the value head).

    1 / sqrt(3 * fan_in) is the variance of PyTorch's default uniform initialisation, which
    trained the league critic; ``fan_in`` is in_channels * 9 for a 3x3 convolution.
    """
    return 1.0 / math.sqrt(3.0 * fan_in)


class Actor(nn.Module):
    def __init__(self, spec: dict, seed: int = 0):
        super().__init__()
        self.spec = spec
        self.layout = Layout(spec)
        g = torch.Generator().manual_seed(seed)
        H, D, F, G = spec["hidden"], spec["dense"], spec["optF"], spec["optG"]
        shapes = {"E": (spec["rows"], H), "Wd": (H, D), "b0": (H,), "W1": (H, H), "b1": (H,), "Wh": (G, H), "bh": (G,),
                  "Wt": (G, H), "bt": (G,), "Woh": (G, F), "Wot": (G, F), "wh": (G,), "wt": (G,), "Wu": (2, H), "bu": (2,)}  # fmt: skip
        for name, size in spec["layout"]:
            shape = shapes[name]
            assert math.prod(shape) == size, name
            p = torch.zeros(shape)
            if name == "E":
                p.normal_(0.0, 0.1, generator=g)  # about 100 active rows give unit-scale sums
            elif name in ("Wd", "W1", "Wh", "Wt", "Woh", "Wot"):
                nn.init.orthogonal_(p, gain=math.sqrt(2.0), generator=g)
            elif name in ("wh", "wt"):
                p.normal_(0.0, 0.01, generator=g)  # the first policy is close to uniform over legal options
            elif name == "Wu":
                p.normal_(0.0, 0.01, generator=g)
            elif name == "bu":
                p.fill_(-2.2)  # skill and bomb start at about 10% use
            self.register_parameter(name, nn.Parameter(p))

    def blob(self) -> np.ndarray:
        with torch.no_grad():
            return torch.cat([getattr(self, n).detach().reshape(-1).cpu() for n, _ in self.spec["layout"]]).numpy().astype("<f4")

    def load_blob(self, blob: np.ndarray) -> None:
        assert blob.size == self.spec["params"]
        o = 0
        with torch.no_grad():
            for name, size in self.spec["layout"]:
                p = getattr(self, name)
                p.copy_(torch.from_numpy(np.asarray(blob[o : o + size], dtype=np.float32).copy()).reshape(p.shape))
                o += size

    def _trunk(self, rec: torch.Tensor, temperature: float = 1.0):
        """Shared part of the forward pass: trunk output, hull option embeddings and hull log-probabilities."""
        sp, L = self.spec, self.layout
        B = rec.shape[0]
        F, HM = sp["optF"], sp["hullMax"]
        idx = rec[:, L.active].long()
        pad = idx < 0
        emb = self.E[idx.clamp(min=0)]
        emb = emb.masked_fill(pad.unsqueeze(-1), 0.0).sum(1)
        h0 = torch.relu(self.b0 + emb + rec[:, L.dense] @ self.Wd.t())
        h1 = torch.relu(h0 @ self.W1.t() + self.b1)
        n_h = rec[:, L.n_hull].long()
        hf = rec[:, L.hull].reshape(B, HM, F)
        gh = torch.relu((h1 @ self.Wh.t() + self.bh).unsqueeze(1) + hf @ self.Woh.t())
        sh = gh @ self.wh
        if temperature != 1.0:
            sh = sh / temperature
        sh = sh.masked_fill(torch.arange(HM, device=rec.device).unsqueeze(0) >= n_h.unsqueeze(1), NEG)
        return h1, gh, torch.log_softmax(sh, dim=1)

    def _turret(self, rec: torch.Tensor, h1: torch.Tensor, gh: torch.Tensor, a_h: torch.Tensor,
                temperature: float = 1.0) -> torch.Tensor:  # fmt: skip
        """Turret log-probabilities given the hull option that was taken."""
        sp, L = self.spec, self.layout
        B = rec.shape[0]
        F, TM = sp["optF"], sp["turMax"]
        n_t = rec[:, L.n_tur].long()
        tf = rec[:, L.tur].reshape(B, TM, F)
        ct = h1 @ self.Wt.t() + self.bt + gh[torch.arange(B, device=rec.device), a_h]
        gt = torch.relu(ct.unsqueeze(1) + tf @ self.Wot.t())
        st = gt @ self.wt
        if temperature != 1.0:
            st = st / temperature
        st = st.masked_fill(torch.arange(TM, device=rec.device).unsqueeze(0) >= n_t.unsqueeze(1), NEG)
        return torch.log_softmax(st, dim=1)

    def _turret_all(self, rec: torch.Tensor, h1: torch.Tensor, gh: torch.Tensor, temperature: float = 1.0) -> torch.Tensor:
        """Turret log-probabilities ``[B, hullMax, turMax]`` conditioned on every hull option."""
        sp, L = self.spec, self.layout
        B = rec.shape[0]
        F, TM = sp["optF"], sp["turMax"]
        n_t = rec[:, L.n_tur].long()
        tf = rec[:, L.tur].reshape(B, TM, F)
        ct = (h1 @ self.Wt.t() + self.bt).unsqueeze(1) + gh
        gt = torch.relu(ct.unsqueeze(2) + (tf @ self.Wot.t()).unsqueeze(1))
        st = gt @ self.wt
        if temperature != 1.0:
            st = st / temperature
        mask = torch.arange(TM, device=rec.device).view(1, 1, TM) >= n_t.view(B, 1, 1)
        return torch.log_softmax(st.masked_fill(mask, NEG), dim=2)

    def forward(self, rec: torch.Tensor) -> dict:
        """``rec``: [B, REC] trace records. Returns log-probability and entropy of the recorded actions."""
        L = self.layout
        B = rec.shape[0]
        tail = rec[:, L.tail :]
        a_h, a_t = tail[:, 0].long(), tail[:, 1].long()
        rows = torch.arange(B, device=rec.device)
        h1, gh, lh = self._trunk(rec)
        lt = self._turret(rec, h1, gh, a_h)

        u = h1 @ self.Wu.t() + self.bu
        legal = tail[:, [2, 4]]
        chosen = tail[:, [3, 5]]
        lu = legal * (chosen * Fn.logsigmoid(u) + (1 - chosen) * Fn.logsigmoid(-u))
        pu = torch.sigmoid(u)
        ent_u = legal * -(pu * Fn.logsigmoid(u) + (1 - pu) * Fn.logsigmoid(-u))
        ent_h = -(lh.exp() * lh.clamp(min=-50)).sum(1)
        ent_t = -(lt.exp() * lt.clamp(min=-50)).sum(1)
        return {
            "logp": lh[rows, a_h] + lt[rows, a_t] + lu.sum(1),
            "entropy": ent_h + ent_t + ent_u.sum(1),
            "entropy_parts": torch.stack([ent_h, ent_t, ent_u[:, 0], ent_u[:, 1]], dim=1),
        }

    def imitate(self, rec: torch.Tensor, lab: torch.Tensor, *, marginal: bool = False, temperature: float = 1.0) -> dict:
        """Likelihood of another strategy's decisions (rows from ``label`` in agent.js).

        ``lab``: [B, 3] hull option mask, turret option mask, flags. Several options can say the
        same thing, so the likelihood of a decision is the probability mass on its mask. With
        ``marginal=False`` (default, for argmax teachers) the turret is scored given the masked
        hull option this actor rates highest. With ``marginal=True`` (for sampled exports at
        ``temperature``) the exact marginal ``sum_{i in hm} P_T(a_h = i) P_T(a_t in tm | a_h = i)``
        is summed over all matching hull options. ``agree_*`` say whether the actor's own argmax is
        inside the mask.
        """
        if temperature <= 0:
            raise ValueError(f"temperature {temperature} must be positive")
        sp, L = self.spec, self.layout
        tail = rec[:, L.tail :]
        hm = (lab[:, 0].long().unsqueeze(1) >> torch.arange(sp["hullMax"], device=rec.device)) & 1 > 0
        tm = (lab[:, 1].long().unsqueeze(1) >> torch.arange(sp["turMax"], device=rec.device)) & 1 > 0
        rows = torch.arange(rec.shape[0], device=rec.device)
        h1, gh, lh = self._trunk(rec, temperature=temperature)
        u = h1 @ self.Wu.t() + self.bu
        ut = u / temperature if temperature != 1.0 else u
        legal = tail[:, [2, 4]]
        chosen = tail[:, [3, 5]]
        lu = legal * (chosen * Fn.logsigmoid(ut) + (1 - chosen) * Fn.logsigmoid(-ut))
        ll_h = torch.logsumexp(lh.masked_fill(~hm, NEG), dim=1)
        if marginal:
            lt_all = self._turret_all(rec, h1, gh, temperature=temperature)
            ll_t_given_h = torch.logsumexp(lt_all.masked_fill(~tm.unsqueeze(1), NEG), dim=2)
            ll_ht = torch.logsumexp((lh + ll_t_given_h).masked_fill(~hm, NEG), dim=1)
            ll_t = ll_ht - ll_h
            ll_total = ll_ht + lu.sum(1)
        else:
            a_h = lh.masked_fill(~hm, NEG).argmax(1)
            lt = self._turret(rec, h1, gh, a_h, temperature=temperature)
            ll_t = torch.logsumexp(lt.masked_fill(~tm, NEG), dim=1)
            ll_total = ll_h + ll_t + lu.sum(1)
        top_h = lh.argmax(1)
        ok_h = hm[rows, top_h]
        # the turret the actor would choose after its own hull choice, as in play
        ok_t = tm[rows, self._turret(rec, h1, gh, top_h).argmax(1)]
        ok_u = ((u > 0).float() == chosen) | (legal == 0)
        return {"ll": ll_total, "ll_parts": torch.stack([ll_h, ll_t, lu[:, 0], lu[:, 1]], dim=1),
                "agree_hull": ok_h, "agree_turret": ok_t, "agree_skill": ok_u[:, 0], "agree_bomb": ok_u[:, 1],
                "agree_all": ok_h & ok_t & ok_u[:, 0] & ok_u[:, 1]}  # fmt: skip


class Block(nn.Module):
    def __init__(self, c: int):
        super().__init__()
        self.a = nn.Conv2d(c, c, 3, padding=1)
        self.b = nn.Conv2d(c, c, 3, padding=1)

    def forward(self, x):
        return torch.relu(x + self.b(torch.relu(self.a(x))))


class Critic(nn.Module):
    """Full-state value for one seat: residual over the potential, plus place and points heads."""

    def __init__(self, n: int = 21, channels: int = 32, blocks: int = 4, hidden: int = 128):
        super().__init__()
        self.n = n
        self.stem = nn.Conv2d(S.TERRAIN + S.PLANES, channels, 3, padding=1)
        self.blocks = nn.Sequential(*[Block(channels) for _ in range(blocks)])
        self.vec = nn.Sequential(nn.Linear(S.VEC, hidden), nn.ReLU())
        self.head = nn.Sequential(nn.Linear(2 * channels + hidden, hidden), nn.ReLU())
        self.value = nn.Linear(hidden, 1)
        self.place = nn.Linear(hidden, 4)
        self.points = nn.Linear(hidden, 1)
        self.reset_parameters()

    def reset_parameters(self) -> None:
        """Gaussian weights and zero biases; no weight matrix starts at zero. Draws from torch's global RNG."""
        with torch.no_grad():
            for m in self.modules():
                if isinstance(m, (nn.Conv2d, nn.Linear)):
                    std = CRITIC_VALUE_STD if m is self.value else critic_std(m.weight[0].numel())
                    m.weight.normal_(0.0, std)
                    m.bias.zero_()

    def planes(self, grid, cells, planes, vals):
        B, m = grid.shape
        x = torch.zeros(B, S.TERRAIN + S.PLANES, m, device=grid.device)
        x.scatter_(1, grid.long().unsqueeze(1), 1.0)
        ok = cells >= 0
        flat = (S.TERRAIN + planes.long()) * m + cells.long().clamp(min=0)
        x.view(B, -1).scatter_add_(1, flat, vals * ok)
        return x.view(B, -1, self.n, self.n)

    def forward(self, grid, cells, planes, vals, vec, own):
        f = self.blocks(torch.relu(self.stem(self.planes(grid, cells, planes, vals))))
        B, C = f.shape[:2]
        flat = f.view(B, C, -1)
        at = flat.gather(2, own.long().view(B, 1, 1).expand(B, C, 1)).squeeze(2)
        h = self.head(torch.cat([flat.mean(2), at, self.vec(vec)], dim=1))
        return self.value(h).squeeze(1), self.place(h), self.points(h).squeeze(1)


class TraceCritic(nn.Module):
    """Observation-only residual value over Phi from actor record features (active + dense).

    Fitted only on training matches during sampled official-trace fine-tuning, where the 4-seat
    simulator state of ``Critic`` is unobserved. Every weight matrix is Gaussian (never zero):
    ``emb`` uses ``critic_std(maxActive)``, hidden linear layers ``critic_std(fan_in)``, and
    ``value`` uses ``CRITIC_VALUE_STD`` so U = Phi + v starts near Phi.
    """

    def __init__(self, spec: dict, hidden: int = 64):
        super().__init__()
        self.spec = spec
        self.layout = Layout(spec)
        self.emb = nn.Embedding(spec["rows"], hidden)
        self.dense = nn.Linear(spec["dense"], hidden)
        self.fc = nn.Linear(hidden, hidden)
        self.value = nn.Linear(hidden, 1)
        self.reset_parameters()

    def reset_parameters(self) -> None:
        with torch.no_grad():
            self.emb.weight.normal_(0.0, critic_std(self.spec["maxActive"]))
            for m in (self.dense, self.fc):
                m.weight.normal_(0.0, critic_std(m.weight[0].numel()))
                m.bias.zero_()
            self.value.weight.normal_(0.0, CRITIC_VALUE_STD)
            self.value.bias.zero_()

    def forward(self, rec: torch.Tensor) -> torch.Tensor:
        L = self.layout
        idx = rec[:, L.active].long()
        pad = idx < 0
        emb = self.emb(idx.clamp(min=0)).masked_fill(pad.unsqueeze(-1), 0.0).sum(1)
        h0 = torch.relu(self.dense(rec[:, L.dense]) + emb)
        h1 = torch.relu(self.fc(h0))
        return self.value(h1).squeeze(1)


def count(m: nn.Module) -> int:
    return sum(p.numel() for p in m.parameters())
