"""Sparring clones: league opponents fitted to recorded decisions of another player.

A clone is the v10 actor fitted by maximum likelihood to the packets one player sent in
official ``training.jsonl`` exports. It is an opponent for league tables. It is never an
initialisation of the learner and never something to submit.

    python3 -m tank.v10.clones manifest --dir exports/ --out runs/clones/manifest.json
    python3 -m tank.v10.clones lock --manifest runs/clones/manifest.json --name rival_a --agent-id <uuid>
    python3 -m tank.v10.clones fit --lock tank/v10/clones/rival_a.lock.json --dir exports/ --out runs/clones/rival_a
    python3 -m tank.v10.clones check --clone runs/clones/rival_a

Rules the code enforces:

* **Identity comes from the file.** The player of a job is the ``participants`` entry of the
  seat whose rows the export holds (``agent_id``, ``version_id``, ``source_hash``). A file
  without that entry, with rows of several seats, with a job id in its name that is not the
  one in its metadata, or without a matching ``export_complete`` record is left out, and the
  manifest says why.
* **The split is by job, and by match.** Jobs of one match seed stay on one side. With
  creation times (``--created-at``) the newest fifth is held out; without them a hash of the
  seed decides.
* **A lock is written once.** ``lock`` fixes the jobs, their file hashes and their side under
  ``tank/v10/clones/<name>.lock.json`` and refuses to overwrite; a change needs a new name.
  ``fit`` reads only locked files and checks every hash.
* **Top-1 rows.** ``SPLIT_LOCK.json`` allows fitting to rows of the top-1 player only from
  jobs created after 2026-11-13T00:00:00Z. ``lock --top1`` therefore needs a creation time for
  every job and refuses any job before the cutoff. Whether a target is the top-1 player is
  something the operator has to say: nothing in an export says so.
* **A clone belongs to one front end.** ``clone.json`` records the hash of agent.js; the league
  and the preflight refuse a clone fitted with another one.

Deviation from the design note of PR #212, which sketched larger networks on the GPU: a clone
here is the same 84k-parameter actor, so it runs inside the JavaScript host like every other
seat and costs nothing extra in the rollout processes.
"""

from __future__ import annotations

import argparse
import datetime
import glob
import gzip
import hashlib
import json
import os
import re
import tempfile
from collections import Counter

import numpy as np

from tank.sim.jshost import JsHost

from . import VERSION, splits
from .spec import AGENT_JS, HERE, REPO, load

JOB = re.compile(r"[0-9a-f]{8}(-[0-9a-f]{4}){3}-[0-9a-f]{12}")
RULES = ("rsi-tank-3.1",)
TOP1_CUTOFF = "2026-11-13T00:00:00Z"
LOCK_DIR = os.path.join(HERE, "clones")
HELD_SHARE = 5  # one job in five is held out


def sha256(blob: bytes) -> str:
    return hashlib.sha256(blob).hexdigest()


def file_sha(path: str) -> str:
    with open(path, "rb") as f:
        return sha256(f.read())


def read(path: str) -> bytes:
    with open(path, "rb") as f:
        blob = f.read()
    return gzip.decompress(blob) if path.endswith(".gz") else blob


def parse(blob: bytes) -> dict:
    """One export: metadata, rows, outcome and the completion record; ``problem`` when it cannot be used."""
    meta = outcome = done = None
    rows = []
    try:
        for line in blob.splitlines():
            if not line.strip():
                continue
            r = json.loads(line)
            if "observation" in r:
                rows.append(r)
            elif r.get("type") == "metadata":
                meta = r
            elif r.get("type") == "outcome":
                outcome = r
            elif r.get("type") == "export_complete":
                done = r
    except (ValueError, AttributeError) as e:
        return {"problem": f"not JSON lines: {e}"}
    out = {"meta": meta, "rows": rows, "outcome": outcome}
    if not meta or meta.get("game_id") != "tank":
        out["problem"] = "no tank metadata record"
    elif meta.get("rules_version") not in RULES:
        out["problem"] = f"rules_version {meta.get('rules_version')!r} is not one of {list(RULES)}"
    elif meta.get("seed") is None or not meta.get("job_id"):
        out["problem"] = "metadata without seed or job id"
    elif not rows:
        out["problem"] = "no decision rows"
    elif len({r.get("seat") for r in rows}) != 1:
        out["problem"] = "rows of more than one seat"
    elif not done or not done.get("complete") or done.get("rows") != len(rows):
        out["problem"] = "no export_complete record that matches the rows"
    else:
        seat = rows[0]["seat"]
        who = [p for p in meta.get("participants") or [] if p.get("seat") == seat]
        if len(who) != 1 or not who[0].get("agent_id"):
            out["problem"] = f"participants has no identity for seat {seat}"
        else:
            out["seat"], out["who"] = seat, who[0]
    return out


