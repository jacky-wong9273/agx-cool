"""W3: supervised fit of the Plan A residual to v10 LIVE's greedy decisions (PLAN_v11_A_hybrid.md §4.5).

NOT RUN in this PR. W3 is training and needs Jacky's separate yes; it runs on
Jacky's node through w3.sbatch. Imitation only: no rollout reward enters the loss.

Phases
  check   correctness only, no optimizer step: label projection cases, analytic vs
          finite-difference gradients, frozen-unit gradients exactly 0, training
          forward == residual.delta, and the corpus recorder snapshots the view
          before the engine appends to the shared actions list.
  corpus  seat v10 LIVE (exact bytes, sha-checked through the node bridge) as hero
          in the MAIN panels and record every hero (view, action). The view is
          copied at the decision. Label = v10's action projected onto A(view):
          a premium fold becomes check/call, a raise/bet snaps to the nearest
          of the seven buckets by |log| chip ratio (ties to the smaller class),
          and a jam above SPR 3 snaps the same way (no jam class). RX is in
          A(view) by default. A 6-class allowed() would drop the lever.
  fit     stock init from a registered 7-class file. Cross-entropy over A(view)
          on s = kappa*onehot(k_T) + clip(Delta(phi), +-4). Units compiled from
          --init motifs stay frozen. This path re-samples unfrozen L1/L2 from
          init_scale and reads frozen counts from top-level "units". Do not use
          it to pad the 6-class W3 snapshot (that file would freeze 0 units).
          Refuses to start without --approved-w3 (the separate yes).
  refit   C1p. Load the snapshot-fixed W3 by path and sha256, pad the seventh
          output to 0, keep the learned hidden units, freeze the W2 set
          (23 L1 + 5 L2), and fit with the same Adam hyperparameters. Imitation
          only. Refuses the leaked candidate and the leaked corpus.
  report  agreement with v10 per street on the held-out split, plus agreement on the
          recorded MAIN v10 field decisions in the committed evidence (eval only).

The output weights are written under --out with trained=true. They are not
loadable by policy/export until a reviewed commit copies them into weights/ and
registers their sha256 (residual.register); TEST v3 is refused as a label source.

    python3 train_w3.py check
    python3 train_w3.py corpus --deals 3000 --seed 31000 --out OUT
    python3 train_w3.py refit --approved-w3 --w3-snapshot SNAPSHOT --w3-sha SHA --corpus OUT/corpus.npz --out OUT
    python3 train_w3.py report --weights OUT/w3_candidate.json --corpus OUT/corpus.npz --out OUT

C1p does not run the fit here. OUT must not be weights/ and must not be
$HOME/v11a_out/w3_snapshot. Do not reuse corpus content
8098688aeca37029958ffeaecafc5b2931edbd20bca21ea6a9dd90ea920b4b01.
"""
import argparse
import copy
import gzip
import hashlib
import json
import os
import sys
import time

import numpy as np

import bootstrap  # noqa: F401
import residual
import rules
import teacher
from phi import phi, D
from rules import CC, FOLD, JAM, NC, RL, RX, CLASS_NAMES

LEAKED_CORPUS_SHA256 = "8098688aeca37029958ffeaecafc5b2931edbd20bca21ea6a9dd90ea920b4b01"

LABEL_SOURCE = "v10"
STREETS = ("preflop", "flop", "turn", "river")
TARGETS = {"preflop": 0.95, "postflop": 0.85, "falsifier_preflop": 0.80}  # PLAN §7 / §8


def label(view, a):
    """v10 action -> class in A(view). Returns (k, A, totals, alias, facts)."""
    A, totals, alias, facts = rules.allowed(view)
    t = (a or {}).get("type")
    if t == "fold":
        k = FOLD if FOLD in A else CC
    elif t in ("check", "call"):
        k = CC
    elif t == "allin":
        if JAM in A:
            k = JAM
        else:
            k = teacher.nearest_bucket(int(view.get("maxRaiseTo") or 0), A, totals)
            k = CC if k is None else k
    elif t in ("raise", "bet"):
        k = teacher.nearest_bucket(int(a.get("to") or 0), A, totals)
        if k is None:
            k = JAM if JAM in A else CC
    else:
        k = CC
    assert k in A, (k, A, a)
    return k, A, totals, alias, facts


def row_of(view, a):
    k, A, totals, alias, facts = label(view, a)
    kt, _ = teacher.project(view, A, totals, alias)
    mask = np.zeros(NC, dtype=bool)
    mask[list(A)] = True
    return phi(view, kt), mask, kt, k, view.get("street") or "preflop"


