"""Lockstep-friendly NLHE engine for poker-4.x (rsi-poker-4.1 style).
Blinds 50/100, no ante, stacks reset to 10000 (100bb) every hand, no raise cap.
Tip-bound table is 6-max (BTN/SB/BB/UTG/HJ/CO). 4- and 5-seat tables remain
available for research and are off the live tip path.
`play_hand` is a generator: it yields (seat, view, mask) and receives an action.
An action is an int class or (class, raise_to). Classes are ACTIONS:
fold, check/call, raise/bet, allin. A sized raise carries the street-total
`raise_to` in chips; values outside [minRaiseTo, maxRaiseTo-1] are clamped
(not a fault). It returns the per-seat chip delta (pay - invested).
Views follow the sealed observation contract (cards as 'As', raise targets
are street totals). `legal` lists fold / check / call / raise / allin and does
not list `bet`: an unopened postflop street is still `raise`. The action log
is a second vocabulary. A postflop street-open is recorded there as `bet`, and
a later wager on that street as `raise`. `allin` stays in `legal` whenever the
actor can commit remaining chips, including when `canRaise` is false (cover
jam or no reopen). A short shove, chips above the call and short of a full
min-raise, has `canRaise` true and lists `raise`; the sized class stays off
because `[minRaiseTo, maxRaiseTo)` is empty.
The old 6-way discrete buckets (0.5x / 1x / 2x pot / all-in) are superseded.
"""
RANKS = '23456789TJQKA'
SUITS = 'shdc'
SB, BB, STACK = 50, 100, 10000
POS = {4: ['BTN', 'SB', 'BB', 'UTG'], 5: ['BTN', 'SB', 'BB', 'UTG', 'CO'],
       6: ['BTN', 'SB', 'BB', 'UTG', 'HJ', 'CO']}
# 4-way class. Sized raises are continuous; all-in is its own class.
FOLD, CHECK_CALL, RAISE, ALLIN = 0, 1, 2, 3
ACTIONS = ['fold', 'check_call', 'raise', 'allin']
NA = len(ACTIONS)


def decode_action(a, mask, min_to, max_to):
    """Return (cls, raise_to, fault).

    Illegal class -> fault, and a legal fallback (check/call, else fold).
    A legal sized raise with raise_to outside [min_to, max_to - 1] is clamped
    and is not a fault. All-in ignores raise_to and ships the remaining stack.
    """
    fault = False
    to = None
    if isinstance(a, tuple) and len(a) == 2 and isinstance(a[0], int) and not isinstance(a[0], bool):
        cls, to = a
    elif isinstance(a, int) and not isinstance(a, bool):
        cls = a
    else:
        cls, fault = -1, True
    if not isinstance(cls, int) or isinstance(cls, bool) or cls < 0 or cls >= NA or not mask[cls]:
        fault = True
        cls = CHECK_CALL if mask[CHECK_CALL] else FOLD
        to = None
    if cls == RAISE:
        hi = max_to - 1
        if hi < min_to or not mask[RAISE]:
            fault = True
            cls = CHECK_CALL if mask[CHECK_CALL] else FOLD
            to = None
        else:
            if to is None:
                to = min_to
            else:
                to = int(to)
                if to < min_to:
                    to = min_to
                elif to > hi:
                    to = hi
    return cls, to, fault


def sample_action(rng, view, mask):
    """Uniform over legal classes. Sized raises draw an integer in range."""
    legal = [j for j, on in enumerate(mask) if on]
    cls = rng.choice(legal)
    if cls == RAISE:
        return (RAISE, rng.randint(int(view['minRaiseTo']), int(view['maxRaiseTo']) - 1))
    return (cls, None)