def manifest(files: list[tuple[str, bytes]], created_at: dict[str, str] | None = None) -> dict:
    """One row per export file; a job that appears twice is kept once."""
    jobs, rejected, seen = [], [], set()
    for name, blob in files:
        p = parse(blob)
        base = os.path.basename(name)
        if "problem" in p:
            rejected.append({"file": base, "why": p["problem"]})
            continue
        job = p["meta"]["job_id"]
        named = JOB.search(base)
        if named and named.group(0) != job:
            rejected.append({"file": base, "why": f"file name says job {named.group(0)}, metadata says {job}"})
            continue
        if job in seen:
            rejected.append({"file": base, "why": "job already listed"})
            continue
        seen.add(job)
        who = p["who"]
        jobs.append({
            "job_id": job, "file": base, "sha256": sha256(blob), "seed": p["meta"]["seed"], "seat": p["seat"],
            "rules_version": p["meta"]["rules_version"], "agent_id": who["agent_id"], "version_id": who.get("version_id"),
            "source_hash": who.get("source_hash"), "rows": len(p["rows"]), "created_at": (created_at or {}).get(job),
            "max_ticks": ((p["outcome"] or {}).get("config") or {}).get("max_ticks", 1200),
        })  # fmt: skip
    players = Counter((j["agent_id"], j["version_id"]) for j in jobs)
    return {
        "kind": "tank v10 clone manifest", "version": VERSION, "jobs": sorted(jobs, key=lambda j: j["job_id"]), "rejected": rejected,
        "players": [{"agent_id": a, "version_id": v, "jobs": n} for (a, v), n in players.most_common()],
    }  # fmt: skip


