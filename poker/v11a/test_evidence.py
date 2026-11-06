"""Evidence tests: integrity, corrected counts, deterministic replay, provenance, pathology.

Uses only the committed archive docs/poker/traces/2026-11-06_planA_evidence/ (no fetch).
MAIN v10 and TEST v3 are never pooled. Hashless schema-v3 exports are excluded
from every hash-verified count.

    python3 test_evidence.py
"""
import json
import sys

import bootstrap  # noqa: F401
import evidence as E
import replay as R
import rules
from bots import Bridge, js_bot

HASHLESS = {"16b7a809", "2d39a0be", "c9989b95", "d1005a28"}


def _files():
    return E.training_files()


def test_archive_integrity():
    m = E.verify_manifest()
    assert m == {"files": 120, "gz_restored": 2}, m
    return m


def test_file_classes():
    fs = _files()
    cnt = {}
    for f in fs:
        if f["hash_verified"]:
            k = (f["window"], f["account"])
            cnt[k] = cnt.get(k, 0) + 1
    assert cnt == {("initial", "main"): 24, ("initial", "test"): 23, ("new", "main"): 17, ("new", "test"): 16}, cnt
    hashless = {f["job_id"][:8] for f in fs if f["hashless"]}
    assert hashless == HASHLESS, hashless
    for f in fs:
        if f["hashless"]:
            assert not f["hash_verified"] and f["schema"].endswith("v3"), f
        if f["hash_verified"]:
            assert f["tail_ok"] and f["schema"].endswith("v2")
            assert f["source_hash"] == (E.MAIN_V10_SHA if f["account"] == "main" else E.TEST_V3_SHA)
    return {"verified": {"%s/%s" % k: v for k, v in sorted(cnt.items())}, "hashless_excluded": sorted(hashless)}


def _counts(window, account, buggy=False):
    rows = list(E.iter_decisions(account=account, window=window))
    by = {}
    files = {}
    for r in rows:
        files.setdefault(r["_file"]["path"], []).append(r)
    tot = {"AA": 0, "KK": 0, "QQ": 0, "AK": 0}
    folds = 0
    aakk = 0
    nonfold = []
    for path, rr in files.items():
        if buggy:
            first = E.first_preflop_rows(rr)
            for h, r in first.items():
                ranks = "".join(sorted((c[0] for c in r["observation"]["me"]["cards"]), key="23456789TJQKA".index))
                code = {"AA": "AA", "KK": "KK", "QQ": "QQ", "AK": "AK"}.get(ranks)
                if code:
                    tot[code] += 1
            continue
        pc = E.premium_counts(rr)
        for k in tot:
            tot[k] += pc["by_code"][k]
        folds += pc["premium_first_folds"]
        aakk += pc["aakk_any_preflop_folds"]
        for h, r in E.first_preflop_rows(rr).items():
            if rules.premium_code(r["observation"]) and r["action"]["type"] != "fold":
                o = r["observation"]
                nonfold.append({"job": r["_file"]["job_id"][:8], "hand": h, "action": r["action"]["type"],
                                "position": o["me"]["position"], "toCall": o["toCall"], "pot": o["pot"],
                                "legal": o["legal"]})
    by.update(tot)
    return {"by_code": by, "n": sum(tot.values()), "folds": folds, "aakk_any_preflop_folds": aakk, "nonfold": nonfold}


def test_corrected_counts():
    main_i = _counts("initial", "main")
    assert main_i["by_code"] == {"AA": 16, "KK": 23, "QQ": 23, "AK": 58} and main_i["folds"] == 0, main_i
    bug = _counts("initial", "main", buggy=True)
    assert bug["n"] == 62 and bug["by_code"]["AK"] == 0, bug  # the 13:10 AK/KA ordering bug, reproduced
    main_n = _counts("new", "main")
    assert main_n["by_code"] == {"AA": 11, "KK": 15, "QQ": 16, "AK": 51} and main_n["folds"] == 0, main_n
    test_n = _counts("new", "test")
    assert test_n["by_code"] == {"AA": 17, "KK": 15, "QQ": 18, "AK": 49}, test_n
    assert test_n["folds"] == 98 and test_n["aakk_any_preflop_folds"] == 32, test_n
    assert test_n["nonfold"] == [{"job": "326ba02a", "hand": 87, "action": "check", "position": "BB", "toCall": 0,
                                  "pot": 350, "legal": ["check", "raise", "allin"]}], test_n["nonfold"]
    test_i = _counts("initial", "test")
    assert test_i["aakk_any_preflop_folds"] == 38, test_i
    return {"main_initial": {"n": 120, "folds": 0, "buggy_counter_n": 62}, "main_new": {"n": 93, "folds": 0},
            "test_new": {"n": 99, "folds": 98, "aakk_any_preflop_folds": 32},
            "test_initial_this_counter": {"n": test_i["n"], "folds": test_i["folds"], "by_code": test_i["by_code"],
                                          "aakk_any_preflop_folds": 38}}


def test_replay_crosscheck():
    out = [R.crosscheck("12a4ac10"), R.crosscheck("cb15c2bc")]
    for c in out:
        assert c["mismatches"] == 0 and c["rows"] == c["events"] and c["net_matches_replay"], c
    assert out[0]["opening_raise_named_bet_in_replay"] == 5
    return [{k: c[k] for k in ("job", "rows", "mismatches", "opening_raise_named_bet_in_replay", "hero_net")} for c in out]