# --- model (float64; frozen units get exactly zero gradient) ---------------------------------------

def frozen_masks(n1, n2):
    m = {k: np.zeros(residual._SHAPES[k], dtype=bool) for k in residual._KEYS}
    m["w1"][:n1, :] = True
    m["b1"][:n1] = True
    m["w2"][:n2, :] = True
    m["b2"][:n2] = True
    m["w3"][:, :n2] = True
    return m


def fwd(w, X):
    z1 = X @ w["w1"].T + w["b1"]
    h1 = np.maximum(0.0, z1)
    z2 = h1 @ w["w2"].T + w["b2"]
    h2 = np.maximum(0.0, z2)
    z3 = h2 @ w["w3"].T + w["b3"]
    return z1, h1, z2, h2, z3


def loss_grad(w, X, M, KT, Y, frozen=None, wd=0.0, init=None):
    z1, h1, z2, h2, z3 = fwd(w, X)
    d = np.clip(z3, -residual.CLIP, residual.CLIP)
    s = residual.KAPPA * np.eye(NC)[KT] + d
    s = np.where(M, s, -np.inf)
    s = s - s.max(axis=1, keepdims=True)
    p = np.exp(s)
    p /= p.sum(axis=1, keepdims=True)
    n = X.shape[0]
    loss = -np.mean(np.log(p[np.arange(n), Y]))
    gs = p.copy()
    gs[np.arange(n), Y] -= 1.0
    gs /= n
    g3 = gs * ((z3 > -residual.CLIP) & (z3 < residual.CLIP))
    g = {"w3": g3.T @ h2, "b3": g3.sum(0)}
    gh2 = (g3 @ w["w3"]) * (z2 > 0)
    g["w2"], g["b2"] = gh2.T @ h1, gh2.sum(0)
    gh1 = (gh2 @ w["w2"]) * (z1 > 0)
    g["w1"], g["b1"] = gh1.T @ X, gh1.sum(0)
    if wd and init is not None:
        for k in residual._KEYS:
            diff = w[k] - init[k]
            loss += 0.5 * wd * float(np.sum(diff ** 2))
            g[k] = g[k] + wd * diff
    if frozen:
        for k in residual._KEYS:
            g[k][frozen[k]] = 0.0
    return loss, g, s


def predict(w, X, M, KT):
    _, _, _, _, z3 = fwd(w, X)
    s = residual.KAPPA * np.eye(NC)[KT] + np.clip(z3, -residual.CLIP, residual.CLIP)
    s = np.where(M, s, -np.inf)
    k = KT.copy()
    for c in range(NC):  # same tie rule as policy.decide: strict > over sorted A, start at k_T
        better = M[:, c] & (s[:, c] > s[np.arange(len(k)), k])
        k[better] = c
    return k


# --- phases ----------------------------------------------------------------------------------------

