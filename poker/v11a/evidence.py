"""Reader for the committed Plan A evidence archive (read straight from the zip).

Archive: docs/poker/traces/2026-11-06_planA_evidence/agx-poker-plan-a-evidence-20261106_44f5.zip
(sha256 5c9fac8a..., 2,581,339 bytes). Collected and analysed by Grok 4.7
xhigh (bc-21f5e051), packaged byte-for-byte. MANIFEST.json inside lists
every file with its original and packaged sha256.

Two review windows:
- "initial": trace-review-20261106/ (findings 13:10 HKT, corrected 16:11)
- "new":     trace-review-20261106-1600/ (16:11 HKT)

A training export counts as hash-verified only when it is schema v2 and its
train-seat participant carries source_hash equal to the pinned MAIN v10 or
TEST v3 sha256, and its export_complete trailer sha256 matches the decision
rows. Hashless schema-v3 exports (no source_hash) are listed but always
excluded from hash-verified counts. MAIN and TEST are never pooled.
"""
import gzip
import hashlib
import io
import json
import os
import zipfile

import bootstrap
import rules

EVIDENCE_DIR = os.path.join(bootstrap.REPO, "docs", "poker", "traces", "2026-11-06_planA_evidence")
ZIP_NAME = "agx-poker-plan-a-evidence-20261106_44f5.zip"
ZIP_SHA256 = "5c9fac8a4501286e06518dba3710ef1699f7e45f6c2e7cfe83456ea117709a58"
ZIP_BYTES = 2581339
MAIN_V10_SHA = "9fb1d1cdee0b6443df60237be1ec913ff3e9e31449a191c594568f7ebefbb2fc"
TEST_V3_SHA = "799ebfe66d317495881ebbad9913ed82741c9694e50700c5b775be631d1d1c3e"
LABEL_BY_SHA = {MAIN_V10_SHA: "poker-main-v10", TEST_V3_SHA: "poker-test-v3"}
WINDOWS = {"trace-review-20261106": "initial", "trace-review-20261106-1600": "new"}

_zip = None


def zip_path():
    return os.path.join(EVIDENCE_DIR, ZIP_NAME)


def open_zip():
    global _zip
    if _zip is None:
        with open(zip_path(), "rb") as fh:
            data = fh.read()
        got = hashlib.sha256(data).hexdigest()
        if got != ZIP_SHA256 or len(data) != ZIP_BYTES:
            raise RuntimeError("evidence zip sha256/bytes mismatch: %s %d" % (got, len(data)))
        _zip = zipfile.ZipFile(io.BytesIO(data))
    return _zip


def read(name):
    return open_zip().read(name)


def manifest():
    z = open_zip()
    return json.loads(z.read(next(n for n in z.namelist() if n.endswith("MANIFEST.json"))))


def verify_manifest():
    """Every packaged file hashes to its packaged_sha256; gz files decompress to original_sha256."""
    m = manifest()
    names = set(open_zip().namelist())
    ok = gz = 0
    for f in m["files"]:
        b = read(f["packaged_path"])
        assert hashlib.sha256(b).hexdigest() == f["packaged_sha256"], f["packaged_path"]
        assert len(b) == f["packaged_bytes"], f["packaged_path"]
        if f["transform"] != "bit_identical_copy":
            raw = gzip.decompress(b)
            assert hashlib.sha256(raw).hexdigest() == f["original_sha256"], f["packaged_path"]
            assert len(raw) == f["original_bytes"]
            gz += 1
        else:
            assert f["packaged_sha256"] == f["original_sha256"]
        assert f["packaged_path"] in names
        ok += 1
    return {"files": ok, "gz_restored": gz}


def _account(path):
    parts = path.split("/")
    if "main" in parts:
        return "main"
    if "test" in parts or parts[-1].startswith("test_poker_"):
        return "test"
    return None


