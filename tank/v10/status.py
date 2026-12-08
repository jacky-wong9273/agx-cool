"""What a continuation's run directory holds, and what the next job of ``continue.sbatch`` does with it.

    python3 -m tank.v10.status --run runs/continue_funded1
    python3 -m tank.v10.status --run runs/continue_funded1 --config tank/v10/config.continue_funded.json \\
        --out runs/continue_funded1/status.json

It reads the run directory and writes nothing there but ``--out``. The phase:

  new       no checkpoint yet: start the run from ``--config``
  train     a checkpoint before the run's end, a look in flight, the final look owed, or a
            ``run.json`` behind ``ckpt.pt``: ``train.py --resume``
  evaluate  the final look passed on the bytes of ``latest.bin``: the bar, the field reading, the export
  done      the bar and the field reading are merged, and the export is there if the bar passed
  failed    the play check stopped or failed the run: never resumed, evaluated or exported
  refused   something does not hold; ``problems`` says what

The exit status is 1 for ``refused`` and 0 otherwise. ``train.py --resume`` checks the same
things again before it trains. docs/tank/V10_CONTINUATION_RESUME.md section 6.
"""

from __future__ import annotations

import argparse
import copy
import json
import os
import sys

from . import VERSION, guard, playcheck

BAR = {"bar": "val_vs_league", "field": "field_vs_league"}
OPTIONAL_BAR = {"strong": "strong_vs_league"}
FIRSTS = (0, 200, 400, 600, 800, 1000)  # the six 200-seed chunks of continue.sbatch
EXPORT = "tank_v10_export.js"
# what a job writes in CONT before the first checkpoint; a start that died there leaves nothing else that matters
BEFORE_FIRST_SAVE = {"config.json", "workers.json", "preflight.json", "status.json", "job.lock", "train.log", "weights"}


def _json(path: str) -> dict:
    with open(path) as f:
        return json.load(f)


def _records(path: str) -> int:
    """Records in an evaluate rows file: the lines after its identity header, a torn last line aside."""
    if not os.path.exists(path):
        return 0
    n = 0
    with open(path) as f:
        for i, line in enumerate(f):
            if i == 0 or not line.strip():
                continue
            try:
                json.loads(line)
            except ValueError:
                break
            n += 1
    return n


def _looks(check: dict | None) -> list[dict]:
    out = []
    for x in (check or {}).get("looks", []):
        r = x.get("readings", {})
        names = [n for n in playcheck.ALL_READINGS if n in playcheck.READINGS or n in r]
        out.append({"iteration": x["iteration"], "final": x.get("final"), "decision": x.get("decision"), "reason": x.get("reason"),
                    **{name: r.get(name, {}).get("delta") for name in names}})  # fmt: skip
    return out


def _links(run_dir: str) -> list[str]:
    paths = set()
    for sub in ("", "weights", "check"):
        paths.update(guard.run_tree(os.path.join(run_dir, sub) if sub else run_dir))
    for name in ("run.json", "ckpt.pt", "config.json", os.path.join("weights", guard.FROZEN_FILE), os.path.join("weights", "latest.bin")):
        paths.add(os.path.abspath(os.path.join(run_dir, name)))
    return sorted(p for p in paths if os.path.islink(p))


def _same_config(given: dict, local: dict) -> bool:
    """``given`` is the file ``local`` was written from: equal but for ``rollout.workers`` (job.apply-workers)."""
    g = copy.deepcopy(given)
    if isinstance(g.get("rollout"), dict) and isinstance(local.get("rollout"), dict):
        g["rollout"]["workers"] = local["rollout"].get("workers")
    return guard.pinned(g) == guard.pinned(local) and guard.run_end(g) == guard.run_end(local)


