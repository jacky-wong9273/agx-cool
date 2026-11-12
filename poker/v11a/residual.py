"""Residual net: 49 -> 64 -> 64 -> 7, ReLU, 7,815 parameters.

Delta = clip(net(phi), -4, +4) is added to kappa * onehot(k_T), kappa = 2.
The net can overturn the teacher only where |Delta| margins exceed 2.
There is no size head. Class 6 is raise_x (RX), the 2x-pot bucket.

7,815 = 7,750 + 65. The extra 65 numbers are one output row (64) and one
bias. D stays 49, so w1 is the same width as the 6-class net.

Weights in poker/v11a/weights/ load only when their sha256 is listed in
weights/MANIFEST.json (U9). Those committed fixtures are still 6-class and
do not parse as 7-class dims. load_fixture pads their output row with zeros
and does not rewrite them. The snapshot-fixed W3 file is not in the manifest:
load_w3_snapshot loads that one path after checking its sha256, then pads.
Paths under poker/v11/runs/ are refused outright.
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
assert DIMS == (49, 64, 64, 7)
assert N_PARAMS == 7815 and N_PARAMS <= 10000
LEGACY_DIMS = (D, H1, H2, 6)
LEGACY_PARAMS = D * H1 + H1 + H1 * H2 + H2 + H2 * 6 + 6
assert LEGACY_PARAMS == 7750 and N_PARAMS == LEGACY_PARAMS + H2 + 1
CLIP = 4.0
KAPPA = 2.0
FORMAT = "v11a-residual-1"
# Snapshot-fixed W3 on Jacky's 4080. Not in git. The leaked 6a119ecc file is not this one.
W3_SNAPSHOT_SHA256 = "1ca6ead0084ca32ab6a17595dcdcfa3acb1eb76026c4175f73900b349a826305"
LEAKED_W3_SHA256 = "6a119ecc93e6fcb05176630c9f291ceb1201b514daa0fde803b09221c887a1c1"
# W2 kept init that those frozen masks came from. Hash-checked on the 4080; not loaded here.
W2_INIT_SHA256 = "091ca4c56e547a5e28f52aa0263e67271a9a17f5e9ff5ed8d368628efb578beb"
W2_FROZEN = (23, 5)  # L1, L2. Not "freeze 0", which is what a missing top-level "units" key does.
WEIGHTS_DIR = os.path.join(bootstrap.HERE, "weights")
MANIFEST = os.path.join(WEIGHTS_DIR, "MANIFEST.json")
_KEYS = ("w1", "b1", "w2", "b2", "w3", "b3")
_SHAPES = {"w1": (H1, D), "b1": (H1,), "w2": (H2, H1), "b2": (H2,), "w3": (NC, H2), "b3": (NC,)}
LEGACY_SHAPES = {"w1": (H1, D), "b1": (H1,), "w2": (H2, H1), "b2": (H2,), "w3": (6, H2), "b3": (6,)}


class WeightRefused(Exception):
    pass


def sha256_file(path):
    with open(path, "rb") as fh:
        return hashlib.sha256(fh.read()).hexdigest()


def read_manifest():
    with open(MANIFEST) as fh:
        return json.load(fh)


def _refuse_runs(path, real):
    norm = real.replace(os.sep, "/")
    if "/poker/v11/runs/" in norm or norm.endswith("/poker/v11/runs"):
        raise WeightRefused("refused: poker/v11/runs/ is superseded and never loaded (U9): %s" % path)


def _check_path(path):
    real = os.path.realpath(path)
    _refuse_runs(path, real)
    wdir = os.path.realpath(WEIGHTS_DIR)
    if os.path.dirname(real) != wdir:
        raise WeightRefused("refused: weights must live in %s (U9): %s" % (wdir, path))
    return real


def _meta(name, got, doc, padded):
    return {"file": name, "sha256": got, "stage": doc.get("stage"), "trained": bool(doc.get("trained")),
            "padded_rx": bool(padded)}


def _checked_doc(path):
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
    return name, got, doc


def _as_matrix(doc, key, shape):
    a = np.asarray(doc[key], dtype=np.float64)
    if a.shape != shape:
        raise WeightRefused("refused: %s shape %s != %s" % (key, a.shape, shape))
    if not np.all(np.isfinite(a)):
        raise WeightRefused("refused: %s has non-finite values" % key)
    return a


def parse(doc):
    """7-class dims only. A 6-class fixture does not parse; pad it or refuse it."""
    if doc.get("format") != FORMAT or tuple(doc.get("dims") or ()) != DIMS:
        raise WeightRefused("refused: format/dims mismatch")
    return {k: _as_matrix(doc, k, _SHAPES[k]) for k in _KEYS}


def pad_six_to_seven(doc):
    """6-class (49, 64, 64, 6) -> 7-class. The new w3 row and b3 entry are 0.

    Hidden units are copied. Nothing is re-drawn from init_scale. The caller
    keeps whatever frozen mask it already had; this function does not read
    top-level "units" and does not write MANIFEST.json.
    """
    if doc.get("format") != FORMAT or tuple(doc.get("dims") or ()) != LEGACY_DIMS:
        raise WeightRefused("refused: pad expects format %s dims %s" % (FORMAT, LEGACY_DIMS))
    w = {k: _as_matrix(doc, k, LEGACY_SHAPES[k]) for k in _KEYS}
    w3 = np.zeros((NC, H2), dtype=np.float64)
    b3 = np.zeros((NC,), dtype=np.float64)
    w3[:6] = w["w3"]
    b3[:6] = w["b3"]
    w["w3"] = w3
    w["b3"] = b3
    return w


def _frozen_pair(fu):
    if "l1" in fu and "l2" in fu:
        return int(fu["l1"]), int(fu["l2"])
    if "l1_units" in fu and "l2_units" in fu:
        return int(fu["l1_units"]), int(fu["l2_units"])
    raise WeightRefused("refused: frozen_units missing l1/l2")


def frozen_counts_for_pad(doc):
    """W2 frozen set: 23 L1 and 5 L2.

    Stock phase_fit reads top-level "units" and defaults a missing key to 0,
    which would freeze nothing and then re-sample every hidden unit. A W3
    dump's weight matrix occupies the "w3" key, so an extra["w3"] metadata
    block does not survive dump(). When the file has no frozen_units dict,
    the counts are still the W2 set. Top-level "units" is ignored. A recorded
    count other than 23/5 is refused.
    """
    found = None
    w3 = doc.get("w3")
    if isinstance(w3, dict) and isinstance(w3.get("frozen_units"), dict):
        found = _frozen_pair(w3["frozen_units"])
    for key in ("fit", "w3_meta"):
        block = doc.get(key)
        if isinstance(block, dict) and isinstance(block.get("frozen_units"), dict):
            found = _frozen_pair(block["frozen_units"])
    if found is None:
        return W2_FROZEN
    if found != W2_FROZEN:
        raise WeightRefused("refused: C1p frozen set stays 23 L1 + 5 L2, file says %s L1 + %s L2" % found)
    return found


def load_weights(path):
    """Load a manifest file and parse it as 7-class. 6-class fixtures are refused."""
    name, got, doc = _checked_doc(path)
    return parse(doc), _meta(name, got, doc, padded=False)


def load_fixture(path):
    """Manifest-checked in-tree file. 6-class w0/w1 are padded; the files are not rewritten."""
    name, got, doc = _checked_doc(path)
    dims = tuple(doc.get("dims") or ())
    if dims == DIMS:
        w, padded = parse(doc), False
    elif dims == LEGACY_DIMS:
        w, padded = pad_six_to_seven(doc), True
    else:
        raise WeightRefused("refused: format/dims mismatch")
    return w, _meta(name, got, doc, padded)


def load_w3_snapshot(path, expected_sha256):
    """Load the snapshot-fixed W3 file by path and sha256, then pad raise_x to 0.

    Accepts only W3_SNAPSHOT_SHA256. Does not register the file, does not
    write MANIFEST.json, and does not resample hidden units.
    """
    if expected_sha256 != W3_SNAPSHOT_SHA256:
        raise WeightRefused("refused: path-and-sha loader accepts only %s" % W3_SNAPSHOT_SHA256)
    if expected_sha256 == LEAKED_W3_SHA256:
        raise WeightRefused("refused: leaked candidate 6a119ecc is not the snapshot-fixed W3")
    real = os.path.realpath(path)
    _refuse_runs(path, real)
    got = sha256_file(real)
    if got == LEAKED_W3_SHA256:
        raise WeightRefused("refused: leaked candidate 6a119ecc is not the snapshot-fixed W3")
    if got != W3_SNAPSHOT_SHA256:
        raise WeightRefused("refused: %s sha256 %s != %s" % (path, got, W3_SNAPSHOT_SHA256))
    with open(real) as fh:
        doc = json.load(fh)
    w = pad_six_to_seven(doc)
    n1, n2 = frozen_counts_for_pad(doc)
    if np.any(w["w3"][6] != 0.0) or w["b3"][6] != 0.0:
        raise WeightRefused("refused: RX pad is not 0")
    meta = _meta(os.path.basename(real), got, doc, padded=True)
    meta["frozen_l1"] = n1
    meta["frozen_l2"] = n2
    return w, meta


def parse_external(path):
    """Parse a 7-class file that is not in weights/ and not in the manifest.

    Used for a refit output under $HOME/v11a_out. Does not pad and does not register.
    """
    real = os.path.realpath(path)
    _refuse_runs(path, real)
    if os.path.dirname(real) == os.path.realpath(WEIGHTS_DIR):
        raise WeightRefused("refused: weights/ files must go through the manifest loader")
    with open(real) as fh:
        doc = json.load(fh)
    w = parse(doc)
    return w, _meta(os.path.basename(real), sha256_file(real), doc, padded=False)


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
