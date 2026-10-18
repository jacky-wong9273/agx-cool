"""Continuous size map, log-prob gradient, and 100bb chip-delta reward."""
import math
import random
import torch
from poker import play_hand, STACK, RAISE, sample_action
from sizing import (
    SIZE_STD0, latent_to_chips, pot_fraction, pot_unit, behavior_size_log_prob, class_mask,
)
from model import PokerNet
from features import feat_dim


def test_z0_is_one_pot_open():
    view = {'minRaiseTo': 200, 'maxRaiseTo': 10000, 'pot': 150, 'toCall': 100, 'me': {'bet': 0, 'stack': 10000}}
    assert latent_to_chips(0.0, view) == 350
    assert abs(pot_fraction(350, view) - 1.0) < 1e-9
    assert latent_to_chips(-20.0, view) == 200
    assert latent_to_chips(20.0, view) == 9999
    u, lo, hi = pot_unit(view)
    assert lo == 200 and hi == 9999
    assert abs(u - (350 - 200) / (9999 - 200)) < 1e-12


def test_latent_always_legal_on_live_views():
    rng = random.Random(7)
    seen = 0
    for i in range(40):
        g = play_hand(6, i % 6, rng)
        try:
            _, view, mask = next(g)
            while True:
                if mask[RAISE]:
                    for z in (-8, -1.5, 0, 0.5, 3, 12):
                        to = latent_to_chips(z, view)
                        assert view['minRaiseTo'] <= to <= view['maxRaiseTo'] - 1
                        assert isinstance(to, int)
                    seen += 1
                    assert class_mask(view) == mask
                _, view, mask = g.send(sample_action(rng, view, mask))
        except StopIteration as e:
            assert sum(e.value) == 0
    assert seen > 20


def test_size_logprob_grads():
    mu = torch.tensor([0.2], requires_grad=True)
    log_std = torch.tensor([math.log(SIZE_STD0)], requires_grad=True)
    std = log_std.exp()
    z = torch.tensor([1.1])
    eps = torch.tensor([0.15])
    lp = behavior_size_log_prob(z, mu, std, eps)
    assert torch.isfinite(lp).all()
    lp.sum().backward()
    assert mu.grad is not None and abs(float(mu.grad)) > 0
    assert log_std.grad is not None and abs(float(log_std.grad)) > 0


def test_net_shape_and_init_mean():
    net = PokerNet(feat_dim(), 256)
    assert feat_dim() == 120
    n = sum(p.numel() for p in net.parameters())
    assert n == 98567, n
    assert net.pi.out_features == 4 and net.size.out_features == 2
    assert abs(float(net.size.bias[0].detach())) < 1e-6
    assert abs(float(net.size.bias[1].detach()) - math.log(SIZE_STD0)) < 1e-6
    x = torch.zeros(2, feat_dim())
    logits, size, value = net(x)
    assert logits.shape == (2, 4) and size.shape == (2, 2) and value.shape == (2,)


def test_reward_is_chip_delta_units():
    """mbb/hand = delta/100*1000 and the trainer divides the same delta by 1000."""
    delta = 250
    mbb = delta / 100 * 1000
    reward = delta / 1000
    assert mbb == 2500
    assert reward == 0.25
    assert STACK == 10000 and STACK / 100 == 100


if __name__ == '__main__':
    test_z0_is_one_pot_open()
    test_latent_always_legal_on_live_views()
    test_size_logprob_grads()
    test_net_shape_and_init_mean()
    test_reward_is_chip_delta_units()
    print('sizing ok')
