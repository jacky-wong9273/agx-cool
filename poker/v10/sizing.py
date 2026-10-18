"""Continuous raise size: latent z -> legal street-total.

Supersedes the discrete 0.5x / 1x / 2x pot buckets. The class head decides
fold / check-call / raise / all-in. This module is used only when the raise
class is chosen.

Mapping (z = 0 is a 1x pot bet, clipped into the legal interval):

    lo, hi = minRaiseTo, maxRaiseTo - 1          # hi is the last non-all-in total
    span = hi - lo
    raw  = (me.bet + toCall) + 1.0 * (pot + toCall)
    u0   = clip((raw - lo) / span, 1e-4, 1-1e-4) # where 1x pot sits in [lo, hi]
    u(z) = u0 / (u0 + (1-u0) * exp(-clip(z, -20, 20)))
    to   = round(lo + u(z) * span) clamped to [lo, hi]

u(z) is sigmoid(logit(u0) + z) written so z = 0 returns u0 exactly.
All-in is a separate class and is never produced here. Fold / check / call
do not consult z.

Training samples z ~ N(mu, std * temperature), and with probability eps
replaces that draw with N(0, EXPLORE_STD) (still around the 1x pot anchor).
The policy-gradient term for a raise is

    log pi(class) + log pi_b(z)

with pi_b that gaussian mixture. Greedy eval and the exported act() use z = mu
(the gaussian mean; at init mu ~ 0, so the size is ~1x pot).
"""
import math
import torch

POT_FRAC = 1.0
U_EPS = 1e-4
Z_CLIP = 20.0
LOG_STD_MIN = -2.0
LOG_STD_MAX = 1.5
SIZE_STD0 = 0.8
# ε size draws are N(0, EXPLORE_STD): centered on the 1x pot anchor, wide enough
# to try other pot multiples, not uniform over [minRaiseTo, all-in).
EXPLORE_STD = 1.5
# Half-weight vs the discrete entropy bonus so std does not run away to the cap.
SIZE_ENT_SCALE = 0.5


def pot_unit(view):
    """Return (u0, lo, hi) for a 1x pot raise inside the legal interval.

    hi < lo means there is no sized raise (pure all-in or no chips).
    """
    lo = int(view['minRaiseTo'])
    hi = int(view['maxRaiseTo']) - 1
    if hi <= lo:
        return 0.5, lo, hi
    span = float(hi - lo)
    cur = float(view['me']['bet']) + float(view['toCall'])
    raw = cur + POT_FRAC * (float(view['pot']) + float(view['toCall']))
    u = (raw - lo) / span
    if u < U_EPS:
        u = U_EPS
    elif u > 1.0 - U_EPS:
        u = 1.0 - U_EPS
    return u, lo, hi


def latent_to_chips(z, view):
    """Deterministic legal raise-to (int street total) for latent z."""
    u0, lo, hi = pot_unit(view)
    if hi <= lo:
        return int(lo)
    zc = float(z)
    if zc > Z_CLIP:
        zc = Z_CLIP
    elif zc < -Z_CLIP:
        zc = -Z_CLIP
    u = u0 / (u0 + (1.0 - u0) * math.exp(-zc))
    raw = lo + u * float(hi - lo)
    to = int(math.floor(raw + 0.5))
    if to < lo:
        return int(lo)
    if to > hi:
        return int(hi)
    return int(to)


def pot_fraction(to, view):
    """Raised chips beyond the call, in multiples of pot-after-call. 1.0 is 1x pot."""
    cur = float(view['me']['bet']) + float(view['toCall'])
    pot_after = float(view['pot']) + float(view['toCall'])
    if pot_after <= 0:
        return 0.0
    return (float(to) - cur) / pot_after


def class_mask(view):
    """4-way mask mirrored by export_js masked_. Index: fold, check/call, raise, allin."""
    legal = view.get('legal') or []
    me = view.get('me') or {}
    stack = me.get('stack') or 0
    lo = int(view['minRaiseTo'])
    hi = int(view['maxRaiseTo']) - 1
    can = bool(view.get('canRaise')) and hi >= lo and ('raise' in legal or 'bet' in legal)
    return [
        'fold' in legal,
        True,
        can,
        ('allin' in legal) or stack > 0,
    ]


def split_size(size, temp=1.0):
    """Raw size head [..., 2] -> mu, std. std includes temperature."""
    mu = size[..., 0]
    log_std = size[..., 1].clamp(LOG_STD_MIN, LOG_STD_MAX)
    std = log_std.exp() * temp
    return mu, std


def gaussian_log_prob(z, mu, std):
    if not torch.is_tensor(std):
        std = torch.as_tensor(std, dtype=z.dtype, device=z.device)
    if not torch.is_tensor(mu):
        mu = torch.as_tensor(mu, dtype=z.dtype, device=z.device)
    return -0.5 * ((z - mu) / std) ** 2 - torch.log(std) - 0.5 * math.log(2.0 * math.pi)


def behavior_size_log_prob(z, mu, std, eps, explore_std=EXPLORE_STD):
    """log pi_b(z). std must already include temperature.

    pi_b = (1-eps) N(mu, std) + eps N(0, explore_std). The second component is
    centered on the 1x pot anchor (z = 0), not smeared across the whole stack.
    """
    log_n = gaussian_log_prob(z, mu, std)
    log_e = gaussian_log_prob(z, torch.zeros_like(mu), explore_std)
    eps_t = eps if torch.is_tensor(eps) else torch.as_tensor(eps, dtype=z.dtype, device=z.device)
    log_mix = torch.logaddexp(
        log_n + torch.log1p(-eps_t.clamp(max=1.0 - 1e-6)),
        log_e + torch.log(eps_t.clamp_min(1e-8)),
    )
    return torch.where(eps_t > 1e-6, log_mix, log_n)


def size_entropy(std):
    """Differential entropy of N(mu, std), per row."""
    return 0.5 * (1.0 + math.log(2.0 * math.pi)) + torch.log(std)
