import math
import torch
import torch.nn as nn
from poker import NA


class PokerNet(nn.Module):
    def __init__(self, d_in, hidden=256):
        super().__init__()
        self.fc1 = nn.Linear(d_in, hidden)
        self.fc2 = nn.Linear(hidden, hidden)
        self.pi = nn.Linear(hidden, NA)
        self.v = nn.Linear(hidden, 1)
        self.reset_gaussian()

    def reset_gaussian(self):
        """Gaussian init: N(0, 2/fan_in) hidden (He), small N(0,0.01^2) policy head, N(0,1/fan_in) value."""
        for m, std in ((self.fc1, None), (self.fc2, None)):
            nn.init.normal_(m.weight, 0.0, math.sqrt(2.0 / m.in_features))
            nn.init.zeros_(m.bias)
        nn.init.normal_(self.pi.weight, 0.0, 0.01)
        nn.init.zeros_(self.pi.bias)
        nn.init.normal_(self.v.weight, 0.0, math.sqrt(1.0 / self.v.in_features))
        nn.init.zeros_(self.v.bias)

    def forward(self, x):
        h = torch.relu(self.fc2(torch.relu(self.fc1(x))))
        return self.pi(h), self.v(h).squeeze(-1)


def masked_logits(logits, mask):
    return logits.masked_fill(~mask, -1e9)


def behavior_probs(logits, mask, temp, eps):
    """softmax(logits/T) over legal actions mixed with eps * uniform-over-legal.
    Illegal actions get exactly zero probability (zero-fault guarantee)."""
    p = torch.softmax(masked_logits(logits, mask) / temp, dim=-1)
    u = mask.float() / mask.float().sum(-1, keepdim=True)
    return (1 - eps) * p + eps * u
