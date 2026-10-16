"""Lockstep-friendly NLHE engine for poker-4.x (rsi-poker-4.1 style).
Blinds 50/100, no ante, stacks reset to 10000 every hand, no raise cap.
Tip-bound table is 6-max (BTN/SB/BB/UTG/HJ/CO). 4- and 5-seat tables remain
available for research and are off the live tip path.
`play_hand` is a generator: it yields (seat, view, mask) and receives an action
index (see ACTIONS); it returns the per-seat chip delta list.
Views follow the platform observation contract (cards as 'As', legal as
['fold','check','call','bet','raise','allin'], raise targets are street totals).
`allin` is legal whenever the actor can commit remaining chips, including when
`canRaise` is false (cover jam, short all-in, or no reopen).
"""
RANKS = '23456789TJQKA'
SUITS = 'shdc'
SB, BB, STACK = 50, 100, 10000
POS = {4: ['BTN', 'SB', 'BB', 'UTG'], 5: ['BTN', 'SB', 'BB', 'UTG', 'CO'],
       6: ['BTN', 'SB', 'BB', 'UTG', 'HJ', 'CO']}
# abstract action space (6 heads)
ACTIONS = ['fold', 'check_call', 'raise_0.5pot', 'raise_1pot', 'raise_2pot', 'allin']
RAISE_FRAC = {2: 0.5, 3: 1.0, 4: 2.0}
NA = len(ACTIONS)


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


def new_deck(rng):
    d = list(range(52))
    rng.shuffle(d)
    return d


def play_hand(n, button, rng, stacks=None):
    deck = new_deck(rng)
    hole = [[deck.pop(), deck.pop()] for _ in range(n)]
    board = []
    stack = [STACK] * n if stacks is None else list(stacks)
    if len(stack) != n:
        raise ValueError('stacks length must equal seat count')
    bet = [0] * n
    inv = [0] * n
    state = ['in'] * n
    acts = []
    names = POS[n]
    pos = lambda s: names[(s - button) % n]
    street_names = ['preflop', 'flop', 'turn', 'river']
    illegal = 0

    def put(s, to):
        amt = to - bet[s]
        stack[s] -= amt
        bet[s] = to
        inv[s] += amt
        if stack[s] == 0:
            state[s] = 'allin'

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
            max_to = bet[s] + stack[s]
            full_min = curbet + last_raise
            # Sized raise only. A cover jam (stack == to_call), a shove short of
            # the min-raise, or a no-reopen spot leaves canRaise false.
            can_raise = (
                raise_ok[s]
                and others_in >= 1
                and stack[s] > to_call
                and max_to >= full_min
            )
            min_to = min(full_min, max_to)
            # Live legal lists allin with canRaise false whenever chips remain
            # (T30-style fold/call/allin; in-repo 191812ca has the same shape).
            can_allin = stack[s] > 0
            pot = sum(inv)
            mask = [False] * NA
            mask[1] = True
            mask[0] = to_call > 0
            mask[5] = can_allin
            targets = {}
            if can_raise:
                seen = set()
                for a, f in RAISE_FRAC.items():
                    t = int(curbet + f * (pot + to_call))
                    t = max(t, min_to)
                    if t < max_to and t not in seen:
                        seen.add(t)
                        mask[a] = True
                        targets[a] = t
            legal = (['fold', 'call'] if to_call > 0 else ['check'])
            if can_raise:
                legal += ['raise' if curbet > 0 else 'bet']
            if can_allin:
                legal.append('allin')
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
            if not mask[a]:
                illegal += 1
                a = 1 if mask[1] else 0
            street = street_names[st]
            if a == 0:
                state[s] = 'folded'
                acts.append({'seat': s, 'street': street, 'type': 'fold', 'to': bet[s]})
            elif a == 1:
                if to_call > 0:
                    put(s, bet[s] + to_call)
                    acts.append({'seat': s, 'street': street, 'type': 'call', 'to': bet[s]})
                else:
                    acts.append({'seat': s, 'street': street, 'type': 'check', 'to': bet[s]})
            else:
                to = max_to if a == 5 else targets[a]
                if to <= curbet:
                    # All-in that only completes the call. Same chips as call;
                    # do not reopen and do not put matched players back in pending.
                    put(s, bet[s] + to_call)
                    acts.append({'seat': s, 'street': street, 'type': 'call', 'to': bet[s]})
                else:
                    typ = 'allin' if a == 5 else ('raise' if curbet > 0 else 'bet')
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
