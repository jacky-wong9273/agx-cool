"""Learnable trunk: one GRU layer, then Linear → GELU → heads.

Input is the continuous-v1 120-d vector (feat-bump 0). Hidden resets at every
hand boundary. Heads are unchanged: 4-way class, size (μ, log σ), value.

This is not the old ReLU MLP. An MLP `.pt` has `fc1` / `fc2` and will not
load into `PokerNet`. Frozen MAIN v8 opponents use `ContinuousMLP` and are
never a resume source for a learnable net.

H = 128 is the locked provisional width. It stays only while the exported
`act(view)` file fits the AGX production source cap and the act CPU budget
(`cont_export.AGX_SOURCE_CAP_KIB`, `AGX_ACT_MS_MEAN`, `AGX_ACT_MS_WORST`).
"""
import math

import torch
import torch.nn as nn

from poker import NA
from sizing import SIZE_STD0

HIDDEN = 128


def trunk_param_count(d_in, hidden):
    """Parameter count of PokerNet, value head included.

    GRU has two bias vectors (input and recurrent). The projection is
    Linear(H→H). Heads are pi (4), size (2), and value (1).
    """
    gru = 3 * (d_in * hidden + hidden * hidden + 2 * hidden)
    proj = hidden * hidden + hidden
    pi = 4 * hidden + 4
    size = 2 * hidden + 2
    value = hidden + 1
    return gru + proj + pi + size + value


class PokerNet(nn.Module):
    """Single-layer GRU over the per-hand decision sequence.

    `forward(x)` with `h is None` starts from zeros. Pass the previous
    `h` only to continue the same hand. A new hand omits `h`.
    """

    recurrent = True

    def __init__(self, d_in, hidden=HIDDEN):
        super().__init__()
        self.d_in = int(d_in)
        self.hidden = int(hidden)
        self.gru = nn.GRU(self.d_in, self.hidden, num_layers=1, batch_first=True)
        self.proj = nn.Linear(self.hidden, self.hidden)
        self.gelu = nn.GELU()
        self.pi = nn.Linear(self.hidden, NA)
        self.size = nn.Linear(self.hidden, 2)
        self.v = nn.Linear(self.hidden, 1)
        self.reset_gaussian()

    def reset_gaussian(self):
        """Orthogonal GRU, He projection, small policy/size heads, unit value.

        Size mean starts at 0 so a greedy raise is a 1× pot size.
        log_std bias is log(SIZE_STD0).
        """
        for name, param in self.gru.named_parameters():
            if param.dim() >= 2:
                nn.init.orthogonal_(param)
            else:
                nn.init.zeros_(param)
        nn.init.normal_(self.proj.weight, 0.0, math.sqrt(2.0 / self.proj.in_features))
        nn.init.zeros_(self.proj.bias)
        nn.init.normal_(self.pi.weight, 0.0, 0.01)
        nn.init.zeros_(self.pi.bias)
        nn.init.normal_(self.size.weight, 0.0, 0.01)
        nn.init.zeros_(self.size.bias)
        with torch.no_grad():
            self.size.bias[1] = math.log(SIZE_STD0)
        nn.init.normal_(self.v.weight, 0.0, math.sqrt(1.0 / self.v.in_features))
        nn.init.zeros_(self.v.bias)

    def zero_state(self, batch, device=None, dtype=None):
        return torch.zeros(int(batch), self.hidden, device=device, dtype=dtype)

    def forward(self, x, h=None):
        """x is [B, D] or [B, T, D]. h is [B, H] or [1, B, H] or None.

        Returns logits, size, value, h_last. Rank-2 input returns rank-2
        heads and value [B]. Rank-3 input returns every timestep.
        h_last is always [B, H] (zeros in, the hand's last state out).
        """
        single = x.dim() == 2
        if single:
            x = x.unsqueeze(1)
        if x.dim() != 3:
            raise ValueError("PokerNet expected [B, D] or [B, T, D]")
        if h is None:
            h0 = None
        else:
            h0 = h.unsqueeze(0) if h.dim() == 2 else h
            if h0.dim() != 3 or h0.shape[0] != 1 or h0.shape[1] != x.shape[0]:
                raise ValueError("h must be [B, H] for this batch")
        z, h_n = self.gru(x, h0)
        y = self.gelu(self.proj(z))
        logits = self.pi(y)
        size = self.size(y)
        value = self.v(y).squeeze(-1)
        h_last = h_n.squeeze(0)
        if single:
            return logits.squeeze(1), size.squeeze(1), value.squeeze(1), h_last
        return logits, size, value, h_last


class ContinuousMLP(nn.Module):
    """Frozen continuous-v1 / MAIN v8 opponent. ReLU MLP. Not the learnable trunk.

    Kept so `frozen/net1_h1440000` still sits in the pool. Do not export it
    as a v10 tip and do not `--resume` it into the GRU run.
    """

    recurrent = False

    def __init__(self, d_in, hidden=256):
        super().__init__()
        self.d_in = int(d_in)
        self.hidden = int(hidden)
        self.fc1 = nn.Linear(self.d_in, self.hidden)
        self.fc2 = nn.Linear(self.hidden, self.hidden)
        self.pi = nn.Linear(self.hidden, NA)
        self.size = nn.Linear(self.hidden, 2)
        self.v = nn.Linear(self.hidden, 1)

    def forward(self, x):
        h = torch.relu(self.fc2(torch.relu(self.fc1(x))))
        return self.pi(h), self.size(h), self.v(h).squeeze(-1)


def recurrent_layers(module):
    """GRU / LSTM / RNN modules under `module`, including itself."""
    kinds = (nn.GRU, nn.LSTM, nn.RNN)
    return [m for m in module.modules() if isinstance(m, kinds)]


def masked_logits(logits, mask):
    return logits.masked_fill(~mask, -1e9)


def behavior_probs(logits, mask, temp, eps):
    """softmax(logits/T) over legal classes mixed with eps * uniform-over-legal.
    Illegal classes get exactly zero probability (zero-fault guarantee)."""
    p = torch.softmax(masked_logits(logits, mask) / temp, dim=-1)
    u = mask.float() / mask.float().sum(-1, keepdim=True)
    return (1 - eps) * p + eps * u
