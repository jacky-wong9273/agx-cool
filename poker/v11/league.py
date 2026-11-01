"""12 seat-slots → two 6-max tables, and a simple PFSP weight over the frozen pool.

Each pair seats all 6 learnable bots once and 6 frozen seats drawn with
replacement. The two tables are a shuffle of those 12 slots, so a table is
not always 3-and-3. Across the pair the per-bot seat count is exact.

PFSP weight for a frozen opponent, after it has been seen:

    loss_rate = (# learnable seat-hands with chip delta < 0) / n
    mean_mbb  = mean learnable platform mbb (delta × 10) on tables that included that opponent
    raw       = floor + loss_rate + max(0, -mean_mbb) / mbb_scale
    weight    = raw ** power

Unseen opponents use weight 1 so the pool does not ignore a new snapshot.
Lower mbb and more losses both raise the weight. Sampling is with replacement,
so a hard opponent can fill more than one of the six frozen seats.
"""
from pathlib import Path


N_LEARN = 6
N_FROZEN = 6
SEATS = 6


def version_dir():
    return Path(__file__).resolve().parent


def repo_root():
    return Path(__file__).resolve().parents[2]


def _search_bases():
    # Version folder first, so copying poker/v11 is enough.
    return (version_dir(), Path.cwd(), repo_root())


def find_checkpoint(explicit, candidates):
    """First existing file. Paths are relative to this version folder, the
    working directory, or the repo root unless already absolute."""
    if explicit:
        p = Path(explicit)
        if p.is_file():
            return p.resolve()
        for base in _search_bases():
            cand = (base / explicit).resolve()
            if cand.is_file():
                return cand
        return None
    for rel in candidates:
        for base in _search_bases():
            cand = (base / rel).resolve()
            if cand.is_file():
                return cand
    return None


# Frozen opponents shipped inside this version folder. .pt is exact.
# The exported JS is the fallback (weights rounded to 6 significant digits).
V8_CANDIDATES = [
    "frozen/net1_h1440000_mbb+40.pt",
    "frozen/net1_h1440000_cont.js",
]
# Discrete TEST v1. 6-way head, not loadable as a learnable net.
DISCRETE_CANDIDATES = [
    "frozen/net4_h14000_mbb+232.pt",
]


def pair_tables(rng, frozen_ids, weights):
    """Return (table0, table1), each a list of 6 ('learn'| 'frozen', id) slots.

    Every learnable id 0..5 appears once across the pair. Frozen ids are
    drawn with replacement according to `weights` (same order as frozen_ids).
    """
    if len(frozen_ids) == 0:
        raise ValueError("frozen pool is empty")
    if len(weights) != len(frozen_ids):
        raise ValueError("weights and frozen ids differ in length")
    if any(w <= 0 for w in weights):
        raise ValueError("PFSP weights must be positive")
    frozen = rng.choices(list(frozen_ids), weights=list(weights), k=N_FROZEN)
    slots = [("learn", i) for i in range(N_LEARN)]
    slots += [("frozen", fid) for fid in frozen]
    rng.shuffle(slots)
    return slots[:SEATS], slots[SEATS:]


def pfsp_weight(stat, floor, power, mbb_scale):
    """One opponent. `stat` is None or {hands, sum_mbb, losses}."""
    if not stat or stat.get("hands", 0) <= 0:
        return 1.0
    n = float(stat["hands"])
    loss_rate = float(stat["losses"]) / n
    mean_mbb = float(stat["sum_mbb"]) / n
    raw = float(floor) + loss_rate + max(0.0, -mean_mbb) / float(mbb_scale)
    if raw <= 0:
        raw = float(floor) if floor > 0 else 1e-6
    return raw ** float(power)


def pfsp_weights(stats, frozen_ids, floor, power, mbb_scale):
    return [pfsp_weight(stats.get(fid), floor, power, mbb_scale) for fid in frozen_ids]


