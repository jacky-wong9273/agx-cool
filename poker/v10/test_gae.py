"""GAE and PPO clip on a known one-hand trajectory."""
import torch

import bootstrap  # noqa: F401
from gae import generalized_advantage, ppo_policy_loss
from model import PokerNet
from features import feat_dim


def test_gae_lambda_one_and_zero():
    rewards = [0.0, 1.0]
    values = [0.0, 0.5]
    adv, ret = generalized_advantage(rewards, values, gamma=1.0, lam=1.0)
    assert abs(adv[0] - 1.0) < 1e-9 and abs(adv[1] - 0.5) < 1e-9
    assert abs(ret[0] - 1.0) < 1e-9 and abs(ret[1] - 1.0) < 1e-9
    adv0, ret0 = generalized_advantage(rewards, values, gamma=1.0, lam=0.0)
    assert abs(adv0[0] - 0.5) < 1e-9 and abs(adv0[1] - 0.5) < 1e-9
    assert abs(ret0[0] - 0.5) < 1e-9 and abs(ret0[1] - 1.0) < 1e-9


def test_terminal_only_reward_bootstraps_to_zero():
    # One decision. Return is the chip-delta reward. Advantage is reward - V.
    adv, ret = generalized_advantage([0.25], [0.1], gamma=1.0, lam=0.95)
    assert abs(ret[0] - 0.25) < 1e-9
    assert abs(adv[0] - 0.15) < 1e-9


def test_ppo_clip_caps_a_large_positive_ratio():
    logp = torch.tensor([2.0])       # ratio = exp(2-0) ≈ 7.39
    logp_old = torch.tensor([0.0])
    adv = torch.tensor([1.0])
    loss, ratio = ppo_policy_loss(logp, logp_old, adv, clip_eps=0.2)
    # surrogate uses min(ratio, 1.2) * adv, loss is the negative of that
    assert abs(float(ratio) - torch.exp(torch.tensor(2.0))) < 1e-5
    assert abs(float(loss) - (-1.2)) < 1e-5


def test_trunk_stays_export_sized():
    net = PokerNet(feat_dim(), 256)
    n = sum(p.numel() for p in net.parameters())
    assert feat_dim() == 120
    assert n == 98567
    assert net.pi.out_features == 4 and net.size.out_features == 2


if __name__ == "__main__":
    test_gae_lambda_one_and_zero()
    test_terminal_only_reward_bootstraps_to_zero()
    test_ppo_clip_caps_a_large_positive_ratio()
    test_trunk_stays_export_sized()
    print("gae ok")
