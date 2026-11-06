"""Deterministic replay of the committed evidence (no new traces, no fitting).

1. crosscheck: training-export rows vs the platform replay's act events
   (12a4ac10 MAIN, cb15c2bc TEST): same hand, street, action, and `to`.
2. replay_bytes: the exact MAIN v10 / TEST v3 bytes re-run on every
   hash-verified recorded observation (observation_semantics =
   recorded_policy_input). Each decision gets the path that produced it:
   net_fold / net_check_call / net_raise / net_allin (argmax of finite
   logits) or passive_empty_seq / passive_null_forward /
   passive_nonfinite_logit / passive_nonfinite_to / passive_exception (the
   `passive_` fallback, which folds whenever a bet is faced). This makes v10
   fallback provenance inspectable without adding fields to the platform
   action, which accepts {type, to} only.
3. planA_on_recorded: Plan A (W0 and W1 draft, Python and JS) on the same
   observations: 0 illegal, 0 premium folds in the floor's scope, 0 jams
   above SPR 3, only menu totals.
4. pathology: a cause-agnostic detector for fold/check-only behaviour and
   premium folds. It flags; it does not explain.

    python3 replay.py --out-dir ../../docs/poker/traces/2026-11-06_planA_impl
"""
import argparse
import gzip
import json
import os
import time

import bootstrap
import evidence as E
import rules
from bots import Bridge, js_bot

VOLUNTARY = ("call", "raise", "bet", "allin")
AGGR = ("raise", "bet", "allin")


def crosscheck(prefix):
    f = next(x for x in E.training_files() if (x["job_id"] or "").startswith(prefix) and not x["supplement"])
    _, rows, outcome, _, _ = E.parse_export(f["path"])
    rep = E.read_replay(prefix)
    player = rows[0]["observation"]["player"]
    ev = [e for e in rep["streams"]["public_events"] if e.get("event") == "act" and e.get("player") == player]
    mism, bet_named = [], 0
    for r, e in zip(rows, ev):
        o, a = r["observation"], r["applied_action"]
        t = a["type"]
        # The platform lists `raise` for an opening bet (toCall 0); the replay names that act `bet`.
        if t == "raise" and e.get("action") == "bet" and int(o.get("toCall") or 0) == 0:
            t = "bet"
            bet_named += 1
        same = (o["hand"] == e["hand"] and o["street"] == e["street"] and t == e["action"]
                and (t not in ("raise", "bet") or a.get("to") == e.get("to"))
                and bool(a.get("auto")) == bool(e.get("auto")))
        if not same:
            mism.append({"step": r["step"], "row": [o["hand"], o["street"], a], "event": e})
    return {"job": f["job_id"], "account": f["account"], "rows": len(rows), "events": len(ev),
            "mismatches": len(mism), "examples": mism[:3], "opening_raise_named_bet_in_replay": bet_named,
            "net_matches_replay": (outcome or {}).get("net") == rep["descriptor"]["result"]["net"],
            "hero_net": (outcome or {}).get("net", [None] * 6)[player], "replay_faults": rep["descriptor"]["result"]["faults"]}


def replay_bytes(bridge, bot_name, account, window=None):
    """Re-run exact bytes on every hash-verified recorded observation of `account`."""
    out = []
    files = [f for f in E.training_files() if f["hash_verified"] and f["account"] == account
             and (window is None or f["window"] == window)]
    for f in files:
        _, rows, _, _, _ = E.parse_export(f["path"])
        views = [r["observation"] for r in rows]
        res = bridge.batch(bot_name, views, explain=True)
        for r, x in zip(rows, res):
            if not x.get("ok"):
                raise RuntimeError(x.get("error"))
            o = r["observation"]
            why = x.get("why") or {}
            rec = r["action"]
            out.append({
                "job": f["job_id"], "window": f["window"], "step": r["step"], "hand": o.get("hand"),
                "street": o.get("street"), "cards": o["me"]["cards"], "position": o["me"].get("position"),
                "toCall": o.get("toCall"), "pot": o.get("pot"), "legal": o.get("legal"),
                "recorded": rec, "applied": r["applied_action"], "replayed": x["action"],
                "match": x["action"] == rec, "path": why.get("path"), "matches_act": why.get("matches_act"),
                "logits": why.get("logits"), "premium": rules.premium_code(o),
                "floor_scope": rules.floor_scope(o), "spr_eff": rules.spr_eff(o),
            })
    return out, [f["job_id"] for f in files]