def observe_table(stats, seating, deltas):
    """Update PFSP counts from one finished table.

    Every learnable seat contributes one sample to each distinct frozen id
    that sat at that table. Two copies of the same opponent count once.
    A tie (delta == 0) is not a loss. mbb/hand = delta / BB(100) × 1000 = delta × 10.
    v10 used delta/10 (100× too small); `--pfsp-mbb-scale` went 100 → 10,000 with
    the fix, so the weights are unchanged.
    """
    frozen_ids = {fid for kind, fid in seating if kind == "frozen"}
    for seat, (kind, _fid) in enumerate(seating):
        if kind != "learn":
            continue
        d = float(deltas[seat])
        loss = 1 if d < 0 else 0
        mbb = d * 10.0
        for fid in frozen_ids:
            st = stats.setdefault(fid, {"hands": 0, "sum_mbb": 0.0, "losses": 0})
            st["hands"] += 1
            st["sum_mbb"] += mbb
            st["losses"] += loss


def spike_reason(hands, score, min_hands, spike_mbb, mature_hands):
    """Return a string when this greedy score must not enter best3 / the pool.

    The continuous-v1 run's net4 best-3 was only +223 @ 5k, +151 @ 10k,
    +98 @ 15k. Those early fixed-deal spikes are the failure this gate skips.
    A short smoke run stays under `min_hands` on purpose and is flagged, not
    promoted.
    """
    if hands < min_hands:
        return f"early hands {hands} < {min_hands}"
    if score > spike_mbb and hands < mature_hands:
        return f"spike mbb {score:.1f} > {spike_mbb} before {mature_hands} hands"
    return None


def global_best(tops, k=3):
    """tops: list of per-net lists of snapshot dicts with score, hands, path."""
    flat = []
    for net_i, rows in enumerate(tops):
        for row in rows:
            flat.append((float(row["score"]), int(row["hands"]), row["path"], net_i))
    flat.sort(key=lambda x: (-x[0], x[1], x[3]))
    out, seen = [], set()
    for score, hands, path, net_i in flat:
        if path in seen:
            continue
        seen.add(path)
        out.append({"score": score, "hands": hands, "path": path, "net": net_i})
        if len(out) >= k:
            break
    return out


def counter_semantics(table_hands):
    """Exact seat counters for an even table-hand total.

    A pair is two table-hands and seats each learnable bot once, plus six
    frozen seats. So seat-hands per learnable bot = table_hands / 2.
    20_000_000 table-hands = 10_000_000 seat-hands per bot.
    """
    if table_hands % 2:
        raise ValueError("table-hands must be even (pairs of tables)")
    pairs = table_hands // 2
    return {
        "table_hands": table_hands,
        "pairs": pairs,
        "seat_hands_per_bot": pairs,
        "learnable_seat_hands": pairs * N_LEARN,
        "frozen_seat_hands": pairs * N_FROZEN,
    }


def even_target(hands):
    """Largest even table-hand count that does not exceed `hands`."""
    return hands - (hands % 2)


def checkpoint_feat_mismatch(ck, d_in):
    """Return a reason string when a resume file is not the 120-d trunk.

    Missing `feat_bump` means 0. A later trainer that sets feat_bump, or
    that widens `fc1`, is refused. The continuous-v1 tip schema stays put.
    """
    if not isinstance(ck, dict):
        return "checkpoint is not a dict"
    args = ck.get("args") or {}
    bump = ck.get("feat_bump", None)
    if bump is None:
        bump = args.get("feat_bump", 0)
    try:
        bump_i = int(bump or 0)
    except (TypeError, ValueError):
        return f"feat_bump={bump!r} is not an integer"
    if bump_i != 0:
        return f"feat_bump={bump_i} (v10/v11 cuts keep feat-bump 0 and d_in={d_in})"
    got = ck.get("d_in", None)
    if got is None:
        got = args.get("d_in", d_in)
    try:
        got_i = int(got)
    except (TypeError, ValueError):
        return f"d_in={got!r} is not an integer"
    if got_i != int(d_in):
        return f"d_in={got_i} != {d_in}"
    nets = ck.get("nets")
    if nets and isinstance(nets[0], dict) and nets[0].get("fc1.weight") is not None:
        width = int(nets[0]["fc1.weight"].shape[1])
        if width != int(d_in):
            return f"fc1 in_features={width} != {d_in}"
    if nets and isinstance(nets[0], dict) and nets[0].get("gru.weight_ih_l0") is not None:
        width = int(nets[0]["gru.weight_ih_l0"].shape[1])
        if width != int(d_in):
            return f"gru in_features={width} != {d_in}"
    return None