def parse_export(name):
    """Header, decision rows (raw bytes + parsed), outcome, trailer, and integrity facts."""
    b = read(name)
    lines = [l for l in b.split(b"\n") if l]
    header, rows, raw, outcome, trailer = None, [], [], None, None
    for l in lines:
        d = json.loads(l)
        t = d.get("type")
        if t == "metadata":
            header = d
        elif t == "outcome":
            outcome = d
        elif t == "export_complete":
            trailer = d
        elif "observation" in d:
            rows.append(d)
            raw.append(l)
    blob = b"\n".join(raw) + (b"\n" if raw else b"")
    tail_ok = bool(trailer) and trailer.get("sha256") == hashlib.sha256(blob).hexdigest() \
        and trailer.get("raw_bytes") == len(blob) and trailer.get("rows") == len(rows)
    return header, rows, outcome, trailer, tail_ok


def file_info(name):
    header, rows, outcome, trailer, tail_ok = parse_export(name)
    seat = rows[0]["seat"] if rows else header.get("seat")
    src = None
    for p in header.get("participants") or []:
        if p.get("seat") == seat and p.get("source_hash"):
            src = p["source_hash"]
    schema = header.get("schema")
    top = name.split("/")[0]
    label = LABEL_BY_SHA.get(src)
    acct = _account(name)
    verified = (schema == "agent-tournament.training-export.v2" and label is not None and tail_ok
                and ((acct == "main" and src == MAIN_V10_SHA) or (acct == "test" and src == TEST_V3_SHA)))
    return {"path": name, "window": WINDOWS.get(top, top), "account": acct, "job_id": header.get("job_id"),
            "schema": schema, "seat": seat, "source_hash": src, "label": label, "tail_ok": tail_ok,
            "rows": len(rows), "hash_verified": verified, "hashless": src is None,
            "supplement": "/supplement/" in name, "seed": header.get("seed"),
            "hero_net": (outcome or {}).get("net", [None] * 6)[seat] if outcome and seat is not None else None}


def training_files():
    out = []
    for n in sorted(open_zip().namelist()):
        if n.endswith(".jsonl"):
            out.append(file_info(n))
    return out


def iter_decisions(limit=None, account=None, verified_only=True, window=None):
    k = 0
    for f in training_files():
        if verified_only and not f["hash_verified"]:
            continue
        if account and f["account"] != account:
            continue
        if window and f["window"] != window:
            continue
        _, rows, _, _, _ = parse_export(f["path"])
        for r in rows:
            r = dict(r)
            r["_file"] = f
            yield r
            k += 1
            if limit is not None and k >= limit:
                return


def first_preflop_rows(rows):
    """The hero's first preflop decision of every hand, keyed by observation.hand."""
    first = {}
    for r in sorted(rows, key=lambda x: x["step"]):
        o = r["observation"]
        if (o.get("street") or "preflop") != "preflop":
            continue
        h = o.get("hand")
        if h not in first:
            first[h] = r
    return first


def premium_counts(rows):
    """Corrected counter: AA/KK/QQ/AK in either card order (the original AK/KA bug dropped KA).

    premium_first: hero's first preflop decision with a premium; folds = recorded action fold.
    aakk_any_preflop_folds: any preflop fold with AA/KK.
    """
    by = {"AA": 0, "KK": 0, "QQ": 0, "AK": 0}
    folds = []
    for h, r in sorted(first_preflop_rows(rows).items()):
        code = rules.premium_code(r["observation"])
        if code:
            by[code] += 1
            if (r.get("action") or {}).get("type") == "fold":
                folds.append({"hand": h, "step": r["step"], "code": code, "cards": r["observation"]["me"]["cards"],
                              "toCall": r["observation"].get("toCall"), "pot": r["observation"].get("pot")})
    aakk = []
    for r in rows:
        o = r["observation"]
        if (o.get("street") or "preflop") == "preflop" and rules.premium_code(o) in ("AA", "KK") \
                and (r.get("action") or {}).get("type") == "fold":
            aakk.append({"hand": o.get("hand"), "step": r["step"], "cards": o["me"]["cards"]})
    return {"by_code": by, "premium_first_n": sum(by.values()), "premium_first_folds": len(folds),
            "fold_spots": folds, "aakk_any_preflop_folds": len(aakk), "aakk_fold_spots": aakk}


def read_replay(job_prefix):
    """Gzipped replay supplement for a job prefix (12a4ac10 MAIN, cb15c2bc TEST)."""
    name = next(n for n in open_zip().namelist() if "replay_" in n and job_prefix in n)
    return json.loads(gzip.decompress(read(name)))
