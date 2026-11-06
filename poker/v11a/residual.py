"""Residual net: 49 -> 64 -> 64 -> 6, ReLU, 7,750 parameters. PLAN_v11_A_hybrid.md §4.4.

Delta = clip(net(phi), -4, +4) is added to kappa * onehot(k_T), kappa = 2.
The net can overturn the teacher only where |Delta| margins exceed 2.

Weights load only from in-tree JSON files under poker/v11a/weights/ whose
sha256 is listed in weights/MANIFEST.json (U9). Paths under poker/v11/runs/
(the superseded tree) are refused outright.
"""
import hashlib
import json
import os

import numpy as np

import bootstrap
from phi import D
from rules import NC

H1 = 64
H2 = 64
DIMS = (D, H1, H2, NC)
N_PARAMS = D * H1 + H1 + H1 * H2 + H2 + H2 * NC + NC
assert N_PARAMS == 7750 and N_PARAMS <= 10000
CLIP = 4.0
KAPPA = 2.0
FORMAT = "v11a-residual-1"
WEIGHTS_DIR = os.path.join(bootstrap.HERE, "weights")
MANIFEST = os.path.join(WEIGHTS_DIR, "MANIFEST.json")
_KEYS = ("w1", "b1", "w2", "b2", "w3", "b3")
_SHAPES = {"w1": (H1, D), "b1": (H1,), "w2": (H2, H1), "b2": (H2,), "w3": (NC, H2), "b3": (NC,)}


class WeightRefused(Exception):
    pass


def sha256_file(path):
    with open(path, "rb") as fh:
        return hashlib.sha256(fh.read()).hexdigest()


def read_manifest():
    with open(MANIFEST) as fh:
        return json.load(fh)


def _check_path(path):
    real = os.path.realpath(path)
    norm = real.replace(os.sep, "/")
    if "/poker/v11/runs/" in norm or norm.endswith("/poker/v11/runs"):
        raise WeightRefused("refused: poker/v11/runs/ is superseded and never loaded (U9): %s" % path)
    wdir = os.path.realpath(WEIGHTS_DIR)
    if os.path.dirname(real) != wdir:
        raise WeightRefused("refused: weights must live in %s (U9): %s" % (wdir, path))
    return real


def load_weights(path):
    """Load and verify. Returns (weights dict of np arrays, meta dict)."""
    real = _check_path(path)
    name = os.path.basename(real)
    entry = read_manifest().get("files", {}).get(name)
    if not entry:
        raise WeightRefused("refused: %s has no committed sha256 in weights/MANIFEST.json (U9)" % name)
    got = sha256_file(real)
    if got != entry["sha256"]:
        raise WeightRefused("refused: %s sha256 %s != manifest %s (U9)" % (name, got, entry["sha256"]))
    with open(real) as fh:
        doc = json.load(fh)
    return parse(doc), {"file": name, "sha256": got, "stage": doc.get("stage"), "trained": bool(doc.get("trained"))}


def parse(doc):
    if doc.get("format") != FORMAT or tuple(doc.get("dims") or ()) != DIMS:
        raise WeightRefused("refused: format/dims mismatch")
    w = {}
    for k in _KEYS:
        a = np.asarray(doc[k], dtype=np.float64)
        if a.shape != _SHAPES[k]:
            raise WeightRefused("refused: %s shape %s != %s" % (k, a.shape, _SHAPES[k]))
        if not np.all(np.isfinite(a)):
            raise WeightRefused("refused: %s has non-finite values" % k)
        w[k] = a
    return w


def zeros():
    return {k: np.zeros(_SHAPES[k]) for k in _KEYS}


def dump(w, stage, trained, notes, extra=None):
    """Canonical JSON text: fixed key order, floats via repr (shortest round-trip)."""
    doc = {"format": FORMAT, "dims": list(DIMS), "n_params": N_PARAMS, "stage": stage,
           "trained": bool(trained), "notes": notes}
    if extra:
        doc.update(extra)
    for k in _KEYS:
        doc[k] = np.asarray(w[k], dtype=np.float64).tolist()
    return json.dumps(doc, indent=None, separators=(",", ":"), sort_keys=False) + "\n"


def register(path, note):
    """Explicit step that records a weight file's sha256 in the manifest. Commit both files."""
    real = os.path.realpath(path)
    if os.path.dirname(real) != os.path.realpath(WEIGHTS_DIR):
        raise WeightRefused("refused: register only files in weights/")
    man = read_manifest() if os.path.exists(MANIFEST) else {"files": {}}
    man.setdefault("files", {})[os.path.basename(real)] = {"sha256": sha256_file(real), "note": note}
    with open(MANIFEST, "w") as fh:
        json.dump(man, fh, indent=2, sort_keys=True)
        fh.write("\n")
    return man


def _lin(w, b, x):
    # Left-to-right sums (cumsum, not BLAS) so the JS loop gives the same bits.
    return np.cumsum(w * x, axis=1)[:, -1] + b


def forward(w, x):
    """Raw net output (before clip), float64."""
    h = np.maximum(0.0, _lin(w["w1"], w["b1"], x))
    h = np.maximum(0.0, _lin(w["w2"], w["b2"], h))
    return _lin(w["w3"], w["b3"], h)


def delta(w, x):
    return np.clip(forward(w, x), -CLIP, CLIP)


def count_params(w):
    return int(sum(np.asarray(w[k]).size for k in _KEYS))