def phase_check():
    from test_rules import fuzz_views, base_view
    out = {}
    from rules import RL
    out["label_cases"] = []
    for what, vv, act, want in (
        ("AA facing 100: fold -> check_call (premium floor)", base_view(), {"type": "fold"}, CC),
        ("72o facing 100: fold -> fold", base_view(cards=("7c", "2d")), {"type": "fold"}, FOLD),
        ("AA facing 100, SPR > 3: allin -> raise_x (nearest to maxRaiseTo)", base_view(), {"type": "allin"}, RX),
        ("72o facing 100: raise to 9999 -> raise_x", base_view(cards=("7c", "2d")), {"type": "raise", "to": 9999}, RX),
        ("72o facing 100: raise to 350 -> raise_l", base_view(cards=("7c", "2d")), {"type": "raise", "to": 350}, RL),
        ("72o facing 100: raise to 600 -> raise_x", base_view(cards=("7c", "2d")), {"type": "raise", "to": 600}, RX),
        ("72o facing 100: call -> check_call", base_view(cards=("7c", "2d")), {"type": "call"}, CC),
    ):
        k = label(vv, act)[0]
        assert k == want, (what, CLASS_NAMES[k])
        out["label_cases"].append(what)
    views = fuzz_views(4000, seed=29)
    n_prem = n_jam = 0
    for vv in views:
        A, totals, alias, facts = rules.allowed(vv)
        if facts["premium_floor"] and int(vv.get("toCall") or 0) > 0:
            assert label(vv, {"type": "fold"})[0] == CC
            n_prem += 1
        if facts["jam_floor"]:
            k = label(vv, {"type": "allin"})[0]
            assert k != JAM and k in A
            n_jam += 1
        for t in ("fold", "check", "call", "allin"):
            label(vv, {"type": t})
        if vv.get("canRaise"):
            for to in (int(vv["minRaiseTo"]), int(vv["maxRaiseTo"]) - 1, int(vv["maxRaiseTo"])):
                label(vv, {"type": "raise", "to": to})
    out["label_fuzz"] = {"views": len(views), "premium_fold_to_cc": n_prem, "jam_above_spr3_to_bucket": n_jam}
    rows = [row_of(vv, {"type": "call" if int(vv.get("toCall") or 0) else "check"}) for vv in views[:256]]
    X = np.stack([r[0] for r in rows])
    M = np.stack([r[1] for r in rows])
    KT = np.array([r[2] for r in rows])
    rng = np.random.default_rng(3)
    Y = np.array([rng.choice(np.flatnonzero(m)) for m in M])
    w = {k: rng.normal(0, 0.3, residual._SHAPES[k]) for k in residual._KEYS}
    for i in range(0, len(X), 37):
        assert np.max(np.abs(np.clip(fwd(w, X[i:i + 1])[4][0], -4, 4) - residual.delta(w, X[i]))) < 1e-12
    fr = frozen_masks(10, 5)
    loss, g, _ = loss_grad(w, X, M, KT, Y, fr)
    for k in residual._KEYS:
        assert np.all(g[k][fr[k]] == 0.0)
    eps, worst = 1e-6, 0.0
    for k in residual._KEYS:
        idx = list(zip(*np.nonzero(~fr[k])))
        for j in rng.choice(len(idx), size=min(12, len(idx)), replace=False):
            ix = idx[j]
            old = w[k][ix]
            w[k][ix] = old + eps
            lp = loss_grad(w, X, M, KT, Y)[0]
            w[k][ix] = old - eps
            lm = loss_grad(w, X, M, KT, Y)[0]
            w[k][ix] = old
            num = (lp - lm) / (2 * eps)
            worst = max(worst, abs(num - g[k][ix]) / max(1e-8, abs(num) + abs(g[k][ix])))
    assert worst < 1e-5, worst
    out["gradcheck_rel_err_max"] = worst
    out["frozen_grad_zero"] = True
    out["optimizer_steps"] = 0
    out["recorder_snapshot"] = test_recorder_snapshots_decision_time_view()
    out["c1p"] = _check_c1p_pad()
    return out


def _synthetic_legacy():
    """A 6-class document with a sentinel in an unfrozen hidden unit. Not a real candidate."""
    rng = np.random.default_rng(11)
    w = {k: rng.normal(0, 0.2, residual.LEGACY_SHAPES[k]) for k in residual._KEYS}
    w["w1"][30, 4] = 1.2345
    w["w2"][9, 3] = -0.75
    w["w3"][4, 8] = 0.5
    w["b3"][4] = -0.125
    doc = {"format": residual.FORMAT, "dims": list(residual.LEGACY_DIMS), "n_params": residual.LEGACY_PARAMS,
           "stage": "W3_candidate", "trained": True, "notes": "synthetic",
           "units": {"l1_units": 0, "l2_units": 0}}
    for k in residual._KEYS:
        doc[k] = w[k].tolist()
    return doc, w


