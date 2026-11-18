"""One-layer GRU over the current hand, then a legal type head and a size head.

Widths are the sealed ones. Dropout is 0.1 in training and off when scoring.
The recent flag adds one input to the projection (51 instead of 50) and 48
parameters. It is on only when a train or inner decision actually keeps
`recent`.
"""

from __future__ import annotations

import math

import torch
from torch import nn

from poker.caiduo_hbc.errors import RecipeError
from poker.caiduo_hbc.sealed import (
    DROPOUT,
    GRAD_CLIP,
    GRU_HIDDEN,
    MASKED_LOGIT,
    PARAM_COUNT_WITHOUT_RECENT,
    STATIC_WIDTH,
    TRUNK_IN,
    TYPES,
)


class LineNet(nn.Module):
    def __init__(self, recent_flag: bool) -> None:
        super().__init__()
        self.recent_flag = bool(recent_flag)
        self.token_in = 51 if self.recent_flag else 50
        self.type_emb = nn.Embedding(8, 24)
        self.street_emb = nn.Embedding(5, 12)
        self.pos_emb = nn.Embedding(7, 12)
        self.proj = nn.Linear(self.token_in, 48)
        self.gru = nn.GRU(48, GRU_HIDDEN, num_layers=1, bias=True, batch_first=True)
        self.fc1 = nn.Linear(TRUNK_IN, 128)
        self.fc2 = nn.Linear(128, 128)
        self.drop = nn.Dropout(DROPOUT)
        self.type_head = nn.Linear(128, 6)
        self.size_head = nn.Linear(128, 1)

    def forward(
        self,
        type_idx: torch.Tensor,
        street_idx: torch.Tensor,
        pos_idx: torch.Tensor,
        self_bit: torch.Tensor,
        size_frac: torch.Tensor,
        recent_bit: torch.Tensor | None,
        lengths: torch.Tensor,
        static: torch.Tensor,
    ) -> tuple[torch.Tensor, torch.Tensor]:
        batch = static.shape[0]
        hidden = static.new_zeros(batch, GRU_HIDDEN)
        if type_idx.shape[1] > 0 and bool((lengths > 0).any()):
            parts = [
                self.type_emb(type_idx),
                self.street_emb(street_idx),
                self.pos_emb(pos_idx),
                self_bit.unsqueeze(-1),
                size_frac.unsqueeze(-1),
            ]
            if self.recent_flag:
                if recent_bit is None:
                    raise RecipeError("recent flag is on and the recent bit is missing")
                parts.append(recent_bit.unsqueeze(-1))
            tokens = torch.cat(parts, dim=-1)
            if tokens.shape[-1] != self.token_in:
                raise RecipeError(f"token width {tokens.shape[-1]}")
            projected = torch.nn.functional.gelu(self.proj(tokens))
            keep = lengths > 0
            packed = nn.utils.rnn.pack_padded_sequence(
                projected[keep],
                lengths[keep].detach().cpu(),
                batch_first=True,
                enforce_sorted=False,
            )
            _out, state = self.gru(packed)
            hidden = hidden.clone()
            hidden[keep] = state.squeeze(0)
        if hidden.shape[-1] + static.shape[-1] != TRUNK_IN:
            raise RecipeError("trunk input is not 275")
        trunk = torch.cat([static, hidden], dim=-1)
        trunk = self.drop(torch.nn.functional.gelu(self.fc1(trunk)))
        trunk = self.drop(torch.nn.functional.gelu(self.fc2(trunk)))
        # The size head is a big-blind offset. Detach so its loss trains
        # size_head and does not enter the shared trunk or the type head.
        return self.type_head(trunk), self.size_head(trunk.detach())


def parameter_count(module: nn.Module) -> int:
    return sum(param.numel() for param in module.parameters())


def assert_parameter_band(module: nn.Module) -> int:
    count = parameter_count(module)
    if count < 70000 or count > 90000:
        raise RecipeError(f"parameter count {count} is outside 70000..90000")
    if not module.recent_flag and count != PARAM_COUNT_WITHOUT_RECENT:
        raise RecipeError(f"parameter count without recent flag is {count}, expected {PARAM_COUNT_WITHOUT_RECENT}")
    return count


