"""Duplicate panel scoring for v11 snapshot selection (V11-M2) and the behaviour gate (V11-M5). Not a tip.

Ported from docs/poker/traces/review_2026-10-31/offline_rescore.py
(FixedRng, make_deals, run_panel) and
docs/poker/traces/pretrain_2026-10-31/behaviour_profile.py (Recorder,
chunks, the behaviour summary). With the same seeds the deals, and so the
per-hand deltas, are bit-identical to those scripts.

Each deal is replayed 6 times with the candidate rotated through every seat
(same deck, button and opponent order). Every actor is greedy and
deterministic, so the only thing that differs between two candidates on the
same deals is the candidate. A candidate's score on a panel is the per-deal
paired difference against MAIN v10 (`v10_live`) on the same deals. Units are
platform mbb/hand (delta × 10, BB = 100).

Panels: `<id>x5` seats five copies of one opponent; `mixed5` seats five
distinct ids drawn per deal from MIXED_POOL.

Worker mode (used by --panel-workers > 1):
    python3 panel_eval.py --worker jobs.json out.npz
"""
import json
import math
import os
import random
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np
import torch

import bootstrap  # noqa: F401
from actors import (
    FrozenContinuousActor,
    FrozenDiscreteActor,
    Population,
    RuleActor,
    load_continuous,
    load_discrete,
)
from escalators import ACT_FNS, ESCALATOR_IDS
from model import PokerNet
from poker import ALLIN, CHECK_CALL, FOLD, RAISE, cs, new_deck
from tables import play_tables

REF_ID = "v10_live"
MIXED_POOL = ("h1v7", "esc3", "esc4", "esc5", "v8", "discrete_v1")
# Amendment B2: plain mean of these five, equal weight, no war coefficient.
# v10x5 stays (B3). esc5x5 is the fifth composite panel, not a diagnostic.
MAIN_PANELS = ("h1v7x5", "v8x5", "v10x5", "mixed5", "esc5x5")
# Report only. Not in the composite, and not a veto for best: (B1).
DIAG_PANELS = ("discrete_v1x5", "esc3x5", "esc4x5")
# Amendment B6. A clean composite fold count is not a tip. This land does not export.
TIP_EXPORT = False
RULE_IDS = ("h1v7",) + tuple(ESCALATOR_IDS)
COMMIT_LEFT = 100  # 1 BB or less behind after the candidate's own action = committed
BIG_MBB = 50000.0  # |delta| >= 5,000 chips (50 BB)
Z90 = 1.645
CAND = "CAND"


class FixedRng:
    """Feeds play_tables a predetermined (button, deck bits) per table."""

    def __init__(self, pairs):
        self.seq = []
        for b, bits in pairs:
            self.seq.append(("r", b))
            self.seq.append(("g", bits))
        self.i = 0

    def randrange(self, n):
        kind, v = self.seq[self.i]
        assert kind == "r"
        self.i += 1
        return v % n

    def getrandbits(self, k):
        kind, v = self.seq[self.i]
        assert kind == "g"
        self.i += 1
        return v


def panel_opponent(panel):
    """`h1v7x5` -> 'h1v7'; `mixed5` -> None (drawn per deal)."""
    if panel == "mixed5":
        return None
    if not panel.endswith("x5") or len(panel) < 3:
        raise ValueError(f"unknown panel {panel!r}; use <id>x5 or mixed5")
    opp = panel[:-2]
    return REF_ID if opp == "v10" else opp


def panel_ids(panels):
    ids = set()
    for p in panels:
        opp = panel_opponent(p)
        ids |= set(MIXED_POOL) if opp is None else {opp}
    return ids


def make_deals(panel, n_deals, seed):
    r = random.Random(seed)
    opp = panel_opponent(panel)
    deals = []
    for _ in range(n_deals):
        button = r.randrange(6)
        bits = r.getrandbits(48)
        opps = [opp] * 5 if opp is not None else r.sample(list(MIXED_POOL), 5)
        deals.append((button, bits, opps))
    return deals


def build_pop(frozen_paths, needed):
    """Opponents for the panels. `frozen_paths` maps v8 / discrete_v1 / v10_live to files."""
    pop = Population()
    for fid in needed:
        if fid == "h1v7":
            pop.put("frozen", fid, RuleActor("h1v7"))
        elif fid in ESCALATOR_IDS:
            pop.put("frozen", fid, RuleActor(fid, ACT_FNS[fid]))
        elif fid == "discrete_v1":
            path = frozen_paths.get(fid)
            if not path:
                raise SystemExit("panel needs discrete_v1 but no checkpoint was found")
            net, _ = load_discrete(path)
            pop.put("frozen", fid, FrozenDiscreteActor(net, fid))
        elif fid in ("v8", REF_ID):
            path = frozen_paths.get(fid)
            if not path:
                raise SystemExit(f"panel needs {fid} but no checkpoint was found")
            net, _ = load_continuous(path)
            pop.put("frozen", fid, FrozenContinuousActor(net, fid))
        else:
            raise SystemExit(f"panel opponent {fid!r} is not a known frozen id")
    return pop