def _check_c1p_pad():
    """Pad keeps hidden units, writes a 0 RX row, and does not freeze 0 units."""
    import inspect
    import tempfile

    from test_rules import base_view

    doc, w = _synthetic_legacy()
    n1, n2 = residual.frozen_counts_for_pad(doc)
    assert (n1, n2) == residual.W2_FROZEN == (23, 5)
    got = residual.pad_six_to_seven(doc)
    assert got["w1"][30, 4] == 1.2345 and got["w2"][9, 3] == -0.75
    assert np.array_equal(got["w1"], w["w1"]) and np.array_equal(got["w2"], w["w2"])
    assert np.array_equal(got["w3"][:6], w["w3"]) and np.array_equal(got["b3"][:6], w["b3"])
    assert got["w3"].shape == (7, 64) and np.all(got["w3"][6] == 0.0) and got["b3"][6] == 0.0
    assert residual.count_params(got) == 7815
    bad = dict(doc)
    bad["fit"] = {"frozen_units": {"l1": 0, "l2": 0}}
    try:
        residual.frozen_counts_for_pad(bad)
        raise AssertionError("pad accepted a freeze-0 record")
    except residual.WeightRefused:
        pass
    ok = dict(doc)
    ok["fit"] = {"frozen_units": {"l1": 23, "l2": 5}}
    assert residual.frozen_counts_for_pad(ok) == (23, 5)
    # The weight matrix occupies "w3", so a metadata dict stored there is not the frozen source.
    assert not isinstance(doc["w3"], dict)
    fr = frozen_masks(n1, n2)
    assert fr["w1"][:23].all() and not fr["w1"][23:].any()
    assert fr["w2"][:5].all() and not fr["w2"][5:].any()
    assert fr["w3"][:, :5].all() and not fr["w3"][:, 5:].any()
    src = inspect.getsource(phase_refit)
    assert ".normal(" not in src
    sig = inspect.signature(phase_refit)
    assert sig.parameters["epochs"].default == 40
    assert sig.parameters["batch"].default == 1024
    assert sig.parameters["lr"].default == 1e-3
    assert sig.parameters["wd"].default == 1e-4
    assert sig.parameters["patience"].default == 5
    assert sig.parameters["seed"].default == 0
    try:
        residual.load_w3_snapshot(os.path.join(tempfile.gettempdir(), "no-such-w3.json"), "0" * 64)
        raise AssertionError("loader accepted a sha other than the snapshot")
    except residual.WeightRefused:
        pass
    fd, path = tempfile.mkstemp(suffix=".json")
    os.close(fd)
    try:
        with open(path, "w") as fh:
            fh.write(residual.dump(residual.zeros(), "x", False, "not the snapshot"))
        try:
            residual.load_w3_snapshot(path, residual.W3_SNAPSHOT_SHA256)
            raise AssertionError("loader accepted a file that is not the snapshot")
        except residual.WeightRefused:
            pass
        try:
            residual.load_w3_snapshot(path, residual.LEAKED_W3_SHA256)
            raise AssertionError("loader accepted the leaked candidate sha")
        except residual.WeightRefused:
            pass
    finally:
        os.remove(path)
    v = base_view()
    A, totals, _, facts = rules.allowed(v)
    assert RX in A and totals[RX] == 600 and JAM not in A and facts["jam_floor"]
    return {"hidden_kept": True, "rx_row_zero": True, "frozen_l1": n1, "frozen_l2": n2,
            "ignored_top_level_units": True, "loader_pinned_sha": True}


def snapshot_view(view):
    """Copy the view at the decision.

    poker.play_hand stores one `acts` list on every view (`view["actions"] is acts`)
    and appends to it after the bot returns. A recorder that keeps the view object
    and featurizes it after the hand trains on the finished history, including the
    hero's own action. phi's raise counts and last-aggressor bit, and the teacher's
    class, then describe a different spot from the one the bot played.
    """
    return copy.deepcopy(view)


class Recorder:
    def __init__(self, inner, sink):
        self.inner, self.sink = inner, sink
        self.name, self.sha256, self.what = "rec:" + inner.name, inner.sha256, inner.what

    def act(self, view):
        a = self.inner.act(view)
        self.sink.append((snapshot_view(view), a))
        return a

    def explain(self, view):
        return self.act(view), None


def test_recorder_snapshots_decision_time_view():
    """The stored actions list must stay the prefix the bot saw.

    Fails if Recorder keeps the engine's list: after the hand that list holds
    every later action, and every stored view would share it.
    """
    import random

    import poker
    from h0 import to_engine

    class Folder:
        name, sha256, what = "folder", None, "folder"

        def act(self, view):
            legal = view.get("legal") or []
            if "fold" in legal and int(view.get("toCall") or 0) > 0:
                return {"type": "fold"}
            if int(view.get("toCall") or 0) == 0 and "check" in legal:
                return {"type": "check"}
            if "call" in legal:
                return {"type": "call"}
            return {"type": "check"}

    sink, seen = [], []

    class Remember(Folder):
        def act(self, view):
            seen.append((view, len(view.get("actions") or [])))
            return Folder.act(self, view)

    rec = Recorder(Remember(), sink)
    g = poker.play_hand(6, 0, random.Random(7))
    try:
        req = next(g)
        while True:
            _seat, view, mask = req
            a = rec.act(view)
            m = to_engine(view, mask, a)
            if m is None:
                raise AssertionError("recorder test produced an illegal action %r" % (a,))
            req = g.send(m)
    except StopIteration:
        pass
    assert len(sink) >= 4 and len(sink) == len(seen)
    stored = [len(s["actions"]) for s, _a in sink]
    at_decision = [n for _v, n in seen]
    assert stored == at_decision, (stored, at_decision)
    assert any(len(v["actions"]) > n for (v, n) in seen), "engine did not append; the test cannot see a leak"
    assert all(s["actions"] is not v["actions"] for (v, _n), (s, _a) in zip(seen, sink))
    return {"decisions": len(sink), "prefixes_frozen": True}


