import random
from poker import play_hand, STACK, decode_action, sample_action, FOLD, CHECK_CALL, RAISE, ALLIN
from sizing import class_mask


def finish(g, mask, limit=800):
    steps = 0
    try:
        while True:
            steps += 1
            assert steps < limit, 'hand did not end'
            ai = ALLIN if mask[ALLIN] else CHECK_CALL
            assert mask[ai]
            _, _, mask = g.send((ai, None))
    except StopIteration as e:
        assert sum(e.value) == 0
        return steps


def _play_random(g, rng, mask, view):
    return g.send(sample_action(rng, view, mask))


def test_allin_when_canraise_false():
    """Cover jam: live legal is fold/call/allin with canRaise false."""
    g = play_hand(6, 0, random.Random(1))
    seat, view, mask = next(g)
    assert seat == 3 and view['me']['position'] == 'UTG'
    assert view['canRaise'] is True and 'allin' in view['legal'] and mask[ALLIN]
    assert 'raise' in view['legal'] and mask[RAISE]
    assert len(mask) == 4
    seat, view, mask = g.send((ALLIN, None))
    # Request class is all-in. The action log uses the bet/raise vocabulary.
    # Preflop the blind is already in, so a shove is raise to the stack total.
    logged = view['actions'][-1]
    assert logged['type'] == 'raise' and logged['to'] == 10000 and logged['street'] == 'preflop'
    assert view['me']['position'] == 'HJ'
    assert view['canRaise'] is False
    assert view['legal'] == ['fold', 'call', 'allin']
    assert view['me']['stack'] == view['toCall']
    assert mask[ALLIN] and mask[FOLD] and mask[CHECK_CALL]
    assert mask[RAISE] is False
    from features import featurize
    feats = featurize(view)
    assert len(feats) == 120
    assert list(feats[-5:]) == [1.0, 0.0, 1.0, 0.0, 1.0]
    finish(g, mask)


def test_short_allin_and_no_reopen():
    """Chips above the call, short of a full min-raise, then no reopen.

    Sealed train rows in this shape set canRaise true and list raise.
    The sized class stays off: the interval is empty. The shove still
    does not reopen the previous raiser.
    """
    stacks = [10000, 10000, 10000, 10000, 700, 10000]
    g = play_hand(6, 0, random.Random(3), stacks=stacks)
    seat, view, mask = next(g)
    assert seat == 3 and view['canRaise'] is True
    # 2x pot is a full raise (to 600). HJ then has 700 behind a bet of 600.
    # curbet 100 + 2 * (pot 150 + toCall 100) = 600.
    assert view['pot'] == 150 and view['toCall'] == 100
    seat, view, mask = g.send((RAISE, 600))
    assert seat == 4
    assert view['canRaise'] is True
    assert view['me']['stack'] > view['toCall'] > 0
    assert view['minRaiseTo'] == view['maxRaiseTo']
    assert view['legal'] == ['fold', 'call', 'raise', 'allin']
    assert 'bet' not in view['legal']
    assert mask[ALLIN] and not mask[RAISE]
    seat, view, mask = g.send((ALLIN, None))
    # HJ's shove is short of a min-raise, so UTG does not regain a sized raise.
    guard = 0
    while seat != 3:
        guard += 1
        assert guard < 12
        assert mask[FOLD]
        seat, view, mask = g.send((FOLD, None))
    assert view['me']['position'] == 'UTG'
    assert view['canRaise'] is False
    assert view['me']['stack'] > view['toCall'] > 0
    assert 'allin' in view['legal'] and 'raise' not in view['legal'] and 'bet' not in view['legal']
    assert mask[ALLIN] and not mask[RAISE]
    finish(g, mask)


def test_unopened_flop_legal_raise_log_bet():
    """Decision legal list says raise. The action log records the open as bet."""
    g = play_hand(6, 0, random.Random(0))
    seat, view, mask = next(g)
    assert view['street'] == 'preflop' and seat == 3
    for _ in range(5):
        assert view['toCall'] > 0 and mask[CHECK_CALL]
        seat, view, mask = g.send((CHECK_CALL, None))
    assert view['street'] == 'preflop' and view['toCall'] == 0 and view['me']['position'] == 'BB'
    seat, view, mask = g.send((CHECK_CALL, None))
    assert view['street'] == 'flop' and view['toCall'] == 0
    assert view['legal'] == ['check', 'raise', 'allin']
    assert 'bet' not in view['legal'] and mask[RAISE]
    opened = view['minRaiseTo']
    seat, view, mask = g.send((RAISE, opened))
    last = view['actions'][-1]
    assert last['street'] == 'flop' and last['type'] == 'bet' and last['to'] == opened
    finish(g, mask)


def test_unopened_allin_logs_bet():
    """A flop shove is an all-in request and a bet in the action log."""
    g = play_hand(6, 0, random.Random(0))
    _, view, mask = next(g)
    for _ in range(5):
        _, view, mask = g.send((CHECK_CALL, None))
    _, view, mask = g.send((CHECK_CALL, None))
    assert view['street'] == 'flop' and view['toCall'] == 0
    assert view['legal'] == ['check', 'raise', 'allin']
    _, view, mask = g.send((ALLIN, None))
    last = view['actions'][-1]
    assert last['type'] == 'bet' and last['street'] == 'flop' and last['to'] == 9900
    finish(g, mask)


