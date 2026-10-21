"""GAE(λ) and clipped PPO for one episodic chip-delta hand.

Each learnable seat has a short decision sequence. Step rewards are the
R1–R3 constants (and any narrow aux bonus) on that decision. The last
decision also receives the train chip target / reward scale. The trainer
may winsorize that chip target first; the default caps are off. This
module does not see the raw chip delta. True mbb stays outside. The full
chip delta is not pasted onto t = 0.
The hand ends there, so the bootstrap value after the last step is 0.

γ defaults to 1 because the episode is one hand and the score is the terminal
chip delta, not a discounted cash-game infinite horizon. λ < 1 still shrinks
credit as it walks backward through the value estimates, which is the point
of replacing the continuous-v1 trick of pasting that same delta onto every
decision.
"""
import torch

import bootstrap  # noqa: F401
from model import behavior_probs, masked_logits
from poker import ALLIN, CHECK_CALL, FOLD, RAISE
from sizing import SIZE_ENT_SCALE, behavior_size_log_prob, size_entropy, split_size


def generalized_advantage(rewards, values, gamma, lam):
    """rewards, values: sequences of floats, same length. Returns (adv, ret)."""
    n = len(rewards)
    adv = [0.0] * n
    gae = 0.0
    next_v = 0.0
    for t in range(n - 1, -1, -1):
        delta = rewards[t] + gamma * next_v - values[t]
        gae = delta + gamma * lam * gae
        adv[t] = gae
        next_v = values[t]
    ret = [adv[t] + values[t] for t in range(n)]
    return adv, ret


def legal_behavior_probs(logits, mask, temp, eps):
    """behavior_probs, then exact zeros on illegal classes and a renorm.

    softmax(-1e9) is dust, not zero. Multinomial on that dust can theoretically
    draw a forbidden class. Multiplying by the mask makes the illegal
    probability exactly 0, which is the same hard guarantee the continuous-v1
    trainer enforced by aborting if a sample landed off-mask.
    """
    p = behavior_probs(logits, mask, temp, eps)
    p = p * mask.to(dtype=p.dtype)
    denom = p.sum(-1, keepdim=True).clamp_min(1e-8)
    return p / denom


def behavior_logp(logits, size, mask, actions, z, temp, eps):
    """log π_b(class) + 1[raise] log π_b(z). temp/eps match the sampler.

    `temp` and `eps` are floats or shape [B] tensors. Size std is scaled by
    temp inside the behavior density, matching the draw
    z ~ (1-ε) N(μ, σ T) + ε N(0, EXPLORE_STD).
    """
    mu, std = split_size(size)
    if torch.is_tensor(temp):
        temp_b = temp.unsqueeze(-1)
        std_b = std * temp
    else:
        temp_b = temp
        std_b = std * float(temp)
    eps_b = eps.unsqueeze(-1) if torch.is_tensor(eps) else eps
    eps_z = eps if torch.is_tensor(eps) else eps
    pb = legal_behavior_probs(logits, mask, temp_b, eps_b)
    logp_c = torch.log(pb.gather(1, actions.unsqueeze(1)).squeeze(1).clamp_min(1e-8))
    logp_z = behavior_size_log_prob(z, mu, std_b, eps_z)
    return logp_c + (actions == RAISE).to(dtype=logp_c.dtype) * logp_z


def masked_entropy(logits, size, mask):
    """Class entropy of the masked softmax, plus a detached size-entropy term."""
    pol = torch.softmax(masked_logits(logits, mask), dim=-1)
    pol = pol * mask.to(dtype=pol.dtype)
    pol = pol / pol.sum(-1, keepdim=True).clamp_min(1e-8)
    ent_d = -(pol * torch.log(pol.clamp_min(1e-8))).sum(-1)
    _, std = split_size(size)
    return (ent_d + SIZE_ENT_SCALE * pol[:, RAISE].detach() * size_entropy(std)).mean()


def ppo_policy_loss(logp, logp_old, adv, clip_eps):
    """Clipped surrogate. Returns (loss, ratio).

    The log-ratio is clamped to [-20, 20] before exp so a wild ratio becomes
    +inf instead of NaN. 20 nats is far outside clip ε≈0.2, so the surrogate
    uses the clipped branch; the numeric clamp is not a second PPO clip.
    """
    log_ratio = (logp - logp_old).clamp(-20.0, 20.0)
    ratio = log_ratio.exp()
    unclipped = ratio * adv
    clipped = ratio.clamp(1.0 - clip_eps, 1.0 + clip_eps) * adv
    loss = -torch.min(unclipped, clipped).mean()
    return loss, ratio


def policy_value_loss(logp, logp_old, values, returns, adv, logits, size, mask, clip_eps, vcoef, ent_coef):
    pol, ratio = ppo_policy_loss(logp, logp_old, adv, clip_eps)
    vloss = ((values - returns) ** 2).mean()
    ent = masked_entropy(logits, size, mask)
    loss = pol + vcoef * vloss - ent_coef * ent
    approx_kl = (logp_old - logp).mean()
    return loss, {
        "policy": float(pol.detach()),
        "value": float(vloss.detach()),
        "entropy": float(ent.detach()),
        "kl": float(approx_kl.detach()),
        "ratio": float(ratio.detach().mean()),
        "clipfrac": float(((ratio - 1.0).abs() > clip_eps).to(dtype=ratio.dtype).mean().detach()),
    }


def heat_fold_loss(logits, mask, bias, apply):
    """Soft post-mask nudge from raise/allin toward fold/call.

    `bias` is in nats (the signed default is 0.15). `apply` is 1 on rows
    that are preflop 4bet+ spots and not AA/KK/QQ, else 0. Illegal classes
    are already -1e9 via the mask, and a row is skipped when fold/call and
    raise/allin are not both available, so the nudge never puts mass on an
    illegal class.

    The reduction is the batch mean, the same reduction as the PPO loss.
    A 0.15 coefficient is then a small fraction of a standardized advantage
    of order 1, which is the "soft" part. Mean-over-heat-rows-only would
    drown the advantage on a rare spot.
    """
    if not bias or float(bias) <= 0:
        return logits.sum() * 0.0
    masked = masked_logits(logits, mask)
    passive = torch.logsumexp(masked[:, [FOLD, CHECK_CALL]], dim=-1)
    aggr = torch.logsumexp(masked[:, [RAISE, ALLIN]], dim=-1)
    passive_ok = mask[:, FOLD] | mask[:, CHECK_CALL]
    aggr_ok = mask[:, RAISE] | mask[:, ALLIN]
    ok = (apply > 0.5) & passive_ok & aggr_ok
    diff = aggr - passive
    gated = torch.where(ok, diff, torch.zeros_like(diff))
    return float(bias) * gated.mean()


def size_shortfall_loss(mu, pot_frac, small, tau, coef):
    """Push the size mean up toward the 1× pot anchor (μ ≥ 0).

    Applied only where `small` marks a taken postflop raise whose realized
    pot fraction is below `tau`. Does not change `latent_to_chips`. A mean
    that is already at or above 0 contributes nothing, so one unlucky
    explore draw does not punish a sane size head. `coef` is the signed
    0.03 and is annealed by the caller.
    """
    if not coef or float(coef) <= 0:
        return mu.sum() * 0.0
    short = (small > 0.5) & (pot_frac < float(tau))
    hinge = torch.relu(-mu) * short.to(dtype=mu.dtype)
    return float(coef) * hinge.mean()