def phase_corpus(deals, seed, out, holdout=0.1, keep_views=False):
    import h0
    from bots import BYTES
    reg = h0.Registry()
    t0 = time.time()
    try:
        v10 = reg.get(LABEL_SOURCE)
        if v10.sha256 != BYTES[LABEL_SOURCE]["sha256"]:
            raise SystemExit("refused: label source sha %s is not v10 LIVE" % v10.sha256)
        X, M, KT, Y, ST, SPL, PAN = [], [], [], [], [], [], []
        vf = gzip.open(os.path.join(out, "corpus_views.jsonl.gz"), "wt") if keep_views else None
        per_panel = {}
        for i, p in enumerate(h0.MAIN_PANELS):
            s = seed + 1000 * i
            dl = h0.make_deals(p, deals, s)
            opps = h0.opp_bots(reg, p)
            n_hold = int(round(holdout * deals))
            cnt = 0
            for di, deal in enumerate(dl):
                sink = []
                rec = Recorder(v10, sink)
                h0.run_deals(rec, opps, [deal])
                split = 1 if di >= deals - n_hold else 0
                for view, a in sink:
                    x, m, kt, k, st = row_of(view, a)
                    X.append(x); M.append(m); KT.append(kt); Y.append(k)
                    ST.append(STREETS.index(st)); SPL.append(split); PAN.append(i)
                    if vf:
                        vf.write(json.dumps({"panel": p, "deal": di, "view": view, "action": a, "label": k}) + "\n")
                    cnt += 1
            per_panel[p] = {"seed": s, "deals": deals, "decisions": cnt}
        if vf:
            vf.close()
    finally:
        reg.close()
    arrs = {"X": np.array(X, dtype=np.float64), "M": np.array(M), "KT": np.array(KT, dtype=np.int64),
            "Y": np.array(Y, dtype=np.int64), "street": np.array(ST, dtype=np.int64),
            "split": np.array(SPL, dtype=np.int64), "panel": np.array(PAN, dtype=np.int64)}
    path = os.path.join(out, "corpus.npz")
    np.savez_compressed(path, **arrs)
    got_sha = content_sha256(arrs)
    if got_sha == LEAKED_CORPUS_SHA256:
        raise SystemExit("refused: corpus content sha256 %s is the leaked pre-snapshot corpus" % got_sha)
    meta = {"label_source": {"bot": LABEL_SOURCE, "sha256": v10.sha256}, "panels": per_panel, "seed": seed,
            "deals_per_panel": deals, "holdout_fraction": holdout, "rows": len(Y),
            "label_counts": {CLASS_NAMES[c]: int(np.sum(arrs["Y"] == c)) for c in range(NC)},
            "teacher_agreement": float(np.mean(arrs["KT"] == arrs["Y"])) if len(Y) else None,
            "content_sha256": got_sha, "seconds": round(time.time() - t0, 1)}
    with open(os.path.join(out, "corpus_meta.json"), "w") as fh:
        json.dump(meta, fh, indent=2)
    return meta


def content_sha256(arrs):
    h = hashlib.sha256()
    for k in sorted(arrs):
        h.update(k.encode())
        h.update(np.ascontiguousarray(arrs[k]).tobytes())
    return h.hexdigest()


def _refuse_leaked_corpus(C):
    got = content_sha256(C)
    if got == LEAKED_CORPUS_SHA256:
        raise SystemExit("refused: corpus content sha256 %s is the leaked pre-snapshot corpus" % got)
    return got


def _load_corpus(path):
    z = np.load(path)
    return {k: z[k] for k in z.files}


def _init(init_name):
    path = os.path.join(residual.WEIGHTS_DIR, init_name)
    w, meta = residual.load_weights(path)
    with open(path) as fh:
        units = json.load(fh).get("units") or {"l1_units": 0, "l2_units": 0}
    return w, meta, int(units["l1_units"]), int(units["l2_units"])