def decay_groups(module: nn.Module) -> tuple[list[torch.nn.Parameter], list[torch.nn.Parameter]]:
    """Weight decay on matrices and embeddings. No decay on biases."""
    decay: list[torch.nn.Parameter] = []
    plain: list[torch.nn.Parameter] = []
    for name, param in module.named_parameters():
        if not param.requires_grad:
            continue
        if param.ndim >= 2 and "bias" not in name:
            decay.append(param)
        else:
            plain.append(param)
    return decay, plain


def collate(examples: list[dict], recent_flag: bool, device: torch.device) -> dict[str, torch.Tensor]:
    batch = len(examples)
    width = max((example["length"] for example in examples), default=0)
    type_idx = torch.zeros(batch, width, dtype=torch.long, device=device)
    street_idx = torch.zeros(batch, width, dtype=torch.long, device=device)
    pos_idx = torch.zeros(batch, width, dtype=torch.long, device=device)
    self_bit = torch.zeros(batch, width, dtype=torch.float32, device=device)
    size_frac = torch.zeros(batch, width, dtype=torch.float32, device=device)
    recent_bit = torch.zeros(batch, width, dtype=torch.float32, device=device)
    lengths = torch.zeros(batch, dtype=torch.long, device=device)
    static = torch.zeros(batch, STATIC_WIDTH, dtype=torch.float32, device=device)
    type_index = torch.zeros(batch, dtype=torch.long, device=device)
    mask = torch.zeros(batch, 6, dtype=torch.bool, device=device)
    size_row = torch.zeros(batch, dtype=torch.bool, device=device)
    u_star = torch.zeros(batch, dtype=torch.float32, device=device)
    lo = torch.zeros(batch, dtype=torch.float32, device=device)
    hi = torch.zeros(batch, dtype=torch.float32, device=device)
    scale = torch.zeros(batch, dtype=torch.float32, device=device)
    for index, example in enumerate(examples):
        length = int(example["length"])
        lengths[index] = length
        if length:
            type_idx[index, :length] = torch.tensor(example["type_idx"], dtype=torch.long, device=device)
            street_idx[index, :length] = torch.tensor(example["street_idx"], dtype=torch.long, device=device)
            pos_idx[index, :length] = torch.tensor(example["pos_idx"], dtype=torch.long, device=device)
            self_bit[index, :length] = torch.tensor(example["self_bit"], dtype=torch.float32, device=device)
            size_frac[index, :length] = torch.tensor(example["size_frac"], dtype=torch.float32, device=device)
            if recent_flag:
                recent_bit[index, :length] = torch.tensor(example["recent_bit"], dtype=torch.float32, device=device)
        static[index] = torch.tensor(example["static"], dtype=torch.float32, device=device)
        type_index[index] = int(example["type_index"])
        mask[index] = torch.tensor(example["mask"], dtype=torch.bool, device=device)
        size_row[index] = bool(example["size_row"])
        u_star[index] = float(example["u_star"])
        lo[index] = float(example["lo"])
        hi[index] = float(example["hi"])
        if "scale" not in example:
            raise RecipeError("chip scale is missing from the example")
        scale[index] = float(example["scale"])
    return {
        "type_idx": type_idx,
        "street_idx": street_idx,
        "pos_idx": pos_idx,
        "self_bit": self_bit,
        "size_frac": size_frac,
        "recent_bit": recent_bit if recent_flag else None,
        "lengths": lengths,
        "static": static,
        "type_index": type_index,
        "mask": mask,
        "size_row": size_row,
        "u_star": u_star,
        "lo": lo,
        "hi": hi,
        "scale": scale,
    }


def bb_offset_raw(offset_bb: torch.Tensor, lo: torch.Tensor, scale: torch.Tensor) -> torch.Tensor:
    """Chips before rounding. `offset_bb` is linear in big blinds, not a fraction of [lo, hi]."""
    return lo + offset_bb * scale