def cs(c):
    return RANKS[c % 13] + SUITS[c // 13]


def _straight_high(pres):
    for hi in range(12, 3, -1):
        if all(pres[r] for r in range(hi - 4, hi + 1)):
            return hi
    if pres[12] and pres[0] and pres[1] and pres[2] and pres[3]:
        return 3
    return -1


def _pack(cat, ks):
    v = cat
    for k in ks[:5]:
        v = v * 16 + k
    for _ in range(5 - len(ks[:5])):
        v = v * 16
    return v


def eval7(cards):
    """cards: ints 0..51 (>=5). Returns int, larger = better."""
    rc = [0] * 13
    sc = [[] for _ in range(4)]
    for c in cards:
        rc[c % 13] += 1
        sc[c // 13].append(c % 13)
    pres = [x > 0 for x in rc]
    for s in sc:
        if len(s) >= 5:
            p = [False] * 13
            for r in s:
                p[r] = True
            h = _straight_high(p)
            if h >= 0:
                return _pack(8, [h])
    quads = [r for r in range(12, -1, -1) if rc[r] == 4]
    trips = [r for r in range(12, -1, -1) if rc[r] == 3]
    pairs = [r for r in range(12, -1, -1) if rc[r] == 2]
    if quads:
        k = max(r for r in range(13) if rc[r] > 0 and r != quads[0])
        return _pack(7, [quads[0], k])
    if trips and (len(trips) > 1 or pairs):
        p = max(trips[1:] + pairs)
        return _pack(6, [trips[0], p])
    for s in sc:
        if len(s) >= 5:
            return _pack(5, sorted(s, reverse=True)[:5])
    h = _straight_high(pres)
    if h >= 0:
        return _pack(4, [h])
    singles = [r for r in range(12, -1, -1) if rc[r] == 1]
    if trips:
        return _pack(3, [trips[0]] + singles[:2])
    if len(pairs) >= 2:
        rest = sorted([r for r in range(13) if rc[r] > 0 and r not in pairs[:2]], reverse=True)
        return _pack(2, pairs[:2] + rest[:1])
    if pairs:
        return _pack(1, [pairs[0]] + singles[:3])
    return _pack(0, singles[:5])


def observation_labels(stack_s, bet_s, to_call, curbet, last_raise, raise_ok_s, others_in):
    """Legal list and canRaise for one seat. Does not move chips.

    minRaiseTo and maxRaiseTo are the same totals as before:
    min(curbet + last_raise, bet + stack) and bet + stack.

    canRaise follows the sealed train observations. It is true when this seat
    can commit more than the call, another player is still in, and the bet
    may be reopened. That includes a shove that cannot complete a full
    min-raise. A cover jam (stack <= to_call) and a no-reopen spot stay false.

    The legal list names the sized action `raise` and never `bet`. The action
    log is not this list: play_hand still records a postflop open as `bet`.

    The sized raise class is on only when an integer street-total sits in
    [minRaiseTo, maxRaiseTo). An empty interval keeps that class off.
    """
    max_to = bet_s + stack_s
    full_min = curbet + last_raise
    can_raise = bool(raise_ok_s and others_in >= 1 and stack_s > to_call)
    min_to = min(full_min, max_to)
    sized_ok = can_raise and min_to <= max_to - 1
    legal = ['fold', 'call'] if to_call > 0 else ['check']
    if can_raise:
        legal.append('raise')
    if stack_s > 0:
        legal.append('allin')
    return {
        'canRaise': can_raise,
        'minRaiseTo': min_to,
        'maxRaiseTo': max_to,
        'legal': legal,
        'sized_ok': sized_ok,
    }


def new_deck(rng):
    d = list(range(52))
    rng.shuffle(d)
    return d


def play_hand(n, button, rng, stacks=None):
    deck = new_deck(rng)
    hole = [[deck.pop(), deck.pop()] for _ in range(n)]
    board = []
    stack = [STACK] * n if stacks is None else [int(x) for x in stacks]
    if len(stack) != n:
        raise ValueError('stacks length must equal seat count')
    # Hard reset: caller-supplied stacks are a test hook. Training omits them,
    # so every hand starts at STACK (100bb) with no chip carry.
    initial = list(stack)
    bet = [0] * n
    inv = [0] * n
    state = ['in'] * n
    acts = []
    names = POS[n]
    pos = lambda s: names[(s - button) % n]
    street_names = ['preflop', 'flop', 'turn', 'river']
    illegal = 0

    def put(s, to):
        amt = int(to) - bet[s]
        if amt < 0 or amt > stack[s]:
            raise RuntimeError((s, to, bet[s], stack[s]))
        stack[s] -= amt
        bet[s] = int(to)
        inv[s] += amt
        if stack[s] == 0:
            state[s] = 'allin'
        if stack[s] + inv[s] != initial[s]:
            raise RuntimeError('chip leak')

    sbs, bbs = (button + 1) % n, (button + 2) % n
    put(sbs, SB)
    put(bbs, BB)
    live = lambda: [s for s in range(n) if state[s] != 'folded']
    for st in range(4):
        if len(live()) <= 1:
            break
        if st > 0:
            if st == 1:
                board += [deck.pop(), deck.pop(), deck.pop()]
            else:
                board.append(deck.pop())
            bet = [0] * n if False else bet
            for s in range(n):
                bet[s] = 0
            curbet, last_raise = 0, BB
            ptr = (button + 1) % n
        else:
            curbet, last_raise = BB, BB
            ptr = (bbs + 1) % n
        raise_ok = [True] * n
        pending = {s for s in range(n) if state[s] == 'in'}
        while pending:
            ins = [s for s in range(n) if state[s] == 'in']
            if len(live()) <= 1:
                break
            if len(ins) == 1 and curbet - bet[ins[0]] <= 0:
                break
            if ptr not in pending:
                ptr = (ptr + 1) % n
                continue
            s = ptr
            to_call = min(curbet - bet[s], stack[s])
            others_in = len(ins) - 1
            labels = observation_labels(
                stack[s], bet[s], to_call, curbet, last_raise, raise_ok[s], others_in,
            )
            can_raise = labels['canRaise']
            min_to = labels['minRaiseTo']
            max_to = labels['maxRaiseTo']
            legal = labels['legal']
            sized_ok = labels['sized_ok']
            # allin stays selectable with chips left when canRaise is false
            # (cover jam, no reopen). A short shove is canRaise true above.
            can_allin = stack[s] > 0
            pot = sum(inv)
            mask = [False] * NA
            mask[CHECK_CALL] = True
            mask[FOLD] = to_call > 0
            mask[ALLIN] = can_allin
            mask[RAISE] = sized_ok
            view = {
                'seat': s, 'street': street_names[st], 'button': button, 'pot': pot,
                'level': {'sb': SB, 'bb': BB}, 'startingStack': STACK,
                'me': {'seat': s, 'cards': [cs(c) for c in hole[s]], 'stack': stack[s],
                       'bet': bet[s], 'invested': inv[s], 'position': pos(s)},
                'board': [cs(c) for c in board],
                'players': [{'seat': q, 'stack': stack[q], 'bet': bet[q], 'invested': inv[q],
                             'state': state[q], 'position': pos(q)} for q in range(n)],
                'actions': acts, 'toCall': to_call, 'minRaiseTo': min_to, 'maxRaiseTo': max_to,
                'canRaise': can_raise, 'legal': legal,
            }
            a = yield s, view, mask
            cls, to, fault = decode_action(a, mask, min_to, max_to)
            if fault:
                illegal += 1
            street = street_names[st]
            if cls == FOLD:
                state[s] = 'folded'
                acts.append({'seat': s, 'street': street, 'type': 'fold', 'to': bet[s]})
            elif cls == CHECK_CALL:
                if to_call > 0:
                    put(s, bet[s] + to_call)
                    acts.append({'seat': s, 'street': street, 'type': 'call', 'to': bet[s]})
                else:
                    acts.append({'seat': s, 'street': street, 'type': 'check', 'to': bet[s]})
            else:
                if cls == ALLIN:
                    to = max_to
                if to <= curbet:
                    # All-in that only completes the call. Same chips as call;
                    # do not reopen and do not put matched players back in pending.
                    put(s, bet[s] + to_call)
                    acts.append({'seat': s, 'street': street, 'type': 'call', 'to': bet[s]})
                else:
                    # Action-log vocabulary, not the legal list. Sealed traces
                    # record a postflop open as bet and a later wager as raise.
                    # The all-in class keeps the name allin here. Traces do not
                    # use that token in actions[]; legal still lists it.
                    typ = 'allin' if cls == ALLIN else ('raise' if curbet > 0 else 'bet')
                    put(s, to)
                    acts.append({'seat': s, 'street': street, 'type': typ, 'to': to})
                    size = to - curbet
                    if size >= last_raise:
                        last_raise = size
                        for o in range(n):
                            if o != s:
                                raise_ok[o] = True
                    curbet = to
                    for o in range(n):
                        if o != s and state[o] == 'in':
                            pending.add(o)
            pending.discard(s)
            raise_ok[s] = False
            ptr = (ptr + 1) % n
    # showdown / payout
    lv = live()
    while len(board) < 5 and len(lv) > 1:
        board.append(deck.pop())
    pay = [0] * n
    if len(lv) == 1:
        pay[lv[0]] = sum(inv)
    else:
        score = {s: eval7(hole[s] + board) for s in lv}
        levels = sorted({x for x in inv if x > 0})
        prev = 0
        for L in levels:
            contrib = [s for s in range(n) if inv[s] >= L]
            amount = (L - prev) * len(contrib)
            prev = L
            elig = [s for s in contrib if state[s] != 'folded']
            if not elig:
                elig = [max(lv, key=lambda q: inv[q])]
            best = max(score[s] for s in elig)
            win = [s for s in elig if score[s] == best]
            win.sort(key=lambda q: (q - button - 1) % n)
            share, rem = divmod(amount, len(win))
            for i, w in enumerate(win):
                pay[w] += share + (1 if i < rem else 0)
    delta = [pay[s] - inv[s] for s in range(n)]
    assert sum(delta) == 0 and illegal == 0, (delta, illegal)
    return delta