def agreement(w, C, sel):
    k = predict(w, C["X"][sel], C["M"][sel], C["KT"][sel])
    y = C["Y"][sel]
    st = C["street"][sel]
    out = {"all": float(np.mean(k == y)) if len(y) else None, "n": int(len(y))}
    for i, s in enumerate(STREETS):
        m = st == i
        out[s] = {"n": int(m.sum()), "agree": float(np.mean(k[m] == y[m])) if m.any() else None}
    pm = st > 0
    out["postflop"] = {"n": int(pm.sum()), "agree": float(np.mean(k[pm] == y[pm])) if pm.any() else None}
    out["teacher_only"] = float(np.mean(C["KT"][sel] == y)) if len(y) else None
    return out


def phase_fit(init_name, corpus, out, epochs=40, batch=1024, lr=1e-3, wd=1e-4, seed=0, patience=5, init_scale=0.1):
    """Stock init. Re-samples unfrozen hidden units. Not the C1p pad path."""
    w0, meta0, n1, n2 = _init(init_name)
    C = _load_corpus(corpus)
    _refuse_leaked_corpus(C)
    tr, ho = np.flatnonzero(C["split"] == 0), np.flatnonzero(C["split"] == 1)
    rng = np.random.default_rng(seed)
    fr = frozen_masks(n1, n2)
    w = {k: v.copy() for k, v in w0.items()}
    w["w1"][n1:] = rng.normal(0, init_scale * np.sqrt(2.0 / D), w["w1"][n1:].shape)
    w["w2"][n2:] = rng.normal(0, init_scale * np.sqrt(2.0 / residual.H1), w["w2"][n2:].shape)
    init = {k: v.copy() for k, v in w.items()}
    m = {k: np.zeros_like(v) for k, v in w.items()}
    v = {k: np.zeros_like(x) for k, x in w.items()}
    b1, b2, t = 0.9, 0.999, 0
    best, best_w, bad, hist = np.inf, None, 0, []
    for ep in range(epochs):
        perm = rng.permutation(tr)
        for i in range(0, len(perm), batch):
            j = perm[i:i + batch]
            _, g, _ = loss_grad(w, C["X"][j], C["M"][j], C["KT"][j], C["Y"][j], fr, wd, init)
            t += 1
            for k in residual._KEYS:
                m[k] = b1 * m[k] + (1 - b1) * g[k]
                v[k] = b2 * v[k] + (1 - b2) * g[k] ** 2
                step = lr * (m[k] / (1 - b1 ** t)) / (np.sqrt(v[k] / (1 - b2 ** t)) + 1e-8)
                step[fr[k]] = 0.0
                w[k] -= step
        hl = loss_grad(w, C["X"][ho], C["M"][ho], C["KT"][ho], C["Y"][ho])[0]
        hist.append({"epoch": ep, "holdout_ce": hl})
        if hl < best - 1e-5:
            best, best_w, bad = hl, {k: x.copy() for k, x in w.items()}, 0
        else:
            bad += 1
            if bad >= patience:
                break
    w = best_w
    for k in residual._KEYS:
        assert np.array_equal(w[k][fr[k]], w0[k][fr[k]]), k
    hp = {"epochs": epochs, "batch": batch, "lr": lr, "weight_decay": wd, "seed": seed, "patience": patience,
          "init_scale": init_scale, "optimizer": "adam(0.9,0.999,1e-8)"}
    report = {"init": meta0, "frozen_units": {"l1": n1, "l2": n2}, "hyper": hp, "history": hist,
              "holdout": agreement(w, C, ho), "train": agreement(w, C, tr)}
    txt = residual.dump(w, "W3_candidate", True,
                        "W3 supervised fit to v10 LIVE greedy labels projected onto A(view). Candidate only: "
                        "not registered, not a tip until G1/G2 on fresh seeds and review.",
                        extra={"w3": {"label_source": LABEL_SOURCE, "corpus": os.path.basename(corpus),
                                      "init": meta0, "frozen_units": {"l1": n1, "l2": n2}, "hyper": hp}})
    path = os.path.join(out, "w3_candidate.json")
    with open(path, "w") as fh:
        fh.write(txt)
    report["weights"] = {"path": path, "sha256": residual.sha256_file(path)}
    with open(os.path.join(out, "w3_fit_report.json"), "w") as fh:
        json.dump(report, fh, indent=2)
    return report