def test_calloff_allin_is_zero_sum():
    g = play_hand(6, 2, random.Random(2))
    _, view, mask = next(g)
    assert view['canRaise'] is True
    _, view, mask = g.send((ALLIN, None))
    assert view['canRaise'] is False and 'allin' in view['legal']
    # Completing the call with the all-in head must not reopen the bet.
    finish(g, mask)


def test_sized_raise_is_applied_and_clamped():
    g = play_hand(6, 0, random.Random(1))
    _, view, mask = next(g)
    assert mask[RAISE] and view['minRaiseTo'] == 200
    _, nxt, mask = g.send((RAISE, 275))
    last = nxt['actions'][-1]
    assert last['type'] == 'raise' and last['to'] == 275
    assert nxt['toCall'] > 0
    finish(g, mask)

    g = play_hand(6, 0, random.Random(1))
    _, view, mask = next(g)
    _, nxt, mask = g.send((RAISE, 10 ** 9))
    assert nxt['actions'][-1]['to'] == view['maxRaiseTo'] - 1
    finish(g, mask)

    g = play_hand(6, 0, random.Random(4))
    _, view, mask = next(g)
    _, nxt, mask = g.send((RAISE, 1))
    assert nxt['actions'][-1]['to'] == view['minRaiseTo']
    finish(g, mask)


def test_illegal_class_faults():
    g = play_hand(6, 0, random.Random(1))
    _, _, mask = next(g)
    saw = False
    try:
        while True:
            if not saw:
                _, _, mask = g.send((7, None))
                saw = True
            else:
                _, _, mask = g.send((CHECK_CALL, None))
    except AssertionError:
        return
    raise AssertionError('illegal class must fail the hand')


def test_foldout_chip_delta_and_reset():
    """Everyone folds to the BB: chip delta is the blinds, then the next hand is 100bb again."""
    g = play_hand(6, 0, random.Random(0))
    _, _, mask = next(g)
    try:
        while True:
            _, _, mask = g.send((FOLD, None) if mask[FOLD] else (CHECK_CALL, None))
    except StopIteration as e:
        assert e.value == [0, -50, 50, 0, 0, 0], e.value
        assert sum(e.value) == 0
    g2 = play_hand(6, 1, random.Random(1))
    _, view, _ = next(g2)
    assert view['startingStack'] == STACK == 10000
    assert view['level'] == {'sb': 50, 'bb': 100}
    for p in view['players']:
        assert p['stack'] + p['invested'] == 10000


def test_decode_clamps_without_fault():
    mask = [True, True, True, True]
    cls, to, fault = decode_action((RAISE, 50), mask, 200, 10000)
    assert (cls, to, fault) == (RAISE, 200, False)
    cls, to, fault = decode_action((RAISE, 999999), mask, 200, 10000)
    assert (cls, to, fault) == (RAISE, 9999, False)
    cls, to, fault = decode_action(5, mask, 200, 10000)
    assert fault and cls == CHECK_CALL


def run(n, hands=20000):
    rng = random.Random(n)
    cover = 0
    unopened = 0
    for i in range(hands):
        g = play_hand(n, i % n, rng)
        try:
            _, view, mask = next(g)
            while True:
                assert view['startingStack'] == 10000
                assert len(mask) == 4
                assert mask[CHECK_CALL] and (mask[FOLD] == (view['toCall'] > 0))
                assert ('allin' in view['legal']) == bool(mask[ALLIN])
                if view['me']['stack'] > 0:
                    assert mask[ALLIN] and 'allin' in view['legal']
                for p in view['players']:
                    assert p['stack'] + p['invested'] == 10000
                assert 'bet' not in view['legal']
                if not view['canRaise']:
                    assert mask[RAISE] is False
                    assert 'raise' not in view['legal']
                    if 'allin' in view['legal'] and view['toCall'] > 0:
                        cover += 1
                else:
                    assert 'raise' in view['legal']
                    if view['minRaiseTo'] <= view['maxRaiseTo'] - 1:
                        assert mask[RAISE]
                    else:
                        assert mask[RAISE] is False
                if view['street'] != 'preflop' and view['toCall'] == 0 and view['canRaise']:
                    assert view['legal'] == ['check', 'raise', 'allin']
                    unopened += 1
                assert class_mask(view) == mask
                _, view, mask = _play_random(g, rng, mask, view)
        except StopIteration as e:
            assert sum(e.value) == 0
            assert all(isinstance(d, int) for d in e.value)
    assert cover > 0, 'never saw an all-in with canRaise false'
    assert unopened > 0, 'never saw an unopened postflop street'
    return cover


if __name__ == '__main__':
    test_allin_when_canraise_false()
    test_short_allin_and_no_reopen()
    test_unopened_flop_legal_raise_log_bet()
    test_unopened_allin_logs_bet()
    test_calloff_allin_is_zero_sum()
    test_sized_raise_is_applied_and_clamped()
    test_illegal_class_faults()
    test_foldout_chip_delta_and_reset()
    test_decode_clamps_without_fault()
    counts = {n: run(n) for n in (4, 6)}
    print('engine ok: zero-sum, 100bb reset, masks consistent, no illegal (4 and 6 seats, 20k hands each)')
    print('allin with canRaise false:', counts)