def test_bytes_replay_and_provenance():
    br = Bridge()
    try:
        js_bot(br, "v10")
        js_bot(br, "testv3")
        v10, _ = R.replay_bytes(br, "v10", "main")
        t3, _ = R.replay_bytes(br, "testv3", "test")
        hand94 = None
        for r in t3:
            if r["job"].startswith("cb15c2bc") and r["hand"] == 94 and r["street"] == "preflop":
                hand94 = r
                break
    finally:
        br.close()
    s10, s3 = R.summarize_replay(v10), R.summarize_replay(t3)
    assert s10["decisions"] == 12789 and s10["recorded_equals_replayed"] == 12789, s10["mismatches"]
    assert s10["explain_matches_act"] == 12789 and s10["passive_fallbacks"] == 0, s10["paths"]
    assert s10["floor_scope_folds"] == 0
    raises = {w: sum(1 for r in v10 if r["window"] == w and r["replayed"]["type"] in ("raise", "bet")) for w in ("initial", "new")}
    allins = {w: sum(1 for r in v10 if r["window"] == w and r["replayed"]["type"] == "allin") for w in ("initial", "new")}
    assert raises == {"initial": 1899, "new": 1404} and allins == {"initial": 9, "new": 9}, (raises, allins)
    assert s3["decisions"] == 10137 and s3["recorded_equals_replayed"] == 10137 and s3["passive_fallbacks"] == 0
    assert set(s3["paths"]) == {"net_fold", "net_check_call"}, s3["paths"]
    assert s3["logit_absmax"]["min"] > 1e9 and s10["logit_absmax"]["max"] < 1e3, (s3["logit_absmax"], s10["logit_absmax"])
    assert hand94 and sorted(c[0] for c in hand94["cards"]) == ["A", "A"] and hand94["toCall"] == 100 \
        and hand94["pot"] == 150 and hand94["recorded"] == {"type": "fold"} and hand94["path"] == "net_fold" \
        and hand94["applied"].get("auto") is False, hand94
    return {"v10": {"decisions": 12789, "paths": s10["paths"], "passive_fallbacks": 0, "raises": raises,
                    "allins": allins, "logit_absmax": s10["logit_absmax"]},
            "testv3": {"decisions": 10137, "paths": s3["paths"], "passive_fallbacks": 0,
                       "logit_absmax": s3["logit_absmax"], "cb15c2bc_hand94": {k: hand94[k] for k in
                                                                              ("cards", "toCall", "pot", "path")}}}


def test_size_contract_trace_facts():
    s = R.size_contract_on_recorded("main")
    i, n = s["initial"], s["new"]
    assert (i["raises"], i["preflop_pot_frac_gt1_spr_gt3"], i["preflop_pot_frac_gt2_spr_gt3"]) == (1899, 1081, 704), i
    assert (n["raises"], n["preflop_pot_frac_gt1_spr_gt3"], n["preflop_pot_frac_gt2_spr_gt3"]) == (1404, 783, 504), n
    assert n["postflop_pot_frac_gt1_spr_gt3"] == 180 and n["cap_raises"] == 89 and n["cap_raises_spr_gt3"] == 0
    assert i["cap_raises_spr_gt3"] == 0 and i["allin_spr_gt3"] == 0 and n["allin_spr_gt3"] == 0
    assert abs(n["pot_frac_p50"] - 1.785) < 0.001 and abs(n["pot_frac_p90"] - 10.356) < 0.001
    for w in (i, n):
        assert w["snap"]["C1"]["preflop_gt1_spr_gt3_after_snap"] == 0
    return {"initial": {k: i[k] for k in i if k != "snap"}, "new": {k: n[k] for k in n if k != "snap"},
            "snap_C1_new": n["snap"]["C1"]["to_class"], "snap_C1x_new": n["snap"]["C1x"]["to_class"]}


def test_pathology_detector():
    out = {}
    for acct, label in (("main", "main_v10"), ("test", "test_v3")):
        for w in ("initial", "new"):
            out["%s/%s" % (label, w)] = R.pathology(R.recorded_pairs(acct, w))
    for w in ("initial", "new"):
        assert not out["main_v10/%s" % w]["pathological"], out["main_v10/%s" % w]
        t = out["test_v3/%s" % w]
        assert t["pathological"] and "fold_check_only" in t["flags"] and "premium_first_fold" in t["flags"], t
    return {k: {"flags": v["flags"], "voluntary_pct": round(v["voluntary_pct"], 2), "pf_fold_pct": round(v["pf_fold_pct"], 2)}
            for k, v in out.items()}


def test_planA_on_recorded():
    br = Bridge()
    try:
        res = R.planA_on_recorded(br)
    finally:
        br.close()
    for k, v in res.items():
        assert v["violations"] == 0 and v["py_js_action_mismatches"] == 0, (k, v["violation_examples"])
        assert not v["pathology"]["pathological"], (k, v["pathology"])
        assert v["pathology"]["premium_first_folds"] == 0 and v["pathology"]["aakk_preflop_folds"] == 0
        if k.endswith("W0_identity"):
            assert set(v["paths"]) == {"teacher"}
    return {k: {"decisions": v["decisions"], "paths": v["paths"], "violations": 0} for k, v in res.items()}


TESTS = [test_archive_integrity, test_file_classes, test_corrected_counts, test_replay_crosscheck,
         test_size_contract_trace_facts, test_pathology_detector, test_bytes_replay_and_provenance,
         test_planA_on_recorded]


def main(argv):
    res = {}
    for t in TESTS:
        res[t.__name__] = t()
        print("PASS", t.__name__, json.dumps(res[t.__name__], default=str))
    return res


if __name__ == "__main__":
    main(sys.argv[1:])