def phase_refit(snapshot, expected_sha, corpus, out, epochs=40, batch=1024, lr=1e-3, wd=1e-4, seed=0, patience=5):
    """Imitation refit of the padded snapshot. Does not redraw hidden units."""
    w0, meta0 = residual.load_w3_snapshot(snapshot, expected_sha)
    n1, n2 = int(meta0["frozen_l1"]), int(meta0["frozen_l2"])
    if (n1, n2) != residual.W2_FROZEN:
        raise SystemExit("refused: frozen set %s/%s is not the W2 set 23/5" % (n1, n2))
    C = _load_corpus(corpus)
    _refuse_leaked_corpus(C)
    if not (np.all(w0["w3"][RX] == 0.0) and float(w0["b3"][RX]) == 0.0):
        raise SystemExit("refused: RX pad is not 0")
    tr, ho = np.flatnonzero(C["split"] == 0), np.flatnonzero(C["split"] == 1)
    rng = np.random.default_rng(seed)  # batch order only; init_scale is not applied
    fr = frozen_masks(n1, n2)
    w = {k: v.copy() for k, v in w0.items()}
    init = {k: v.copy() for k, v in w.items()}
    m = {k: np.zeros_like(v) for k, v in w.items()}
    vel = {k: np.zeros_like(x) for k, x in w.items()}
    b1, b2, t = 0.9, 0.999, 0
    best, best_w, bad, hist = np.inf, None, 0, []
    for ep in range(epochs):
        perm = rng.permutation(tr)
        for i in range(0, len(perm), batch):
            j = perm[i:i + batch]
            _, g, _ = loss_grad(w, C["X"][j], C["M"][j], C["KT"][j], C["Y"][j], fr, wd, init)
            t += 1
            for k in residual._KEYS:
                m[k] = b1 * m[k] + (1 - b1) * g[k]
                vel[k] = b2 * vel[k] + (1 - b2) * g[k] ** 2
                step = lr * (m[k] / (1 - b1 ** t)) / (np.sqrt(vel[k] / (1 - b2 ** t)) + 1e-8)
                step[fr[k]] = 0.0
                w[k] -= step
        hl = loss_grad(w, C["X"][ho], C["M"][ho], C["KT"][ho], C["Y"][ho])[0]
        hist.append({"epoch": ep, "holdout_ce": hl})
        if hl < best - 1e-5:
            best, best_w, bad = hl, {k: x.copy() for k, x in w.items()}, 0
        else:
            bad += 1
            if bad >= patience:
                break
    w = best_w
    for k in residual._KEYS:
        assert np.array_equal(w[k][fr[k]], w0[k][fr[k]]), k
    hp = {"epochs": epochs, "batch": batch, "lr": lr, "weight_decay": wd, "seed": seed, "patience": patience,
          "init_scale": None, "resample_hidden": False, "optimizer": "adam(0.9,0.999,1e-8)"}
    report = {"init": meta0, "frozen_units": {"l1": n1, "l2": n2}, "hyper": hp, "history": hist,
              "holdout": agreement(w, C, ho), "train": agreement(w, C, tr)}
    txt = residual.dump(w, "W3_candidate", True,
                        "C1p supervised refit to v10 LIVE greedy labels projected onto the 7-class menu. "
                        "raise_x started at 0. Hidden units kept from the snapshot-fixed W3. Frozen masks "
                        "are the W2 set (23 L1 + 5 L2). Candidate only: not registered, not a tip.",
                        extra={"fit": {"label_source": LABEL_SOURCE, "corpus": os.path.basename(corpus),
                                       "init_sha256": meta0["sha256"], "frozen_units": {"l1": n1, "l2": n2},
                                       "hyper": hp, "pad": "rx row and bias 0; hidden units kept",
                                       "menu": list(CLASS_NAMES)}})
    path = os.path.join(out, "w3_candidate.json")
    with open(path, "w") as fh:
        fh.write(txt)
    report["weights"] = {"path": path, "sha256": residual.sha256_file(path)}
    with open(os.path.join(out, "w3_fit_report.json"), "w") as fh:
        json.dump(report, fh, indent=2)
    return report


def field_agreement(w):
    """Agreement with v10 LIVE's recorded MAIN decisions (labels projected onto A(view)); eval only."""
    import evidence
    out = {}
    for window in (None, "initial", "new"):
        rows = list(evidence.iter_decisions(account="main", window=window))
        rr = [row_of(r["observation"], r["action"]) for r in rows]
        F = {"X": np.stack([r[0] for r in rr]), "M": np.stack([r[1] for r in rr]),
             "KT": np.array([r[2] for r in rr]), "Y": np.array([r[3] for r in rr]),
             "street": np.array([STREETS.index(r[4]) for r in rr])}
        out[window or "both"] = agreement(w, F, np.arange(len(rr)))
    out["source"] = "docs/poker/traces/2026-11-06_planA_evidence (hash-verified MAIN v10 exports only)"
    return out


