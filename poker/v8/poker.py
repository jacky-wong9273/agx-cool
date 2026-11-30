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
a later wager on that street as `raise`. An aggressive all-in (one that
increases the street total) is recorded with that same bet/raise rule, never
as the token `allin`. The request vocabulary is different: `allin` stays in
`legal`, and the action class is still all-in. `allin` stays in `legal`
whenever the actor can commit remaining chips, including when `canRaise` is
false (cover jam or no reopen). A short shove, chips above the call and short
of a full min-raise, has `canRaise` true and lists `raise`; the sized class
stays off because `[minRaiseTo, maxRaiseTo)` is empty.
The old 6-way discrete buckets (0.5x / 1x / 2x pot / all-in) are superseded.
`deck` may be a 52-card list; otherwise the hand is shuffled from `rng`.
`Hand.clone` copies a decision so a search can branch without re-dealing.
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


class Hand:
    """One 6-max (or 4- or 5-seat) hand. `clone` branches at a decision.

    Training omits `stacks`, so every hand starts at STACK. A passed deck is
    copied and dealt from the end, the same order as `list.pop`.
    """

    def __init__(self, n, button, rng, stacks=None, deck=None):
        if n not in POS:
            raise ValueError('table must be 4, 5, or 6 seats')
        if deck is None:
            self.deck = new_deck(rng)
        else:
            self.deck = [int(c) for c in deck]
            if len(self.deck) != 52 or len(set(self.deck)) != 52:
                raise ValueError('deck must be 52 unique cards')
            if any(c < 0 or c > 51 for c in self.deck):
                raise ValueError('deck cards must be 0..51')
        self.n = n
        self.button = button
        self.hole = [[self.deck.pop(), self.deck.pop()] for _ in range(n)]
        self.board = []
        self.stack = [STACK] * n if stacks is None else [int(x) for x in stacks]
        if len(self.stack) != n:
            raise ValueError('stacks length must equal seat count')
        self.initial = list(self.stack)
        self.bet = [0] * n
        self.inv = [0] * n
        self.state = ['in'] * n
        self.acts = []
        self.illegal = 0
        self.sbs = (button + 1) % n
        self.bbs = (button + 2) % n
        self._put(self.sbs, SB)
        self._put(self.bbs, BB)
        self.st = 0
        self.street_ready = False
        self.ptr = 0
        self.curbet = 0
        self.last_raise = BB
        self.raise_ok = [True] * n
        self.pending = set()
        self.awaiting = False
        self.done = False
        self.delta = None
        self._names = POS[n]
        self._streets = ['preflop', 'flop', 'turn', 'river']

    def clone(self):
        other = Hand.__new__(Hand)
        other.deck = list(self.deck)
        other.n = self.n
        other.button = self.button
        other.hole = [list(cards) for cards in self.hole]
        other.board = list(self.board)
        other.stack = list(self.stack)
        other.initial = list(self.initial)
        other.bet = list(self.bet)
        other.inv = list(self.inv)
        other.state = list(self.state)
        other.acts = [dict(act) for act in self.acts]
        other.illegal = self.illegal
        other.sbs = self.sbs
        other.bbs = self.bbs
        other.st = self.st
        other.street_ready = self.street_ready
        other.ptr = self.ptr
        other.curbet = self.curbet
        other.last_raise = self.last_raise
        other.raise_ok = list(self.raise_ok)
        other.pending = set(self.pending)
        other.awaiting = self.awaiting
        other.done = self.done
        other.delta = None if self.delta is None else list(self.delta)
        other._names = self._names
        other._streets = self._streets
        return other

    def _put(self, seat, to):
        amt = int(to) - self.bet[seat]
        if amt < 0 or amt > self.stack[seat]:
            raise RuntimeError((seat, to, self.bet[seat], self.stack[seat]))
        self.stack[seat] -= amt
        self.bet[seat] = int(to)
        self.inv[seat] += amt
        if self.stack[seat] == 0:
            self.state[seat] = 'allin'
        if self.stack[seat] + self.inv[seat] != self.initial[seat]:
            raise RuntimeError('chip leak')

    def _live(self):
        return [s for s in range(self.n) if self.state[s] != 'folded']

    def _pos(self, seat):
        return self._names[(seat - self.button) % self.n]

    def _open_street(self):
        self.street_ready = True
        if self.st > 0:
            if self.st == 1:
                self.board += [self.deck.pop(), self.deck.pop(), self.deck.pop()]
            else:
                self.board.append(self.deck.pop())
            for seat in range(self.n):
                self.bet[seat] = 0
            self.curbet, self.last_raise = 0, BB
            self.ptr = (self.button + 1) % self.n
        else:
            self.curbet, self.last_raise = BB, BB
            self.ptr = (self.bbs + 1) % self.n
        self.raise_ok = [True] * self.n
        self.pending = {s for s in range(self.n) if self.state[s] == 'in'}

    def _showdown(self):
        lv = self._live()
        while len(self.board) < 5 and len(lv) > 1:
            self.board.append(self.deck.pop())
        pay = [0] * self.n
        if len(lv) == 1:
            pay[lv[0]] = sum(self.inv)
        else:
            score = {s: eval7(self.hole[s] + self.board) for s in lv}
            levels = sorted({x for x in self.inv if x > 0})
            prev = 0
            for level in levels:
                contrib = [s for s in range(self.n) if self.inv[s] >= level]
                amount = (level - prev) * len(contrib)
                prev = level
                elig = [s for s in contrib if self.state[s] != 'folded']
                if not elig:
                    elig = [max(lv, key=lambda q: self.inv[q])]
                best = max(score[s] for s in elig)
                win = [s for s in elig if score[s] == best]
                win.sort(key=lambda q: (q - self.button - 1) % self.n)
                share, rem = divmod(amount, len(win))
                for i, winner in enumerate(win):
                    pay[winner] += share + (1 if i < rem else 0)
        self.delta = [pay[s] - self.inv[s] for s in range(self.n)]
        assert sum(self.delta) == 0 and self.illegal == 0, (self.delta, self.illegal)
        self.done = True
        self.awaiting = False

    def _end_street(self):
        self.pending.clear()
        self.st += 1
        self.street_ready = False

    def _walk(self):
        while not self.done:
            if self.st >= 4 or len(self._live()) <= 1:
                self._showdown()
                return
            if not self.street_ready:
                self._open_street()
            while True:
                if not self.pending:
                    self._end_street()
                    break
                if len(self._live()) <= 1:
                    self._end_street()
                    break
                ins = [s for s in range(self.n) if self.state[s] == 'in']
                if len(ins) == 1 and self.curbet - self.bet[ins[0]] <= 0:
                    self._end_street()
                    break
                if self.ptr not in self.pending:
                    self.ptr = (self.ptr + 1) % self.n
                    continue
                return

    def decision(self):
        """Return (seat, view, mask), or None when the hand is over."""
        if self.done:
            return None
        if not self.awaiting:
            self._walk()
            if self.done:
                return None
            self.awaiting = True
        return self._node()

    def _node(self):
        s = self.ptr
        to_call = min(self.curbet - self.bet[s], self.stack[s])
        ins = [q for q in range(self.n) if self.state[q] == 'in']
        labels = observation_labels(
            self.stack[s], self.bet[s], to_call, self.curbet, self.last_raise,
            self.raise_ok[s], len(ins) - 1,
        )
        can_allin = self.stack[s] > 0
        mask = [False] * NA
        mask[CHECK_CALL] = True
        mask[FOLD] = to_call > 0
        mask[ALLIN] = can_allin
        mask[RAISE] = labels['sized_ok']
        view = {
            'seat': s, 'street': self._streets[self.st], 'button': self.button,
            'pot': sum(self.inv), 'level': {'sb': SB, 'bb': BB}, 'startingStack': STACK,
            'me': {
                'seat': s, 'cards': [cs(c) for c in self.hole[s]], 'stack': self.stack[s],
                'bet': self.bet[s], 'invested': self.inv[s], 'position': self._pos(s),
            },
            'board': [cs(c) for c in self.board],
            'players': [{
                'seat': q, 'stack': self.stack[q], 'bet': self.bet[q], 'invested': self.inv[q],
                'state': self.state[q], 'position': self._pos(q),
            } for q in range(self.n)],
            'actions': self.acts, 'toCall': to_call,
            'minRaiseTo': labels['minRaiseTo'], 'maxRaiseTo': labels['maxRaiseTo'],
            'canRaise': labels['canRaise'], 'legal': labels['legal'],
        }
        return s, view, mask

    def apply(self, action):
        if not self.awaiting:
            raise RuntimeError('no decision is waiting')
        seat, view, mask = self._node()
        cls, to, fault = decode_action(action, mask, view['minRaiseTo'], view['maxRaiseTo'])
        if fault:
            self.illegal += 1
        street = self._streets[self.st]
        if cls == FOLD:
            self.state[seat] = 'folded'
            self.acts.append({'seat': seat, 'street': street, 'type': 'fold', 'to': self.bet[seat]})
        elif cls == CHECK_CALL:
            if view['toCall'] > 0:
                self._put(seat, self.bet[seat] + view['toCall'])
                self.acts.append({'seat': seat, 'street': street, 'type': 'call', 'to': self.bet[seat]})
            else:
                self.acts.append({'seat': seat, 'street': street, 'type': 'check', 'to': self.bet[seat]})
        else:
            if cls == ALLIN:
                to = view['maxRaiseTo']
            if to <= self.curbet:
                # All-in that only completes the call. Same chips as call.
                # Do not reopen and do not put matched players back in pending.
                self._put(seat, self.bet[seat] + view['toCall'])
                self.acts.append({'seat': seat, 'street': street, 'type': 'call', 'to': self.bet[seat]})
            else:
                # Action-log vocabulary, not the request. Sealed traces record a
                # postflop open as bet and a later wager as raise. An aggressive
                # all-in uses that same rule. legal still lists allin, and the
                # class returned to the table is still all-in.
                typ = 'raise' if self.curbet > 0 else 'bet'
                self._put(seat, to)
                self.acts.append({'seat': seat, 'street': street, 'type': typ, 'to': to})
                size = to - self.curbet
                if size >= self.last_raise:
                    self.last_raise = size
                    for other in range(self.n):
                        if other != seat:
                            self.raise_ok[other] = True
                self.curbet = to
                for other in range(self.n):
                    if other != seat and self.state[other] == 'in':
                        self.pending.add(other)
        self.pending.discard(seat)
        self.raise_ok[seat] = False
        self.ptr = (self.ptr + 1) % self.n
        self.awaiting = False


def play_hand(n, button, rng, stacks=None, deck=None):
    hand = Hand(n, button, rng, stacks=stacks, deck=deck)
    node = hand.decision()
    while node is not None:
        action = yield node
        hand.apply(action)
        node = hand.decision()
    return hand.delta