def loss_terms(
    type_logits: torch.Tensor,
    size_offset: torch.Tensor,
    batch: dict[str, torch.Tensor],
) -> tuple[torch.Tensor, torch.Tensor, torch.Tensor]:
    """Type cross-entropy plus the absolute big-blind offset on bet/raise rows.

    v2 predicted `lo + sigmoid(z) * (hi - lo)` and penalized
    `log1p(|raw - target| / scale)`. On this corpus the legal window is
    about 95 bb wide and the labeled raise sits near the minimum, so that
    sigmoid's jacobian at the mode was a fraction of a blind per logit.
    Here the size head output is the offset in big blinds:
    `raw = lo + offset_bb * scale`. The penalty is the mean of
    `|offset_bb - target_offset_bb|`, which is `|raw - target| / scale`
    without `log1p`. Scale is the hand's own bb, not a statistic fit on
    the split. An empty size batch contributes 0. Decode is
    `floor(raw + 0.5)` clamped to [lo, hi]. The trunk detach lives in
    `LineNet.forward`, so this term does not train the shared trunk.
    """
    masked = type_logits.masked_fill(~batch["mask"], MASKED_LOGIT)
    loss_type = torch.nn.functional.cross_entropy(masked, batch["type_index"])
    size_row = batch["size_row"]
    if bool(size_row.any()):
        offset_bb = size_offset.squeeze(-1)
        width = (batch["hi"] - batch["lo"]).clamp_min(0)
        hand_scale = batch["scale"].clamp_min(1e-6)
        raw = bb_offset_raw(offset_bb, batch["lo"], hand_scale)
        target = batch["lo"] + batch["u_star"] * width
        residual_bb = (raw - target).abs() / hand_scale
        loss_size = residual_bb[size_row].mean()
    else:
        loss_size = type_logits.new_zeros(())
    return loss_type + loss_size, loss_type, loss_size


def batch_loss(
    type_logits: torch.Tensor,
    size_offset: torch.Tensor,
    batch: dict[str, torch.Tensor],
) -> torch.Tensor:
    total, _loss_type, _loss_size = loss_terms(type_logits, size_offset, batch)
    return total


def decode_to(
    size_offset: torch.Tensor,
    lo: torch.Tensor,
    hi: torch.Tensor,
    scale: torch.Tensor,
) -> torch.Tensor:
    """Integer `to` in [lo, hi]. Offset 0 is `lo`. Half-up via floor(raw + 0.5)."""
    raw = bb_offset_raw(size_offset.squeeze(-1), lo, scale)
    chips = torch.floor(raw + 0.5)
    return torch.minimum(hi, torch.maximum(lo, chips)).to(torch.long)


def decode_actions(
    type_logits: torch.Tensor,
    size_offset: torch.Tensor,
    mask: torch.Tensor,
    lo: torch.Tensor,
    hi: torch.Tensor,
    scale: torch.Tensor,
) -> list[dict]:
    masked = type_logits.masked_fill(~mask, MASKED_LOGIT)
    choice = masked.argmax(dim=-1)
    sizes = decode_to(size_offset, lo, hi, scale)
    actions = []
    for index in range(choice.shape[0]):
        typ = TYPES[int(choice[index])]
        legal = bool(mask[index, int(choice[index])])
        to = None
        if typ in ("bet", "raise"):
            to = int(sizes[index])
            if to < int(lo[index]) or to > int(hi[index]):
                legal = False
        actions.append({"type": typ, "to": to, "legal": legal})
    return actions


def clip_gradients(module: nn.Module) -> float:
    return float(torch.nn.utils.clip_grad_norm_(module.parameters(), GRAD_CLIP))


def configure_fp32() -> None:
    torch.backends.cuda.matmul.allow_tf32 = False
    torch.backends.cudnn.allow_tf32 = False
    torch.backends.cudnn.benchmark = False


def request_determinism(record: list[str]) -> None:
    try:
        torch.use_deterministic_algorithms(True)
    except Exception as exc:
        torch.backends.cudnn.deterministic = True
        record.append(f"{type(exc).__name__}: {exc}")


def seed_everything(seed: int) -> None:
    import random

    random.seed(seed)
    torch.manual_seed(seed)
    if torch.cuda.is_available():
        torch.cuda.manual_seed_all(seed)
    try:
        import numpy as np

        np.random.seed(seed)
    except ImportError:
        pass


def learning_rate_check(epoch: int, value: float) -> None:
    """Used by tests. The schedule itself lives in protocol.learning_rate."""
    if not math.isfinite(value) or value <= 0:
        raise RecipeError("learning rate")