def phase_report(weights_path, corpus, out):
    with open(weights_path) as fh:
        w = residual.parse(json.load(fh))
    C = _load_corpus(corpus)
    _refuse_leaked_corpus(C)
    res = {"weights_sha256": residual.sha256_file(weights_path),
           "holdout": agreement(w, C, np.flatnonzero(C["split"] == 1))}
    res["field_main_v10"] = field_agreement(w)
    pre = res["holdout"]["preflop"]["agree"]
    post = res["holdout"]["postflop"]["agree"]
    res["plan_targets"] = {"preflop_ge_0.95": pre is not None and pre >= TARGETS["preflop"],
                           "postflop_ge_0.85": post is not None and post >= TARGETS["postflop"],
                           "falsifier_preflop_lt_0.80": pre is not None and pre < TARGETS["falsifier_preflop"]}
    with open(os.path.join(out, "w3_agreement.json"), "w") as fh:
        json.dump(res, fh, indent=2)
    return res


def _refuse_out(out):
    real = os.path.realpath(out)
    if real.startswith(os.path.realpath(residual.WEIGHTS_DIR)):
        raise SystemExit("refused: --out must not be weights/ (registration is a reviewed step)")
    snap = os.path.realpath(os.path.expanduser("~/v11a_out/w3_snapshot"))
    if real == snap or real.startswith(snap + os.sep):
        raise SystemExit("refused: --out must not be $HOME/v11a_out/w3_snapshot")


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("phase", choices=("check", "corpus", "fit", "refit", "report"))
    ap.add_argument("--out", default=None)
    ap.add_argument("--deals", type=int, default=3000)
    ap.add_argument("--seed", type=int, default=31000, help="corpus seed base; keep disjoint from G2 seeds")
    ap.add_argument("--keep-views", action="store_true")
    ap.add_argument("--init", default="w1_draft.json", help="registered weights/ file; its motif units stay frozen")
    ap.add_argument("--corpus", default=None)
    ap.add_argument("--weights", default=None)
    ap.add_argument("--w3-snapshot", default=None, help="path to snapshot-fixed w3_candidate.json (refit only)")
    ap.add_argument("--w3-sha", default=residual.W3_SNAPSHOT_SHA256)
    ap.add_argument("--epochs", type=int, default=40)
    ap.add_argument("--batch", type=int, default=1024)
    ap.add_argument("--lr", type=float, default=1e-3)
    ap.add_argument("--weight-decay", type=float, default=1e-4)
    ap.add_argument("--patience", type=int, default=5)
    ap.add_argument("--fit-seed", type=int, default=0)
    ap.add_argument("--approved-w3", action="store_true", help="required for fit and refit: Jacky's separate yes")
    a = ap.parse_args(argv)
    if a.phase == "check":
        res = phase_check()
    else:
        if not a.out:
            raise SystemExit("--out is required")
        _refuse_out(a.out)
        os.makedirs(a.out, exist_ok=True)
        corpus = a.corpus or os.path.join(a.out, "corpus.npz")
        if a.phase == "corpus":
            res = phase_corpus(a.deals, a.seed, a.out, keep_views=a.keep_views)
        elif a.phase == "fit":
            if not a.approved_w3:
                raise SystemExit("refused: W3 is training and needs Jacky's separate yes (--approved-w3)")
            res = phase_fit(a.init, corpus, a.out, epochs=a.epochs, batch=a.batch, lr=a.lr,
                            wd=a.weight_decay, seed=a.fit_seed, patience=a.patience)
        elif a.phase == "refit":
            if not a.approved_w3:
                raise SystemExit("refused: C1p refit is training and needs Jacky's separate yes (--approved-w3)")
            if not a.w3_snapshot:
                raise SystemExit("--w3-snapshot is required")
            res = phase_refit(a.w3_snapshot, a.w3_sha, corpus, a.out, epochs=a.epochs, batch=a.batch,
                              lr=a.lr, wd=a.weight_decay, seed=a.fit_seed, patience=a.patience)
        else:
            res = phase_report(a.weights or os.path.join(a.out, "w3_candidate.json"), corpus, a.out)
    print(json.dumps(res, indent=2, default=str))
    return res


if __name__ == "__main__":
    main(sys.argv[1:])