def _read_stem(run_dir: str, stem: str) -> dict:
    b: dict = {"chunks": [f for f in FIRSTS if os.path.exists(os.path.join(run_dir, f"{stem}_{f}.json"))], "merged": False}
    path = os.path.join(run_dir, f"{stem}.json")
    if os.path.exists(path):
        try:
            r = _json(path)
            clean = all(v == 0 for k in ("errors", "faults", "forfeits") for v in r[k].values())
            b.update(merged=True, delta=r["delta"], lb=r["lb"], ub=r["ub"], clean=clean, passed=r["ub"] < 0 and clean)
        except (OSError, ValueError, KeyError, AttributeError) as e:
            b["unreadable"] = f"{path}: {e}"
    return b


def _bar(run_dir: str) -> dict:
    out: dict = {key: _read_stem(run_dir, stem) for key, stem in BAR.items()}
    for key, stem in OPTIONAL_BAR.items():
        b = _read_stem(run_dir, stem)
        if b["chunks"] or b["merged"] or "unreadable" in b:
            out[key] = b
    out["export"] = os.path.exists(os.path.join(run_dir, EXPORT))
    return out


def inspect(run_dir: str, config: str | None = None) -> dict:
    """The status record of ``run_dir``. ``config`` is the file job 1 names; later jobs need none."""
    st: dict = {"kind": "tank v10 run status", "run": run_dir, "phase": None, "problems": [], "notes": []}

    def refused(problem: str) -> dict:
        st["problems"].append(problem)
        st["phase"] = "refused"
        return st

    links = _links(run_dir)
    if links:
        return refused(f"symlinks in the run tree: {links}. Use real directories and files")
    run_json, ckpt, local_path = (os.path.join(run_dir, n) for n in ("run.json", "ckpt.pt", "config.json"))
    old = _json(run_json) if os.path.exists(run_json) else None
    if old is not None and old.get("check_failed"):
        st.update(phase="failed", iteration=old.get("iteration"), play_check={"status": (old.get("play_check") or {}).get("status"),
                  "looks": _looks(old.get("play_check"))},
                  reason=f"the in-run check failed at iteration {old.get('iteration')} (run.json check_failed): not resumed, "
                         "evaluated or exported")  # fmt: skip
        return st
    if old is not None and "check" in ((old.get("config") or {}).get("continuation") or {}):
        return refused("run.json: this run carries the retired frozen-seat check (continuation.check); it is not resumed")

    # ---- no checkpoint: job 1
    if not os.path.exists(ckpt):
        if old is not None:
            return refused(f"{run_json} without ckpt.pt: the run's checkpoint is gone. A new run uses a new directory")
        left = []
        if os.path.isdir(run_dir):
            left += [n for n in sorted(os.listdir(run_dir)) if n.removesuffix(".tmp") not in BEFORE_FIRST_SAVE]
        weights = os.path.join(run_dir, "weights")
        if os.path.isdir(weights):
            left += [os.path.join("weights", n) for n in sorted(os.listdir(weights))
                     if n != guard.FROZEN_FILE and not (n.startswith("seed_snap_") and n.endswith(".bin"))]  # fmt: skip
        if left:
            return refused(f"{run_dir} holds {left} but no ckpt.pt: a start that died before its first checkpoint. "
                           "Use a new directory (or move these away) and submit job 1 again")  # fmt: skip
        if config is None:
            return refused(f"{run_dir} has no checkpoint: job 1 names CONFIG")
        cfg = _json(config)
        bad = guard.check_config(cfg)
        if bad:
            return refused(f"{config}: " + "; ".join(bad))
        if not cfg.get("init_from") or not cfg.get("play_check"):
            return refused(f"{config}: continue.sbatch runs a continuation, a config with init_from and play_check")
        try:
            guard.check_start(cfg, run_dir)
        except guard.Refused as e:
            return refused(str(e))
        st.update(phase="new", config=config, end=guard.run_end(cfg), plan=cfg["play_check"],
                  todo="write the run-local config, preflight, train from init_from")  # fmt: skip
        return st

    # ---- a checkpoint: job 2 and later
    if old is None:
        return refused(f"{ckpt} without run.json: not a run train.py wrote")
    if not os.path.exists(local_path):
        return refused(f"no {local_path} beside ckpt.pt: a run resumes with the config it started with")
    local, first = _json(local_path), old.get("config") or {}
    if guard.pinned(local) != guard.pinned(first) or guard.run_end(local) != guard.run_end(first):
        return refused(f"{local_path} is not the config run.json records. Restore it; do not edit a run's config")
    if config is not None and not _same_config(_json(config), local):
        return refused(f"{config} is not the config this run started with ({local_path}). Jobs after the first need no CONFIG")
    bad = guard.check_config(local)
    if bad:
        return refused(f"{local_path}: " + "; ".join(bad))
    if not local.get("init_from") or not local.get("play_check"):
        return refused(f"{local_path}: not a continuation (init_from and play_check)")
    try:
        guard.check_resume(local, run_dir, local["rollout"]["workers"])
        guard.check_start(local, run_dir)
    except guard.Refused as e:
        return refused(str(e))
    import torch

    try:
        ck = torch.load(ckpt, map_location="cpu", weights_only=False)
    except Exception as e:  # a checkpoint that does not load is reported, whatever the reason
        return refused(f"{ckpt} does not load: {type(e).__name__}: {e}")
    if ck.get("version") != VERSION:
        return refused(f"{ckpt} is {ck.get('version')}, this code is {VERSION}")
    check = (ck.get("continuation") or {}).get("play_check")
    if not isinstance(check, dict):
        return refused(f"{ckpt} holds no play_check state")
    it, decisions = ck["iteration"], ck["decisions"]
    st.update(iteration=it, run_decisions=decisions, trained_decisions=local["init_from"]["trained_decisions"] + decisions,
              matches=ck["matches"], train_seconds=round(float(ck["seconds"]), 1), end=guard.run_end(local),
              jobs=[{k: j.get(k) for k in ("slurm_job_id", "host", "started", "from_iteration")} for j in old.get("jobs", [])])  # fmt: skip
    if it < old.get("iteration", 0):
        return refused(f"ckpt.pt is at iteration {it}, older than run.json's {old.get('iteration')}. Do not restore old checkpoints")
    was = old.get("play_check") or {"status": "running", "looks": []}
    seen = [x["iteration"] for x in was.get("looks", [])]
    if [x["iteration"] for x in check["looks"]][: len(seen)] != seen:
        return refused(f"run.json's looks {seen} are not the first looks of ckpt.pt")
    lag = it > old.get("iteration", 0) or len(check["looks"]) > len(seen) or check["status"] != was.get("status")
    if lag:
        st["notes"].append(f"run.json (iteration {old.get('iteration')}) is behind ckpt.pt (iteration {it}): a job ended between "
                           "the two writes. The resume rewrites run.json")  # fmt: skip
    frozen = os.path.join(run_dir, "weights", guard.FROZEN_FILE)
    want = ((old.get("initialization") or {}).get("frozen") or {}).get("sha256")
    if not os.path.isfile(frozen) or guard.file_sha(frozen) != want:
        return refused(f"{frozen} is not the frozen start {want}")
    snaps = [s["key"] for s in (ck.get("league") or {}).get("snapshots", [])]
    gone = [k for k in snaps if not os.path.isfile(os.path.join(run_dir, "weights", k + ".bin"))]
    if gone:
        return refused(f"ckpt.pt lists league snapshots that are not in {run_dir}/weights: {gone}. The past tables would "
                       "lose them; restore the files")  # fmt: skip
    st["snapshots"] = len(snaps)
    if old.get("jobs"):
        last, now = old["jobs"][-1].get("code_sha256") or {}, guard.code_files()
        changed = sorted(n for n in set(last) | set(now) if last.get(n) != now.get(n))
        if changed:
            st["notes"].append(f"tank/v10 modules changed since the last job ({old['jobs'][-1].get('slurm_job_id')}): {changed}")

    plan, cap = local["play_check"], guard.decision_cap(local)
    ended = it >= local["run"]["iterations"] or decisions >= cap
    st["play_check"] = {"status": check["status"], "looks": _looks(check), "plan_looks": plan["looks"],
                        "next_look": None if ended else next((x for x in plan["looks"] if x > it), local["run"]["iterations"])}  # fmt: skip
    if check["status"] in ("stopped", "failed"):
        st.update(phase="failed", reason=f"the play check {check['status']} the run at iteration {check['looks'][-1]['iteration']}: "
                                         "not resumed, evaluated or exported")  # fmt: skip
        return st
    if check["status"] == "running":
        done = {x["iteration"] for x in check["looks"]}
        if it not in done and (ended or it in plan["looks"]):
            tag = f"{it:06d}"
            out = os.path.join(run_dir, "check")
            st["look_in_flight"] = {"iteration": it, "final": ended, "records": {
                name: {"start": _records(os.path.join(out, f"{name}_start.rows.jsonl")),
                       "run": _records(os.path.join(out, f"{name}_{tag}.rows.jsonl"))} for name in playcheck.plan_readings(plan)}}  # fmt: skip
        st.update(phase="train", todo=("play the final look" if ended else "train to the next look or max_hours")
                  + (", after the look in flight" if "look_in_flight" in st and not ended else ""))  # fmt: skip
        return st
    final = check["looks"][-1]
    if check["status"] != "passed" or not final.get("final"):
        return refused(f"play_check status {check['status']!r} with last look {final.get('iteration')} (final {final.get('final')})")
    if lag:
        st.update(phase="train", todo="rewrite run.json and latest.bin: no iteration and no look is played")
        return st
    tag = f"{final['iteration']:06d}"
    for path in (os.path.join(run_dir, "weights", "latest.bin"), os.path.join(run_dir, "weights", f"look_{tag}.bin")):
        if not os.path.isfile(path) or guard.file_sha(path) != final["weights_sha256"]:
            return refused(f"{path} is not the weights of the final look {final['weights_sha256']}")
    if not os.path.isfile(os.path.join(run_dir, "check", f"look_{tag}.json")):
        return refused(f"check/look_{tag}.json is missing")
    bar = _bar(run_dir)
    st["bar"] = bar
    for k in ("bar", "field", *(k for k in OPTIONAL_BAR if k in bar)):
        if "unreadable" in bar[k]:
            st["notes"].append(bar[k]["unreadable"] + "; the next job merges it again")
    opt_done = all(bar[k]["merged"] for k in OPTIONAL_BAR if k in bar)
    merged = bar["bar"]["merged"] and bar["field"]["merged"] and opt_done
    done = merged and (not bar["bar"]["passed"] or bar["export"])
    st.update(phase="done" if done else "evaluate", todo=None if done else "the bar, the field reading and the export when the bar passes")
    return st


def _write(path: str, doc: dict) -> None:
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    tmp = path + ".tmp"
    with open(tmp, "w") as f:
        json.dump(doc, f, indent=1)
        f.write("\n")
    os.replace(tmp, path)


def main(argv: list[str] | None = None) -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--run", required=True, help="the run directory (CONT)")
    ap.add_argument("--config", help="the config job 1 starts from; for a later job, the same file or nothing")
    ap.add_argument("--out", help="also write the record here")
    args = ap.parse_args(argv)
    st = inspect(args.run, args.config)
    if args.out:
        _write(args.out, st)
    print(json.dumps(st, indent=1))
    line = f"phase {st['phase']}"
    if st.get("iteration") is not None:
        line += f" iteration {st['iteration']}"
    if st.get("todo"):
        line += f": {st['todo']}"
    print(line, flush=True)
    if st["phase"] == "refused":
        print("refused: " + "; ".join(st["problems"]), file=sys.stderr)
        raise SystemExit(1)


if __name__ == "__main__":
    main()
