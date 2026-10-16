"""Trunk MLP + 4-way action class + continuous raise size + value.

The discrete 6-way head (fold / check-call / 0.5x / 1x / 2x pot / all-in) is
superseded. Checkpoints from that head do not load: pi.weight is [4, H] and
there is a size head. See DESIGN.md.
"""
import math
import torch
import torch.nn as nn
from poker import NA
from sizing import SIZE_STD0


class PokerNet(nn.Module):
    def __init__(self, d_in, hidden=256):
        super().__init__()
        self.fc1 = nn.Linear(d_in, hidden)
        self.fc2 = nn.Linear(hidden, hidden)
        self.pi = nn.Linear(hidden, NA)     # fold, check/call, raise, allin
        self.size = nn.Linear(hidden, 2)    # mu, log_std of the size latent
        self.v = nn.Linear(hidden, 1)
        self.reset_gaussian()

    def reset_gaussian(self):
        """Gaussian init: N(0, 2/fan_in) hidden (He), small policy/size heads, N(0, 1/fan_in) value.

        Size mean starts at 0 so a greedy raise is a 1x pot size (see sizing.py).
        log_std bias is log(SIZE_STD0) so early raises spread around that anchor.
        """
        for m in (self.fc1, self.fc2):
            nn.init.normal_(m.weight, 0.0, math.sqrt(2.0 / m.in_features))
            nn.init.zeros_(m.bias)
        nn.init.normal_(self.pi.weight, 0.0, 0.01)
        nn.init.zeros_(self.pi.bias)
        nn.init.normal_(self.size.weight, 0.0, 0.01)
        nn.init.zeros_(self.size.bias)
        with torch.no_grad():
            self.size.bias[1] = math.log(SIZE_STD0)
        nn.init.normal_(self.v.weight, 0.0, math.sqrt(1.0 / self.v.in_features))
        nn.init.zeros_(self.v.bias)

    def forward(self, x):
        h = torch.relu(self.fc2(torch.relu(self.fc1(x))))
        return self.pi(h), self.size(h), self.v(h).squeeze(-1)


def masked_logits(logits, mask):
    return logits.masked_fill(~mask, -1e9)


def behavior_probs(logits, mask, temp, eps):
    """softmax(logits/T) over legal classes mixed with eps * uniform-over-legal.
    Illegal classes get exactly zero probability (zero-fault guarantee)."""
    p = torch.softmax(masked_logits(logits, mask) / temp, dim=-1)
    u = mask.float() / mask.float().sum(-1, keepdim=True)
    return (1 - eps) * p + eps * u