def summarize_replay(rows):
    paths, fold_paths = {}, {}
    for r in rows:
        paths[r["path"]] = paths.get(r["path"], 0) + 1
        if r["replayed"].get("type") == "fold":
            fold_paths[r["path"]] = fold_paths.get(r["path"], 0) + 1
    passive = [r for r in rows if (r["path"] or "").startswith("passive")]
    prem_fold = [r for r in rows if r["floor_scope"] and r["replayed"].get("type") == "fold"]
    margins = []
    for r in rows:
        lg = r.get("logits")
        if r["replayed"].get("type") == "fold" and r["path"] == "net_fold" and lg and all(
                isinstance(v, (int, float)) for v in lg):
            legal_other = [lg[1]] + ([lg[2]] if any(t in r["legal"] for t in ("raise", "bet")) else []) + \
                          ([lg[3]] if "allin" in r["legal"] else [])
            margins.append(lg[0] - max(legal_other))
    margins.sort()
    q = lambda p: margins[min(len(margins) - 1, int(p * (len(margins) - 1) + 0.5))] if margins else None
    absmax = sorted(max(abs(v) for v in r["logits"]) for r in rows
                    if r.get("logits") and all(isinstance(v, (int, float)) for v in r["logits"]))
    qa = lambda p: absmax[min(len(absmax) - 1, int(p * (len(absmax) - 1) + 0.5))] if absmax else None
    return {
        "logit_absmax": {"n": len(absmax), "min": qa(0), "p50": qa(0.5), "max": qa(1)},
        "decisions": len(rows), "recorded_equals_replayed": sum(r["match"] for r in rows),
        "mismatches": [{k: r[k] for k in ("job", "step", "hand", "recorded", "replayed", "applied", "path")}
                       for r in rows if not r["match"]][:20],
        "mismatch_n": sum(1 for r in rows if not r["match"]),
        "mismatch_auto_n": sum(1 for r in rows if not r["match"] and r["applied"].get("auto")),
        "explain_matches_act": sum(1 for r in rows if r["matches_act"]),
        "paths": paths, "fold_paths": fold_paths,
        "passive_fallbacks": len(passive),
        "passive_examples": [{k: r[k] for k in ("job", "step", "hand", "street", "toCall", "recorded", "path")}
                             for r in passive[:20]],
        "floor_scope_folds": len(prem_fold),
        "floor_scope_fold_paths": {p: sum(1 for r in prem_fold if r["path"] == p) for p in {r["path"] for r in prem_fold}},
        "net_fold_logit_margin": {"n": len(margins), "min": q(0), "p10": q(0.1), "p50": q(0.5), "p90": q(0.9),
                                  "max": q(1)},
    }


def pot_frac(o, to):
    """Grok's definition: (to - (me.bet + toCall)) / (pot + toCall)."""
    cur = int(o["me"]["bet"]) + int(o["toCall"])
    return (int(to) - cur) / float(int(o["pot"]) + int(o["toCall"]))


