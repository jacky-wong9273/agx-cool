"""Platform-view -> 120-float feature vector. Mirrored 1:1 by the JS in export_js.py.
The last component is allin∈legal (live can list allin while canRaise is false)."""
import numpy as np

RI = {c: i for i, c in enumerate('23456789TJQKA')}
SUITS = 'shdc'
POSN = ['BTN', 'SB', 'BB', 'UTG', 'HJ', 'CO']
MAXP = 6


def _straight(pres):  # pres: set of ranks 2..14 (14 also as 1)
    p = set(pres)
    if 14 in p:
        p.add(1)
    run = 0
    for r in range(1, 15):
        run = run + 1 if r in p else 0
        if run >= 5:
            return True
    return False


def made(view):
    cards = view['me']['cards'] + view['board']
    counts, suits = {}, {}
    for c in cards:
        r = RI[c[0]] + 2
        counts[r] = counts.get(r, 0) + 1
        suits.setdefault(c[1], []).append(r)
    groups = sorted(counts.values(), reverse=True)
    flush = next((v for v in suits.values() if len(v) >= 5), None)
    straight = _straight(counts.keys())
    cat = 0
    if flush and _straight(flush): cat = 8
    elif groups[0] == 4: cat = 7
    elif groups[0] == 3 and len(groups) > 1 and groups[1] >= 2: cat = 6
    elif flush: cat = 5
    elif straight: cat = 4
    elif groups[0] == 3: cat = 3
    elif groups[0] == 2 and len(groups) > 1 and groups[1] == 2: cat = 2
    elif groups[0] == 2: cat = 1
    br = [RI[c[0]] + 2 for c in view['board']]
    hr = [RI[c[0]] + 2 for c in view['me']['cards']]
    pocket = hr[0] == hr[1]
    top = max(br) if br else 0
    uses = pocket or any(r in br for r in hr)
    toppair = uses and ((top in hr) or (pocket and hr[0] > top))
    fd = any(len(v) == 4 and any(c[1] == s for c in view['me']['cards']) for s, v in suits.items())
    pres = set(counts.keys())
    if 14 in pres: pres.add(1)
    sd = any(sum(1 for r in range(a, a + 5) if r in pres) == 4 for a in range(1, 11))
    return cat, uses, toppair, fd, sd and not straight


def preflop_score(view):
    a, b = [RI[c[0]] + 2 for c in view['me']['cards']]
    hi, lo = max(a, b), min(a, b)
    base = {14: 10, 13: 8, 12: 7, 11: 6}.get(hi, hi / 2)
    if a == b:
        return max(5, base * 2)
    gap = hi - lo - 1
    pen = 0 if gap <= 0 else {1: 1, 2: 2, 3: 4}.get(gap, 5)
    suited = 2 if view['me']['cards'][0][1] == view['me']['cards'][1][1] else 0
    return base + suited - pen + (1 if gap <= 1 and hi < 12 else 0)


STREETS = ['preflop', 'flop', 'turn', 'river']


def featurize(v):
    me = v['me']
    f = []
    a, b = [RI[c[0]] for c in me['cards']]
    hi, lo = max(a, b), min(a, b)
    oh = [0.0] * 26
    oh[hi] = 1.0
    oh[13 + lo] = 1.0
    f += oh
    f.append(1.0 if me['cards'][0][1] == me['cards'][1][1] else 0.0)
    f.append(1.0 if a == b else 0.0)
    f.append(preflop_score(v) / 20.0)
    rc, sc = [0.0] * 13, [0.0] * 4
    for c in v['board']:
        rc[RI[c[0]]] += 0.25
        sc[SUITS.index(c[1])] += 0.2
    f += rc + sc
    cat, uses, tp, fd, sd = made(v)
    cf = [0.0] * 9
    cf[cat] = 1.0
    f += cf + [float(uses), float(tp), float(fd), float(sd)]
    st = STREETS.index(v['street'])
    sf = [0.0] * 4
    sf[st] = 1.0
    f += sf
    pot, tc = v['pot'], v['toCall']
    nact = sum(1 for p in v['players'] if p['state'] != 'folded')
    f += [pot / 10000.0, tc / 10000.0, tc / max(1.0, pot + tc), me['stack'] / 10000.0,
          me['bet'] / 10000.0, me['invested'] / 10000.0,
          min(me['stack'] / max(1.0, pot), 20.0) / 20.0, v['minRaiseTo'] / 10000.0,
          1.0 if v['canRaise'] else 0.0, nact / 6.0]
    pf = [0.0] * MAXP
    pf[POSN.index(me['position'])] = 1.0
    f += pf
    n = len(v['players'])
    seat = v['seat']
    for k in range(1, MAXP):
        if k < n:
            p = v['players'][(seat + k) % n]
            f += [p['stack'] / 10000.0, p['bet'] / 10000.0, p['invested'] / 10000.0,
                  float(p['state'] == 'in'), float(p['state'] == 'folded'), float(p['state'] == 'allin')]
        else:
            f += [0.0] * 6
    ag = [0.0] * 4
    last_agg, nthis = -1, 0
    for x in v['actions']:
        if x['type'] in ('bet', 'raise', 'allin'):
            ag[STREETS.index(x['street'])] += 0.25
            last_agg = x['seat']
        if x['street'] == v['street']:
            nthis += 1
    f += ag + [1.0 if last_agg == seat else 0.0, nthis / 10.0]
    lg = v['legal']
    # Last bit is allin∈legal. Live sets that with canRaise false on a cover
    # jam / short all-in / no reopen, so the raise/bet bit alone is not enough.
    f += [float('fold' in lg), float('check' in lg), float('call' in lg),
          float('raise' in lg or 'bet' in lg), float('allin' in lg)]
    return np.asarray(f, dtype=np.float32)


_DIM = None


def feat_dim():
    global _DIM
    if _DIM is None:
        import random
        from poker import play_hand
        g = play_hand(6, 0, random.Random(1))
        _, view, _ = next(g)
        _DIM = len(featurize(view))
    return _DIM
