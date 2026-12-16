"""Policy-value network for the cash-table trainer.

One forward pass maps an encoded information set (see `features.py`) to
masked action logits and a value in stack units (chips / 10000). The network
sees only encoder output, so it sees only the acting seat's observation.

Shape (defaults):

- starting-hand embedding (169 -> 16) concatenated with the scalar features,
  then Linear -> GELU to `width`
- action-history tokens: embeddings of the actor/street/type codes plus a
  Linear of the six sizes (equivalent to a Linear over one-hots), a learned
  start token, learned positions, a pre-norm Transformer encoder, then the
  start-token output and the masked mean, projected to `width / 2`
- fused trunk: Linear to `width`, `blocks` pre-norm residual MLP blocks, LayerNorm
- heads: policy MLP -> action logits (illegal actions masked to -1e9),
  value MLP -> scalar

The start token keeps the attention well-defined when the history is empty
(the first preflop decision). Tokens are left-aligned, so each batch is cut to
its longest history before attention; padded slots never change the output.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass

import torch
from torch import nn

from poker.train.equity import NUM_CLASSES
from poker.train.features import TOKEN_CODES

MASKED_LOGIT = -1e9


@dataclass(frozen=True)
class ModelConfig:
    scalar_dim: int
    token_dim: int
    max_tokens: int
    num_actions: int
    width: int = 512
    blocks: int = 3
    token_width: int = 64
    token_layers: int = 2
    token_heads: int = 4
    class_embedding: int = 16

    def to_dict(self) -> dict:
        return asdict(self)


class ResidualBlock(nn.Module):
    def __init__(self, width: int) -> None:
        super().__init__()
        self.norm = nn.LayerNorm(width)
        self.fc1 = nn.Linear(width, width)
        self.fc2 = nn.Linear(width, width)
        self.act = nn.GELU()

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        return x + self.fc2(self.act(self.fc1(self.norm(x))))


class PolicyValueNet(nn.Module):
    def __init__(self, config: ModelConfig) -> None:
        super().__init__()
        self.config = config
        width = config.width
        self.class_embedding = nn.Embedding(NUM_CLASSES, config.class_embedding)
        self.scalar_in = nn.Sequential(nn.Linear(config.scalar_dim + config.class_embedding, width), nn.GELU())
        self.token_codes = nn.ModuleList([nn.Embedding(size, config.token_width) for size in TOKEN_CODES])
        self.token_in = nn.Linear(config.token_dim - len(TOKEN_CODES), config.token_width)
        self.start_token = nn.Parameter(torch.zeros(1, 1, config.token_width))
        self.positions = nn.Parameter(torch.zeros(1, config.max_tokens + 1, config.token_width))
        layer = nn.TransformerEncoderLayer(
            config.token_width,
            config.token_heads,
            dim_feedforward=2 * config.token_width,
            dropout=0.0,
            activation="gelu",
            batch_first=True,
            norm_first=True,
        )
        self.token_encoder = nn.TransformerEncoder(layer, config.token_layers, enable_nested_tensor=False)
        self.token_out = nn.Sequential(
            nn.LayerNorm(2 * config.token_width), nn.Linear(2 * config.token_width, width // 2), nn.GELU()
        )
        self.fuse = nn.Linear(width + width // 2, width)
        self.blocks = nn.ModuleList([ResidualBlock(width) for _ in range(config.blocks)])
        self.norm = nn.LayerNorm(width)
        self.policy_head = nn.Sequential(nn.Linear(width, width // 2), nn.GELU(), nn.Linear(width // 2, config.num_actions))
        self.value_head = nn.Sequential(nn.Linear(width, width // 2), nn.GELU(), nn.Linear(width // 2, 1))
        nn.init.normal_(self.positions, std=0.02)
        nn.init.normal_(self.start_token, std=0.02)
        nn.init.orthogonal_(self.policy_head[-1].weight, gain=0.01)
        nn.init.zeros_(self.policy_head[-1].bias)
        nn.init.zeros_(self.value_head[-1].weight)
        nn.init.zeros_(self.value_head[-1].bias)

    def forward(
        self,
        scalars: torch.Tensor,
        hand_class: torch.Tensor,
        tokens: torch.Tensor,
        token_mask: torch.Tensor,
        legal: torch.Tensor,
    ) -> tuple[torch.Tensor, torch.Tensor]:
        batch = scalars.shape[0]
        x = self.scalar_in(torch.cat([scalars, self.class_embedding(hand_class)], dim=-1))
        length = int(token_mask.sum(dim=1).max()) if token_mask.numel() else 0
        tokens = tokens[:, :length]
        token_mask = token_mask[:, :length]
        codes = tokens[..., : len(TOKEN_CODES)].long()
        t = self.token_in(tokens[..., len(TOKEN_CODES):])
        for index, embedding in enumerate(self.token_codes):
            t = t + embedding(codes[..., index])
        t = torch.cat([self.start_token.expand(batch, -1, -1), t], dim=1) + self.positions[:, : length + 1]
        valid = torch.cat([torch.ones(batch, 1, dtype=torch.bool, device=token_mask.device), token_mask], dim=1)
        h = self.token_encoder(t, src_key_padding_mask=~valid)
        weights = token_mask.unsqueeze(-1).to(h.dtype)
        mean = (h[:, 1:] * weights).sum(dim=1) / weights.sum(dim=1).clamp(min=1.0)
        history = self.token_out(torch.cat([h[:, 0], mean], dim=-1))
        z = self.fuse(torch.cat([x, history], dim=-1))
        for block in self.blocks:
            z = block(z)
        z = self.norm(z)
        logits = self.policy_head(z).float().masked_fill(~legal, MASKED_LOGIT)
        value = self.value_head(z).squeeze(-1).float()
        return logits, value


def build_model(config) -> nn.Module:
    """`PolicyValueNet` for a `ModelConfig`; `model_rnn.RecurrentPolicyNet` for a `RecurrentConfig`."""
    if getattr(config, "arch", "mlp") == "rnn":
        from poker.train.model_rnn import RecurrentPolicyNet

        return RecurrentPolicyNet(config)
    return PolicyValueNet(config)


def model_config_from_dict(payload: dict):
    if payload.get("arch") == "rnn":
        from poker.train.model_rnn import RecurrentConfig

        return RecurrentConfig(**payload)
    return ModelConfig(**payload)


def count_parameters(model: nn.Module) -> int:
    return sum(parameter.numel() for parameter in model.parameters())


def batch_to_tensors(batch: dict, device: torch.device | str = "cpu") -> dict:
    """Move an encoder (or trajectory) batch into the tensors `forward` expects."""
    return {
        "scalars": torch.as_tensor(batch["scalars"], device=device).float(),
        "hand_class": torch.as_tensor(batch["hand_class"], device=device).long(),
        "tokens": torch.as_tensor(batch["tokens"], device=device).float(),
        "token_mask": torch.as_tensor(batch["token_mask"], device=device).bool(),
        "legal": torch.as_tensor(batch["legal"], device=device).bool(),
    }