def size_contract_on_recorded(account="main"):
    """Recorded raise sizes by street and SPR, and where probe C1 / C1' would snap each one."""
    from bots import snap
    out = {}
    for w in ("initial", "new"):
        rs = [(r["observation"], r["action"]) for r in E.iter_decisions(account=account, window=w)
              if r["action"].get("type") in ("raise", "bet", "allin")]
        sized = [(o, a) for o, a in rs if a["type"] != "allin"]
        hi = lambda o: (rules.spr_eff(o) or 0) > 3.0
        pre = [(o, a) for o, a in sized if o["street"] == "preflop"]
        fr = sorted(pot_frac(o, a["to"]) for o, a in sized)
        q = lambda p: fr[min(len(fr) - 1, int(p * (len(fr) - 1) + 0.5))] if fr else None
        snaps = {}
        for tag, x2 in (("C1", False), ("C1x", True)):
            tally, ratios, gt1_after = {}, [], 0
            for o, a in rs:
                s = snap(o, a, x2)
                key = s["type"] if s["type"] not in ("raise", "bet") else "bucket"
                if s["type"] in ("raise", "bet"):
                    totals, _ = rules.menu(o, x2)
                    cls = next(c for c, t in totals.items() if t == s["to"])
                    key = ("RS", "RM", "RL", None, None, None, "RX")[cls - 2] if cls != rules.RX else "RX"
                    if a["type"] != "allin":
                        ratios.append(s["to"] / float(a["to"]))
                    if o["street"] == "preflop" and hi(o) and pot_frac(o, s["to"]) > 1.0 + 1e-9:
                        gt1_after += 1
                tally[key] = tally.get(key, 0) + 1
            ratios.sort()
            snaps[tag] = {"to_class": tally, "preflop_gt1_spr_gt3_after_snap": gt1_after,
                          "size_ratio_snapped_over_recorded_p50": ratios[len(ratios) // 2] if ratios else None}
        out[w] = {
            "raises": len(sized), "allins": len(rs) - len(sized),
            "preflop_raises": len(pre),
            "preflop_pot_frac_gt1_spr_gt3": sum(1 for o, a in pre if hi(o) and pot_frac(o, a["to"]) > 1),
            "preflop_pot_frac_gt2_spr_gt3": sum(1 for o, a in pre if hi(o) and pot_frac(o, a["to"]) > 2),
            "postflop_pot_frac_gt1_spr_gt3": sum(1 for o, a in sized if o["street"] != "preflop" and hi(o)
                                                 and pot_frac(o, a["to"]) > 1),
            "cap_raises": sum(1 for o, a in sized if a["to"] == int(o["maxRaiseTo"]) - 1),
            "cap_raises_spr_gt3": sum(1 for o, a in sized if a["to"] == int(o["maxRaiseTo"]) - 1 and hi(o)),
            "allin_spr_gt3": sum(1 for o, a in rs if a["type"] == "allin" and hi(o)),
            "pot_frac_p50": q(0.5), "pot_frac_p90": q(0.9),
            "snap": snaps,
        }
    return out


def pathology(pairs, min_decisions=200):
    """pairs: [(observation, action)]. Cause-agnostic flags; no root cause is inferred."""
    n = len(pairs)
    fold_legal = [(o, a) for o, a in pairs if "fold" in (o.get("legal") or []) and int(o.get("toCall") or 0) > 0]
    vol = sum(1 for _, a in pairs if a.get("type") in VOLUNTARY)
    aggr = sum(1 for _, a in pairs if a.get("type") in AGGR)
    folds_when_legal = sum(1 for _, a in fold_legal if a.get("type") == "fold")
    firsts = {}
    for o, a in pairs:
        if (o.get("street") or "preflop") == "preflop" and not rules.acted_this_street(o):
            firsts[(o.get("_job"), o.get("hand"), json.dumps(o["me"]["cards"]))] = (o, a)
    pf_n = len(firsts)
    pf_fold = sum(1 for o, a in firsts.values() if a.get("type") == "fold")
    prem = [(o, a) for o, a in firsts.values() if rules.premium_code(o)]
    prem_fold = sum(1 for o, a in prem if a.get("type") == "fold")
    aakk_fold = sum(1 for o, a in pairs if (o.get("street") or "preflop") == "preflop"
                    and rules.premium_code(o) in ("AA", "KK") and a.get("type") == "fold")
    m = {"decisions": n, "voluntary_pct": 100.0 * vol / max(1, n), "aggressive_pct": 100.0 * aggr / max(1, n),
         "fold_when_legal_pct": 100.0 * folds_when_legal / max(1, len(fold_legal)),
         "pf_first_decisions": pf_n, "pf_fold_pct": 100.0 * pf_fold / max(1, pf_n),
         "premium_first_n": len(prem), "premium_first_folds": prem_fold, "aakk_preflop_folds": aakk_fold}
    flags = []
    if n >= min_decisions and m["voluntary_pct"] < 1.0:
        flags.append("fold_check_only")
    if prem_fold > 0:
        flags.append("premium_first_fold")
    if aakk_fold > 0:
        flags.append("aakk_preflop_fold")
    if pf_n >= 100 and m["pf_fold_pct"] >= 95.0:
        flags.append("pf_fold_ge_95")
    m["flags"] = flags
    m["pathological"] = bool(set(flags) & {"fold_check_only", "premium_first_fold", "aakk_preflop_fold"})
    return m


def recorded_pairs(account, window=None):
    out = []
    for f in E.training_files():
        if not f["hash_verified"] or f["account"] != account or (window and f["window"] != window):
            continue
        _, rows, _, _, _ = E.parse_export(f["path"])
        for r in rows:
            o = dict(r["observation"])
            o["_job"] = f["job_id"]
            out.append((o, r["action"]))
    return out


def planA_on_recorded(bridge):
    from export_planA import build, check, write, EXPORTS
    from bots import planA_js_bot
    from policy import load
    from test_rules import check_action
    res = {}
    for acct in ("main", "test"):
        pairs = recorded_pairs(acct)
        views = [o for o, _ in pairs]
        for wname in ("w0_identity.json", "w1_draft.json"):
            pol = load(wname)
            src, meta = build(wname)
            check(src)
            path = write(src, os.path.join(EXPORTS, "planA_%s.js" % meta["stage"]))
            tag = "planA_js_" + meta["stage"]
            planA_js_bot(bridge, path, tag)
            js = bridge.batch(tag, [{k: v for k, v in o.items() if k != "_job"} for o in views], explain=True)
            viol, mism, paths = [], 0, {}
            acts = []
            for o, j in zip(views, js):
                v = {k: x for k, x in o.items() if k != "_job"}
                a, prov = pol.decide(v)
                paths[prov["path"]] = paths.get(prov["path"], 0) + 1
                if a != j["action"]:
                    mism += 1
                viol += check_action(v, a)
                acts.append((o, a))
            pat = pathology(acts)
            res["%s/%s" % (acct, meta["stage"])] = {
                "decisions": len(views), "violations": len(viol), "violation_examples": viol[:5],
                "py_js_action_mismatches": mism, "paths": paths,
                "floor_scope_views": sum(1 for o in views if rules.floor_scope(o)),
                "jam_floor_views": sum(1 for o in views if "allin" in (o.get("legal") or []) and not rules.jam_allowed_by_spr(o)),
                "pathology": pat,
            }
    return res


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--out-dir", default=os.path.join(bootstrap.REPO, "docs", "poker", "traces", "2026-11-06_planA_impl"))
    a = ap.parse_args(argv)
    os.makedirs(a.out_dir, exist_ok=True)
    t0 = time.time()
    br = Bridge()
    try:
        js_bot(br, "v10")
        js_bot(br, "testv3")
        out = {"evidence_zip": {"path": os.path.relpath(E.zip_path(), bootstrap.REPO), "sha256": E.ZIP_SHA256,
                                "bytes": E.ZIP_BYTES},
               "manifest": E.verify_manifest(),
               "bytes": {"v10": E.MAIN_V10_SHA, "testv3": E.TEST_V3_SHA},
               "crosscheck": [crosscheck("12a4ac10"), crosscheck("cb15c2bc")]}
        per = {}
        for bot, acct in (("v10", "main"), ("testv3", "test")):
            rows, jobs = replay_bytes(br, bot, acct)
            per[bot] = rows
            out["replay_%s" % bot] = {"account": acct, "jobs": len(jobs), "summary": summarize_replay(rows),
                                      "by_window": {w: summarize_replay([r for r in rows if r["window"] == w])
                                                    for w in ("initial", "new")}}
            with gzip.GzipFile(os.path.join(a.out_dir, "replay_%s_decisions.jsonl.gz" % bot), "wb", mtime=0) as fh:
                for r in rows:
                    fh.write((json.dumps(r, sort_keys=True, separators=(",", ":")) + "\n").encode())
        out["pathology_recorded"] = {
            "main_v10": {w: pathology(recorded_pairs("main", w)) for w in ("initial", "new")},
            "test_v3": {w: pathology(recorded_pairs("test", w)) for w in ("initial", "new")},
        }
        out["size_contract_main_v10"] = size_contract_on_recorded("main")
        out["planA_on_recorded"] = planA_on_recorded(br)
        out["seconds"] = round(time.time() - t0, 1)
    finally:
        br.close()
    with open(os.path.join(a.out_dir, "replay_summary.json"), "w") as fh:
        json.dump(out, fh, indent=1, sort_keys=True, default=str)
        fh.write("\n")
    print(json.dumps({"out": a.out_dir, "seconds": out["seconds"]}))
    return out


if __name__ == "__main__":
    main()
