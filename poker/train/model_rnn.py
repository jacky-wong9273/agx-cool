"""Recurrent policy-value network for the cash-rnn paradigm.

One forward pass maps a version-2 encoding (`features_rnn.py`) to masked
action logits and a value in reward units (chips / `reward_scale`), from the
acting seat's observation only.

Shape (defaults, 207k parameters, 174k exported):

- action tokens: embeddings of the actor/street/type codes plus a Linear of
  the nine sizes, summed to `token_embed` (16)
- two stacked recurrences with a street clock:
  - `action_gru` (GRUCell 16 -> 24) runs over the actions of one street and is
    reset to zero when the street changes
  - `street_gru` (GRUCell 24 -> 24) steps once per completed street, on the
    action GRU's final state for that street
  - history = [action state on the current street (zero if it has no actions
    yet), street state], 48 values
- trunk: [scalars, starting-hand embedding (169 -> 16), history] -> Linear ->
  GELU to `width` (128), `blocks` (2) pre-norm residual MLP blocks, LayerNorm
- four street-specialized policy heads (width -> width/2 -> actions) and four
  value heads (width -> width/2 -> 1); each decision uses its street's pair

GELU is the tanh form everywhere (`nn.GELU(approximate="tanh")`): the exported
JavaScript evaluates it with one `Math.tanh` instead of an erf series.
Padded token slots never change the output: a slot past `token_mask` leaves
both recurrent states untouched.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass

import torch
from torch import nn

from poker.train.equity import NUM_CLASSES
from poker.train.features_rnn import TOKEN_CODES_V2
from poker.train.model import MASKED_LOGIT

STREETS = 4
STREET_FIELD = 2


@dataclass(frozen=True)
class RecurrentConfig:
    scalar_dim: int
    token_dim: int
    max_tokens: int
    num_actions: int
    arch: str = "rnn"
    width: int = 128
    blocks: int = 2
    token_embed: int = 16
    action_hidden: int = 24
    street_hidden: int = 24
    class_embedding: int = 16

    def to_dict(self) -> dict:
        return asdict(self)

    @property
    def history_dim(self) -> int:
        return self.action_hidden + self.street_hidden


class TanhResidualBlock(nn.Module):
    def __init__(self, width: int) -> None:
        super().__init__()
        self.norm = nn.LayerNorm(width)
        self.fc1 = nn.Linear(width, width)
        self.fc2 = nn.Linear(width, width)
        self.act = nn.GELU(approximate="tanh")

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        return x + self.fc2(self.act(self.fc1(self.norm(x))))


def _head(width: int, out: int) -> nn.Sequential:
    return nn.Sequential(nn.Linear(width, width // 2), nn.GELU(approximate="tanh"), nn.Linear(width // 2, out))


class RecurrentPolicyNet(nn.Module):
    def __init__(self, config: RecurrentConfig) -> None:
        super().__init__()
        self.config = config
        width = config.width
        self.class_embedding = nn.Embedding(NUM_CLASSES, config.class_embedding)
        self.token_codes = nn.ModuleList([nn.Embedding(size, config.token_embed) for size in TOKEN_CODES_V2])
        self.token_in = nn.Linear(config.token_dim - len(TOKEN_CODES_V2), config.token_embed)
        self.action_gru = nn.GRUCell(config.token_embed, config.action_hidden)
        self.street_gru = nn.GRUCell(config.action_hidden, config.street_hidden)
        self.trunk_in = nn.Linear(config.scalar_dim + config.class_embedding + config.history_dim, width)
        self.act = nn.GELU(approximate="tanh")
        self.blocks = nn.ModuleList([TanhResidualBlock(width) for _ in range(config.blocks)])
        self.norm = nn.LayerNorm(width)
        self.policy_heads = nn.ModuleList([_head(width, config.num_actions) for _ in range(STREETS)])
        self.value_heads = nn.ModuleList([_head(width, 1) for _ in range(STREETS)])
        for head in self.policy_heads:
            nn.init.orthogonal_(head[-1].weight, gain=0.01)
            nn.init.zeros_(head[-1].bias)
        for head in self.value_heads:
            nn.init.zeros_(head[-1].weight)
            nn.init.zeros_(head[-1].bias)

    def history(self, tokens: torch.Tensor, token_mask: torch.Tensor, street: torch.Tensor) -> torch.Tensor:
        batch = tokens.shape[0]
        cfg = self.config
        length = int(token_mask.sum(dim=1).max()) if token_mask.numel() else 0
        action = tokens.new_zeros(batch, cfg.action_hidden)
        street_state = tokens.new_zeros(batch, cfg.street_hidden)
        previous = torch.full((batch,), -1, dtype=torch.long, device=tokens.device)
        if length:
            tokens = tokens[:, :length]
            codes = tokens[..., : len(TOKEN_CODES_V2)].long()
            embedded = self.token_in(tokens[..., len(TOKEN_CODES_V2):])
            for index, embedding in enumerate(self.token_codes):
                embedded = embedded + embedding(codes[..., index])
            for step in range(length):
                valid = token_mask[:, step]
                code = codes[:, step, STREET_FIELD]
                boundary = (valid & (previous >= 0) & (code != previous)).unsqueeze(1)
                street_state = torch.where(boundary, self.street_gru(action, street_state), street_state)
                action = torch.where(boundary, torch.zeros_like(action), action)
                action = torch.where(valid.unsqueeze(1), self.action_gru(embedded[:, step], action), action)
                previous = torch.where(valid, code, previous)
        finished = ((previous >= 0) & (previous != street)).unsqueeze(1)
        street_state = torch.where(finished, self.street_gru(action, street_state), street_state)
        current = torch.where(finished | (previous < 0).unsqueeze(1), torch.zeros_like(action), action)
        return torch.cat([current, street_state], dim=-1)

    def trunk(self, scalars, hand_class, tokens, token_mask, street) -> torch.Tensor:
        history = self.history(tokens, token_mask, street)
        z = self.act(self.trunk_in(torch.cat([scalars, self.class_embedding(hand_class), history], dim=-1)))
        for block in self.blocks:
            z = block(z)
        return self.norm(z)

    def forward(
        self,
        scalars: torch.Tensor,
        hand_class: torch.Tensor,
        street: torch.Tensor,
        tokens: torch.Tensor,
        token_mask: torch.Tensor,
        legal: torch.Tensor,
    ) -> tuple[torch.Tensor, torch.Tensor]:
        z = self.trunk(scalars, hand_class, tokens, token_mask, street)
        logits = z.new_zeros(z.shape[0], self.config.num_actions)
        value = z.new_zeros(z.shape[0])
        for index in range(STREETS):
            rows = torch.nonzero(street == index, as_tuple=True)[0]
            if rows.numel() == 0:
                continue
            picked = z.index_select(0, rows)
            logits = logits.index_copy(0, rows, self.policy_heads[index](picked).to(logits.dtype))
            value = value.index_copy(0, rows, self.value_heads[index](picked).squeeze(-1).to(value.dtype))
        return logits.float().masked_fill(~legal, MASKED_LOGIT), value.float()


def batch_to_tensors_rnn(batch: dict, device: torch.device | str = "cpu") -> dict:
    return {
        "scalars": torch.as_tensor(batch["scalars"], device=device).float(),
        "hand_class": torch.as_tensor(batch["hand_class"], device=device).long(),
        "street": torch.as_tensor(batch["street"], device=device).long(),
        "tokens": torch.as_tensor(batch["tokens"], device=device).float(),
        "token_mask": torch.as_tensor(batch["token_mask"], device=device).bool(),
        "legal": torch.as_tensor(batch["legal"], device=device).bool(),
    }
