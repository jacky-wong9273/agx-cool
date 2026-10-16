import random
from poker import play_hand


def finish(g, mask, limit=800):
    steps = 0
    try:
        while True:
            steps += 1
            assert steps < limit, 'hand did not end'
            ai = 5 if mask[5] else 1
            assert mask[ai]
            _, _, mask = g.send(ai)
    except StopIteration as e:
        assert sum(e.value) == 0
        return steps


def test_allin_when_canraise_false():
    """Cover jam: live legal is fold/call/allin with canRaise false."""
    g = play_hand(6, 0, random.Random(1))
    seat, view, mask = next(g)
    assert seat == 3 and view['me']['position'] == 'UTG'
    assert view['canRaise'] is True and 'allin' in view['legal'] and mask[5]
    assert 'raise' in view['legal'] and any(mask[2:5])
    seat, view, mask = g.send(5)
    assert view['me']['position'] == 'HJ'
    assert view['canRaise'] is False
    assert view['legal'] == ['fold', 'call', 'allin']
    assert view['me']['stack'] == view['toCall']
    assert mask[5] and mask[0] and mask[1]
    assert mask[2] is False and mask[3] is False and mask[4] is False
    from features import featurize
    feats = featurize(view)
    assert len(feats) == 120
    assert list(feats[-5:]) == [1.0, 0.0, 1.0, 0.0, 1.0]
    finish(g, mask)


def test_short_allin_and_no_reopen():
    """Chips remain, but a sized raise is illegal: short shove, then no reopen."""
    stacks = [10000, 10000, 10000, 10000, 700, 10000]
    g = play_hand(6, 0, random.Random(3), stacks=stacks)
    seat, view, mask = next(g)
    assert seat == 3 and view['canRaise'] is True
    # 2x pot is a full raise (to 600). HJ then has 700 behind a bet of 600.
    seat, view, mask = g.send(4)
    assert seat == 4
    assert view['canRaise'] is False
    assert view['me']['stack'] > view['toCall'] > 0
    assert view['legal'] == ['fold', 'call', 'allin']
    assert mask[5] and not any(mask[2:5])
    seat, view, mask = g.send(5)
    # HJ's shove is short of a min-raise, so UTG does not regain a sized raise.
    guard = 0
    while seat != 3:
        guard += 1
        assert guard < 12
        assert mask[0]
        seat, view, mask = g.send(0)
    assert view['me']['position'] == 'UTG'
    assert view['canRaise'] is False
    assert view['me']['stack'] > view['toCall'] > 0
    assert 'allin' in view['legal'] and 'raise' not in view['legal'] and 'bet' not in view['legal']
    assert mask[5] and not any(mask[2:5])
    finish(g, mask)


def test_calloff_allin_is_zero_sum():
    g = play_hand(6, 2, random.Random(2))
    _, view, mask = next(g)
    assert view['canRaise'] is True
    _, view, mask = g.send(5)
    assert view['canRaise'] is False and 'allin' in view['legal']
    # Completing the call with the all-in head must not reopen the bet.
    finish(g, mask)


def run(n, hands=20000):
    rng = random.Random(n)
    cover = 0
    for i in range(hands):
        g = play_hand(n, i % n, rng)
        try:
            _, view, mask = next(g)
            while True:
                assert mask[1] and (mask[0] == (view['toCall'] > 0))
                assert ('allin' in view['legal']) == bool(mask[5])
                if view['me']['stack'] > 0:
                    assert mask[5] and 'allin' in view['legal']
                if not view['canRaise']:
                    assert mask[2] is False and mask[3] is False and mask[4] is False
                    assert 'raise' not in view['legal'] and 'bet' not in view['legal']
                    if 'allin' in view['legal'] and view['toCall'] > 0:
                        cover += 1
                else:
                    assert 'raise' in view['legal'] or 'bet' in view['legal']
                _, view, mask = g.send(rng.choice([j for j, x in enumerate(mask) if x]))
        except StopIteration as e:
            assert sum(e.value) == 0
    assert cover > 0, 'never saw an all-in with canRaise false'
    return cover


if __name__ == '__main__':
    test_allin_when_canraise_false()
    test_short_allin_and_no_reopen()
    test_calloff_allin_is_zero_sum()
    counts = {n: run(n) for n in (4, 6)}
    print('engine ok: zero-sum, masks consistent, no illegal (4 and 6 seats, 20k hands each)')
    print('allin with canRaise false:', counts)