def net_from_state(sd):
    w = sd["gru.weight_ih_l0"]
    net = PokerNet(int(w.shape[1]), int(w.shape[0] // 3))
    net.load_state_dict(sd)
    net.eval()
    return net


def premium(cards):
    a, b = cards[0][0], cards[1][0]
    if a == b:
        return a in "QKA"
    return {a, b} == {"A", "K"}


def hole_cards(bits, n=6):
    deck = new_deck(random.Random(bits))
    return [(cs(deck.pop()), cs(deck.pop())) for _ in range(n)]


class Recorder:
    """Wraps the candidate actor and logs its decisions keyed by (button, hole cards)."""

    def __init__(self, inner):
        self.inner = inner
        self.log = {}

    def act(self, feats, masks, views, temp, eps, greedy, collect_logp, h=None):
        out = self.inner.act(feats, masks, views, temp, eps, greedy, collect_logp, h)
        for v, d in zip(views, out):
            me = v.get("me") or {}
            key = (int(v["button"]), tuple(me.get("cards") or []))
            cls, to_call = int(d["cls"]), int(v.get("toCall") or 0)
            stack, bet = int(me.get("stack") or 0), int(me.get("bet") or 0)
            if cls == ALLIN:
                left = 0
            elif cls == RAISE:
                left = stack - (int(d["to"]) - bet)
            elif cls == CHECK_CALL:
                left = stack - min(stack, to_call)
            else:
                left = stack
            self.log.setdefault(key, []).append((v.get("street") or "preflop", cls, to_call, left <= COMMIT_LEFT))
        return out


def chunks(deals, max_tables=96):
    """Groups whole deals (6 rotations each) so no two tables share a recorder key."""
    cur_s, cur_m, seen = [], [], set()
    for button, bits, opps in deals:
        hole = hole_cards(bits)
        rows = []
        for rot in range(6):
            slots = [("frozen", o) for o in opps]
            slots.insert(rot, ("frozen", CAND))
            rows.append((slots, (button, bits, rot, (button % 6, hole[rot]))))
        keys = {m[3] for _, m in rows}
        if cur_s and (len(cur_s) + 6 > max_tables or keys & seen):
            yield cur_s, cur_m
            cur_s, cur_m, seen = [], [], set()
        cur_s += [s for s, _ in rows]
        cur_m += [m for _, m in rows]
        seen |= keys
    if cur_s:
        yield cur_s, cur_m


# Columns of the per-hand array returned by run_deals.
H_MBB, H_VPIP, H_PFR, H_ALLIN, H_COMMIT, H_PREM, H_PREM_FOLD, H_PF_COMMIT = range(8)


def run_deals(pop, rec, deals):
    """Per-hand rows (deal-major, rotation 0..5) for the candidate in `rec`."""
    pop.put("frozen", CAND, rec)
    hands = []
    for sub, mt in chunks(deals):
        rec.log = {}
        res = play_tables(pop, sub, FixedRng([(b, g) for b, g, _, _ in mt]), 1.0, 0.0, True, False)
        keys = [k for _, _, _, k in mt]
        unknown = set(rec.log) - set(keys)
        if unknown:
            raise RuntimeError(f"recorder saw {len(unknown)} hands not in this chunk")
        for d, (_, _, rot, key) in zip(res["deltas"], mt):
            dec = rec.log.get(key, [])
            pf = [(cls, tc) for st, cls, tc, _ in dec if st == "preflop"]
            hands.append((
                float(d[rot]) * 10.0,
                any(cls in (RAISE, ALLIN) or (cls == CHECK_CALL and tc > 0) for cls, tc in pf),
                any(cls in (RAISE, ALLIN) for cls, _ in pf),
                any(cls == ALLIN for _, cls, _, _ in dec),
                any(c for _, _, _, c in dec),
                premium(key[1]),
                premium(key[1]) and bool(pf) and pf[0][0] == FOLD,
                any(c for st, _, _, c in dec if st == "preflop"),
            ))
    return np.array(hands, dtype=float)


def _se(x):
    return float(x.std(ddof=1) / math.sqrt(len(x))) if len(x) > 1 else float("nan")


def per_deal(h):
    return h[:, H_MBB].reshape(-1, 6).mean(1)


def behaviour(h):
    """V11-M5 style block for one candidate on one panel."""
    mbb = h[:, H_MBB]
    vpip, pfr, commit = h[:, H_VPIP], h[:, H_PFR], h[:, H_COMMIT]
    pd = per_deal(h)
    commit_mbb = (mbb * commit).reshape(-1, 6).mean(1)
    rest_mbb = (mbb * (1 - commit)).reshape(-1, 6).mean(1)
    big = np.abs(mbb) >= BIG_MBB
    return {
        "hands": int(len(mbb)),
        "deals": int(len(pd)),
        "mbb": float(pd.mean()),
        "se_dup": _se(pd),
        "vpip_pct": float(100 * vpip.mean()),
        "pfr_pct": float(100 * pfr.mean()),
        "allin_class_hands_pct": float(100 * h[:, H_ALLIN].mean()),
        "committed_per_vpip_pct": float(100 * commit.sum() / max(1.0, vpip.sum())),
        "preflop_committed_per_vpip_pct": float(100 * h[:, H_PF_COMMIT].sum() / max(1.0, vpip.sum())),
        "premium_hands": int(h[:, H_PREM].sum()),
        "premium_first_action_folds": int(h[:, H_PREM_FOLD].sum()),
        "mbb_from_committed_hands": float(commit_mbb.mean()),
        "mbb_from_other_hands": float(rest_mbb.mean()),
        "abs5k_chip_hands_pct": float(100 * big.mean()),
    }


def paired(cand_h, ref_h):
    """Per-deal paired difference cand − ref on identical deals."""
    c, r = per_deal(cand_h), per_deal(ref_h)
    if c.shape != r.shape:
        raise ValueError("paired panels must use the same deals")
    d = c - r
    m, se = float(d.mean()), _se(d)
    return {"mbb": m, "se": se, "lcb90": m - Z90 * se, "deals": int(len(d)), "abs": float(c.mean()), "ref_abs": float(r.mean())}


def composite(rows):
    """Equal-weight mean of per-panel paired means. No war-weights.

    Panels use independent deals, so SEs add in quadrature.
    The train composite passes the five MAIN_PANELS, including esc5x5.
    Leaving a panel out is a different number. Composite LCB is not a tip.
    """
    n = len(rows)
    if n <= 0:
        raise ValueError("composite needs at least one panel")
    m = sum(r["mbb"] for r in rows) / n
    se = math.sqrt(sum(r["se"] ** 2 for r in rows)) / n
    return {"mbb": m, "se": se, "lcb90": m - Z90 * se}


def premium_folds(beh_by_panel, panels=None):
    """Sum premium (QQ+/AK) first-action folds.

    `panels` restricts the sum to that set. Pool admission and the tip fold
    HARD-BLOCK pass the composite panel names. Omitting `panels` sums every
    key, which is the old combined count and is not the admission gate.
    """
    if not beh_by_panel:
        return 0
    if panels is None:
        rows = beh_by_panel.values()
    else:
        rows = (beh_by_panel[p] for p in panels if p in beh_by_panel)
    return int(sum(int(b["premium_first_action_folds"]) for b in rows))


def pool_admits(composite_premium_folds):
    """best: admission. One composite-panel premium fold rejects.

    Diagnostic folds are not an argument. discrete_v1x5 and the other
    diag-only panels do not veto. This is not a tip.
    """
    return int(composite_premium_folds) == 0


def tip_fold_hard_ok(composite_premium_folds):
    """Tip-side panel fold gate: 0 premium folds on the composite panels.

    Diagnostic folds are not this gate. A true result does not export, does
    not write tip.json, and does not make a net tippable. Composite LCB,
    including after esc5x5 joins the mean, is not a tip.
    """
    return int(composite_premium_folds) == 0


def split_fold_gates(beh_by_panel, composite_panels, diag_panels=()):
    """Split the old summed fold count into pool admission and the tip fold check.

    Both decisions use composite panels only. A missing composite panel fails
    closed (it is not treated as zero folds). Diagnostic folds are counted
    and then ignored by both predicates.
    """
    beh = beh_by_panel or {}
    missing = tuple(p for p in composite_panels if p not in beh)
    comp = premium_folds(beh, composite_panels)
    diag = premium_folds(beh, diag_panels)
    return {
        "composite_premium_folds": comp,
        "diag_premium_folds": diag,
        "missing_composite": missing,
        "pool_admit": (not missing) and pool_admits(comp),
        "tip_fold_hard_ok": (not missing) and tip_fold_hard_ok(comp),
    }


def dedupe_appended_csv(text):
    """Drop a second append of the same CSV rows.

    f111a25 appended a second copy of pilot panel.csv (data rows) and
    eval.csv (header included). Keep the first header and the first copy of
    each data line. A repeated header in the body is dropped. Does not invent
    rows. db56e74 is the pre-append tree; this reader is for the appended files.
    """
    lines = text.splitlines()
    if not lines:
        return ""
    header = lines[0]
    seen = set()
    out = [header]
    for line in lines[1:]:
        if not line or line == header or line in seen:
            continue
        seen.add(line)
        out.append(line)
    if text.endswith("\n"):
        return "\n".join(out) + "\n"
    return "\n".join(out)


def premium_folds_from_panel_csv_row(header, fields, panels):
    """Read per-panel `_pf` counts. Does not trust the summed premium_folds column."""
    idx = {name: i for i, name in enumerate(header)}
    beh = {}
    missing = []
    for panel in panels:
        key = panel + "_pf"
        if key not in idx:
            missing.append(panel)
            continue
        raw = fields[idx[key]].strip()
        if raw == "":
            missing.append(panel)
            continue
        beh[panel] = {"premium_first_action_folds": int(float(raw))}
    return beh, tuple(missing)


class PanelRunner:
    """Scores candidate state dicts on panel specs {panel: (seed, n_deals)}.

    workers <= 1 runs in this process. workers > 1 writes the candidates to
    `tmpdir` and runs `python3 panel_eval.py --worker` subprocesses, which
    keeps the trainer's torch state out of the children.
    """

    def __init__(self, frozen_paths, panels, workers=1, tmpdir=None):
        self.frozen_paths = {k: (str(v) if v else None) for k, v in frozen_paths.items()}
        self.needed = sorted(panel_ids(panels) | {REF_ID})
        self.workers = max(1, int(workers))
        self.tmpdir = tmpdir
        self.pop = build_pop(self.frozen_paths, self.needed)

    def score(self, cands, specs):
        """cands: {name: state_dict}. Returns {name: {panel: per-hand array}}."""
        jobs = [(name, panel, seed, n) for name in cands for panel, (seed, n) in specs.items()]
        if self.workers <= 1 or len(jobs) <= 1:
            out = {name: {} for name in cands}
            nets = {name: net_from_state(sd) for name, sd in cands.items()}
            for name, panel, seed, n in jobs:
                rec = Recorder(FrozenContinuousActor(nets[name], name))
                out[name][panel] = run_deals(self.pop, rec, make_deals(panel, n, seed))
            return out
        return self._score_subprocess(cands, jobs)

    def _score_subprocess(self, cands, jobs):
        base = Path(self.tmpdir or tempfile.mkdtemp(prefix="panel_"))
        base.mkdir(parents=True, exist_ok=True)
        paths = {}
        for name, sd in cands.items():
            paths[name] = str(base / f"cand_{name}.pt")
            torch.save({k: v.detach().cpu() for k, v in sd.items()}, paths[name])
        # Longest jobs first, then round-robin, so workers finish together.
        jobs = sorted(jobs, key=lambda j: -j[3])
        buckets = [[] for _ in range(min(self.workers, len(jobs)))]
        for k, job in enumerate(jobs):
            buckets[k % len(buckets)].append(job)
        procs = []
        here = Path(__file__).resolve().parent
        for w, bucket in enumerate(buckets):
            spec = {
                "frozen_paths": self.frozen_paths,
                "needed": self.needed,
                "jobs": [{"name": n, "ckpt": paths[n], "panel": p, "seed": s, "deals": d} for n, p, s, d in bucket],
            }
            jpath, opath = base / f"jobs_{w}.json", base / f"out_{w}.npz"
            jpath.write_text(json.dumps(spec))
            env = dict(os.environ, OMP_NUM_THREADS="1", MKL_NUM_THREADS="1")
            procs.append((subprocess.Popen(
                [sys.executable, str(here / "panel_eval.py"), "--worker", str(jpath), str(opath)],
                cwd=str(here), env=env,
            ), opath))
        out = {name: {} for name in cands}
        for proc, opath in procs:
            if proc.wait() != 0:
                raise RuntimeError(f"panel worker failed (exit {proc.returncode}); see stderr above")
            with np.load(opath) as z:
                for key in z.files:
                    name, panel = key.split("|", 1)
                    out[name][panel] = z[key]
        return out


def _worker(jobs_path, out_path):
    torch.set_num_threads(1)
    spec = json.loads(Path(jobs_path).read_text())
    pop = build_pop(spec["frozen_paths"], spec["needed"])
    nets, arrays = {}, {}
    for job in spec["jobs"]:
        if job["name"] not in nets:
            nets[job["name"]] = net_from_state(torch.load(job["ckpt"], map_location="cpu", weights_only=False))
        rec = Recorder(FrozenContinuousActor(nets[job["name"]], job["name"]))
        arrays[f"{job['name']}|{job['panel']}"] = run_deals(pop, rec, make_deals(job["panel"], job["deals"], job["seed"]))
    np.savez(out_path, **arrays)


if __name__ == "__main__":
    if len(sys.argv) == 4 and sys.argv[1] == "--worker":
        _worker(sys.argv[2], sys.argv[3])
    else:
        raise SystemExit(__doc__)