def split(jobs: list[dict]) -> dict[str, str]:
    """job id -> "fit" | "held_out". Whole matches; newest fifth by creation time when every job has one."""
    seeds = sorted({j["seed"] for j in jobs})
    if all(j.get("created_at") for j in jobs) and jobs:
        first = {}
        for j in jobs:
            first[j["seed"]] = min(first.get(j["seed"], j["created_at"]), j["created_at"])
        order = sorted(seeds, key=lambda s: (first[s], s))
        held = set(order[len(order) - max(1, len(order) // HELD_SHARE):])
    else:
        held = {s for s in seeds if int(hashlib.sha256(str(s).encode()).hexdigest()[:8], 16) % HELD_SHARE == 0}
    return {j["job_id"]: "held_out" if j["seed"] in held else "fit" for j in jobs}


def make_lock(man: dict, name: str, agent_id: str, version_id: str | None = None, top1: bool = False) -> dict:
    if not re.fullmatch(r"[a-z0-9_]{1,40}", name):
        raise ValueError("name: lower-case letters, digits and underscores")
    jobs = [j for j in man["jobs"] if j["agent_id"] == agent_id and (version_id is None or j["version_id"] == version_id)]
    if not jobs:
        raise ValueError(f"no job of agent {agent_id}" + (f" version {version_id}" if version_id else ""))
    if top1:
        early = [j["job_id"] for j in jobs if not j.get("created_at") or j["created_at"] < TOP1_CUTOFF]
        if early:
            raise ValueError(f"top-1 rows need a creation time on or after {TOP1_CUTOFF} for every job (SPLIT_LOCK.json, "
                             f"top1_rows): {len(early)} of {len(jobs)} jobs have none or an earlier one")  # fmt: skip
    side = split(jobs)
    if len(set(side.values())) < 2:
        raise ValueError(f"{len(jobs)} jobs do not give both a fit side and a held-out side")
    return {
        "kind": "tank v10 clone lock", "name": name,
        "rule": "Written once. The jobs, their hashes and their side are fixed here; a change needs a lock under a new name.",
        "created": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "target": {"agent_id": agent_id, "version_id": version_id, "top1": top1,
                   "source_hashes": sorted({j["source_hash"] for j in jobs if j.get("source_hash")})},
        "top1_cutoff": TOP1_CUTOFF if top1 else None,
        "split": "newest fifth of the matches by creation time" if all(j.get("created_at") for j in jobs) else "hash of the match seed, one in five",
        "split_lock_sha256": file_sha(splits.LOCK),
        "jobs": [{**{k: j[k] for k in ("job_id", "file", "sha256", "seed", "seat", "rows", "created_at", "max_ticks")}, "side": side[j["job_id"]]}
                 for j in jobs],
    }  # fmt: skip


def label(lock: dict, find) -> tuple[dict, dict, dict]:
    """Rows of the locked jobs through the v10 front end. ``find(job)`` returns the file's bytes."""
    spec = load()
    parts = {"fit": [], "held_out": []}
    info: Counter = Counter()
    with tempfile.TemporaryDirectory() as tmp, JsHost() as host:
        zero = os.path.join(tmp, "zero.bin")
        np.zeros(spec["params"], "<f4").tofile(zero)
        host.put("zero", zero)
        host.load("lab", file=AGENT_JS, shared={"V10_WEIGHTS": "zero"})
        for j in lock["jobs"]:
            blob = find(j)
            if sha256(blob) != j["sha256"]:
                raise ValueError(f"{j['file']}: not the file that was locked")
            p = parse(blob)
            if "problem" in p or p["who"]["agent_id"] != lock["target"]["agent_id"]:
                raise ValueError(f"{j['file']}: {p.get('problem', 'another player')}")
            host.call("lab", "v10_reset", {"trace": True, "maxTicks": j["max_ticks"]})
            for r in p["rows"]:
                host.call("lab", "v10_label", r["observation"], r["action"])
            rec = np.frombuffer(host.call("lab", "v10_take"), dtype="<f4").reshape(-1, spec["rec"])
            lab = np.frombuffer(host.call("lab", "v10_take_labels"), dtype="<f4").reshape(-1, spec["labelCols"])
            if len(rec) != len(p["rows"]) or len(lab) != len(rec):
                raise RuntimeError(f"{j['file']}: {len(rec)} labelled rows for {len(p['rows'])} decisions")
            parts[j["side"]].append((rec, lab))
            info[j["side"] + "_jobs"] += 1
            info["loadout:" + str(p["rows"][0]["observation"]["me"].get("skill") or p["rows"][0]["action"].get("loadout") or "shield")] += 1
    data = {}
    for side, pp in parts.items():
        data[side] = {"rec": np.concatenate([r for r, _ in pp]) if pp else np.zeros((0, spec["rec"]), np.float32),
                      "lab": np.concatenate([la for _, la in pp]) if pp else np.zeros((0, spec["labelCols"]), np.float32)}  # fmt: skip
    return data["fit"], data["held_out"], dict(info)


def fit_clone(lock_path: str, find, out_dir: str, epochs: int = 30, seed: int = 0, device=None, log=None) -> dict:
    from .fit import coverage, fit

    with open(lock_path) as f:
        lock = json.load(f)
    train, held, info = label(lock, find)
    if not len(train["rec"]) or not len(held["rec"]):
        raise RuntimeError("the lock gives no rows on one side")
    actor, report = fit(load(), train, held, seed=seed, epochs=epochs, device=device, log=log)
    os.makedirs(out_dir, exist_ok=True)
    weights = os.path.join(out_dir, "weights.bin")
    actor.blob().tofile(weights)
    loadouts = Counter({k[8:]: v for k, v in info.items() if k.startswith("loadout:")})
    doc = {
        "kind": "tank v10 sparring clone", "version": VERSION, "name": lock["name"], "target": lock["target"],
        "use": "league opponent only: not an initialisation of the learner, not for submission",
        "lock": os.path.basename(lock_path), "lock_sha256": file_sha(lock_path), "agent_js_sha256": file_sha(AGENT_JS),
        "weights": "weights.bin", "weights_sha256": file_sha(weights),
        "jobs": {"fit": info.get("fit_jobs", 0), "held_out": info.get("held_out_jobs", 0)},
        "loadouts": dict(loadouts.most_common()), "loadout": loadouts.most_common(1)[0][0],
        "coverage": {"fit": coverage(train["lab"]), "held_out": coverage(held["lab"])}, "fit": report,
    }  # fmt: skip
    with open(os.path.join(out_dir, "clone.json"), "w") as f:
        json.dump(doc, f, indent=1)
        f.write("\n")
    return doc


def check_clone(clone_dir: str) -> tuple[dict | None, list[str]]:
    """A clone the league may seat: its record, and what is wrong with it (empty when usable)."""
    path = os.path.join(clone_dir, "clone.json")
    if not os.path.exists(path):
        return None, [f"{clone_dir}: no clone.json"]
    with open(path) as f:
        doc = json.load(f)
    bad = []
    w = os.path.join(clone_dir, doc.get("weights", "weights.bin"))
    if not os.path.exists(w) or file_sha(w) != doc.get("weights_sha256"):
        bad.append(f"{doc.get('name')}: weights do not match clone.json")
    elif os.path.getsize(w) != 4 * load()["params"]:
        bad.append(f"{doc.get('name')}: weights have the wrong size")
    if doc.get("agent_js_sha256") != file_sha(AGENT_JS):
        bad.append(f"{doc.get('name')}: fitted with another agent.js; fit it again")
    if doc.get("loadout") not in load()["skills"]:
        bad.append(f"{doc.get('name')}: loadout {doc.get('loadout')!r}")
    return doc, bad


def seat(clone_dir: str, mode: str = "sample") -> dict:
    """The seat spec of a clone for ``rollout.Runner``."""
    doc, bad = check_clone(clone_dir)
    if bad:
        raise ValueError("; ".join(bad))
    return {"kind": "v10", "weights": os.path.abspath(os.path.join(clone_dir, doc["weights"])), "loadout": doc["loadout"],
            "mode": mode, "name": "clone:" + doc["name"]}  # fmt: skip


def sim_export(path: str, seed: int, seat_no: int, files: list[str], agent_id: str, version_id: str = "sim", job_id: str | None = None) -> str:
    """Write an export in the official format from a match on tank.sim (dry runs and tests; not official data)."""
    import uuid

    from tank.sim.jshost import JsPolicy
    from tank.sim.match import Match

    job = job_id or str(uuid.uuid5(uuid.NAMESPACE_URL, f"tank-sim-export:{seed}:{seat_no}:{agent_id}"))
    lines = []
    with JsHost() as host:

        class Tap(JsPolicy):
            def act(self, o):
                p = super().act(o)
                lines.append({"seat": seat_no, "step": o["tick"], "observation": o, "action": p, "applied_action": {"commands": p.get("commands", [])},
                              "fault": False})  # fmt: skip
                return p

        pol = [(Tap if s == seat_no else JsPolicy)(host, f"x{s}", file=f, seed=seed * 4 + s) for s, f in enumerate(files)]
        res = Match(seed, pol).run()
    meta = {"type": "metadata", "schema": "agent-tournament.training-export.v2", "complete": False, "job_id": job, "game_id": "tank",
            "rules_version": RULES[0], "seed": seed, "simulated_by": "tank.sim (not an official export)",
            "participants": [{"seat": seat_no, "agent_id": agent_id, "version_id": version_id, "source_hash": file_sha(files[seat_no]), "team": seat_no, "role": 0}]}  # fmt: skip
    outcome = {"type": "outcome", "ranks": res["ranks"], "steps": res["ticks"], "config": {"map_size": 21, "max_ticks": 1200, "lives": 3}}
    body = "\n".join(json.dumps(x, separators=(",", ":")) for x in [meta, *lines, outcome])
    done = {"type": "export_complete", "complete": True, "rows": len(lines), "sha256": sha256(body.encode())}
    with open(path, "w") as f:
        f.write(body + "\n" + json.dumps(done) + "\n")
    return job


def dir_files(d: str) -> list[tuple[str, bytes]]:
    names = sorted(glob.glob(os.path.join(d, "**", "*_training.jsonl*"), recursive=True) + glob.glob(os.path.join(d, "**", "*.training.jsonl*"), recursive=True))
    return [(n, read(n)) for n in names]


def own_official() -> list[tuple[str, bytes]]:
    """This team's own official exports from the repository history (what the tests and the trace fit use)."""
    from tank.sim import exports

    return [(name, blob) for _date, name, blob in exports.every_export()]


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    m = sub.add_parser("manifest")
    m.add_argument("--dir", help="directory of *_training.jsonl[.gz] exports")
    m.add_argument("--own-official", action="store_true", help="this team's own official exports from the git history")
    m.add_argument("--created-at", help="JSON file: job id -> ISO creation time (from the platform's job list)")
    m.add_argument("--out", required=True)
    lk = sub.add_parser("lock")
    lk.add_argument("--manifest", required=True)
    lk.add_argument("--name", required=True)
    lk.add_argument("--agent-id", required=True)
    lk.add_argument("--version-id")
    lk.add_argument("--top1", action="store_true", help="the target is the top-1 player: every job must be after the cutoff")
    lk.add_argument("--out", help=f"default {os.path.relpath(LOCK_DIR, REPO)}/<name>.lock.json")
    ft = sub.add_parser("fit")
    ft.add_argument("--lock", required=True)
    ft.add_argument("--dir")
    ft.add_argument("--own-official", action="store_true")
    ft.add_argument("--out", required=True, help="clone directory (weights.bin, clone.json); keep it out of git")
    ft.add_argument("--epochs", type=int, default=30)
    ft.add_argument("--seed", type=int, default=0)
    ft.add_argument("--device", default="auto")
    ck = sub.add_parser("check")
    ck.add_argument("--clone", required=True)
    args = ap.parse_args()

    def files():
        if bool(args.dir) == bool(args.own_official):
            raise SystemExit("give --dir or --own-official")
        return own_official() if args.own_official else dir_files(args.dir)

    if args.cmd == "manifest":
        created = None
        if args.created_at:
            with open(args.created_at) as f:
                created = json.load(f)
        man = manifest(files(), created)
        with open(args.out, "w") as f:
            json.dump(man, f, indent=1)
            f.write("\n")
        print(json.dumps({"jobs": len(man["jobs"]), "rejected": len(man["rejected"]), "players": man["players"][:8]}, indent=1))
    elif args.cmd == "lock":
        with open(args.manifest) as f:
            man = json.load(f)
        out = args.out or os.path.join(LOCK_DIR, args.name + ".lock.json")
        if os.path.exists(out):
            raise SystemExit(f"{out} exists; a lock is never rewritten. Use a new name.")
        try:
            lock = make_lock(man, args.name, args.agent_id, args.version_id, args.top1)
        except ValueError as e:
            raise SystemExit(str(e))
        os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
        with open(out, "w") as f:
            json.dump(lock, f, indent=1)
            f.write("\n")
        print(json.dumps({"lock": out, "jobs": Counter(j["side"] for j in lock["jobs"]), "rows": sum(j["rows"] for j in lock["jobs"])}))
    elif args.cmd == "fit":
        from .train import pick_device

        by_sha = {sha256(b): b for _, b in files()}

        def find(j):
            if j["sha256"] not in by_sha:
                raise SystemExit(f"{j['file']} ({j['sha256'][:12]}) is not among the given files")
            return by_sha[j["sha256"]]

        doc = fit_clone(args.lock, find, args.out, args.epochs, args.seed, pick_device(args.device), log=lambda r: print(json.dumps(r), flush=True))
        print(json.dumps({"clone": args.out, "jobs": doc["jobs"], "coverage": doc["coverage"]["held_out"], "held_out": doc["fit"]["held_out_after"]}, indent=1))
    else:
        doc, bad = check_clone(args.clone)
        print(json.dumps({"clone": args.clone, "name": (doc or {}).get("name"), "usable": not bad, "problems": bad}))
        raise SystemExit(1 if bad else 0)


if __name__ == "__main__":
    main()
