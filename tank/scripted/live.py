"""Read-only live measurement for the TEST blocks: public jobs, board ratings, tier-adjusted rating.

    python3 -m tank.scripted.live fetch --out runs/live            # newest public tank jobs + board, no key
    python3 -m tank.scripted.live rate --data runs/live \
        --block control=testing-jw2@2026-11-06T00:00Z..2026-11-07T00:00Z \
        --block transfer=testing-jw2@2026-11-07T00:00Z..2026-11-08T00:00Z \
        --vs control --ref jacky-wong9273@2026-11-06T00:00Z..2026-11-08T00:00Z

``fetch`` sends unauthenticated GETs only (the public jobs feed and the
competition leaderboard) and merges jobs by id into ``jobs.json``, so
repeated fetches (the feed returns the newest 1,000 jobs, about 3.5 hours)
build up a window. It never sends a key and never posts.

``rate`` is the model of docs/tank/OPINION_v8_fresh.md §1e: P(a ahead of b)
= 1 / (1 + exp(-(R_a - R_b) / s)), s fitted on every rated pair in the data,
then one R per block with the opponents fixed at their board rating, 90% CI
from match bootstraps. A block is ``label=<display name>@<start>..<end>``
(UTC, by job ``created_at``). One account holds one active version at a time,
so the TEST transfer block and the v7 control block are separate windows on
the TEST entry. ``--vs`` reports each block's difference to that block with
a one-sided 90% bootstrap lower bound; the live TEST bar is that bound > 0.
"""

from __future__ import annotations

import argparse
import json
import math
import random
import sys
import time
import urllib.error
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

API = "https://agx.cool/api/v1"
TANK_ID = "4e549814-238e-529f-a048-6dc71fadd109"
JOBS = f"{API}/jobs?game_id=tank&competition_id={TANK_ID}&public_only=true&status=succeeded&limit=100&offset={{}}"
BOARD = f"{API}/competitions/{TANK_ID}/leaderboard?offset={{}}"


def _get(url: str, tries: int = 6) -> dict:
    for k in range(tries):
        req = urllib.request.Request(url, headers={"Accept": "application/json"})
        try:
            with urllib.request.urlopen(req, timeout=30) as resp:
                return json.loads(resp.read().decode())
        except urllib.error.HTTPError as e:
            if e.code != 429 or k == tries - 1:
                raise
            body = json.loads(e.read().decode() or "{}")
            time.sleep(float(body.get("retry_after") or 2 ** k))
    raise RuntimeError(url)


def fetch(out: Path, job_pages: int = 10, pause: float = 1.0) -> dict:
    out.mkdir(parents=True, exist_ok=True)
    path = out / "jobs.json"
    jobs = json.loads(path.read_text()) if path.exists() else {}
    before = len(jobs)
    for i in range(job_pages):
        items = _get(JOBS.format(i * 100)).get("items", [])
        for j in items:
            jobs[j["id"]] = j
        if len(items) < 100:
            break
        time.sleep(pause)
    path.write_text(json.dumps(jobs))
    board, off = [], 0
    while True:
        page = _get(BOARD.format(off))
        items = page.get("items", [])
        board += items
        if not items or len(board) >= page.get("total", 0):
            break
        off += len(items)
        time.sleep(pause)
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    (out / f"board_{stamp}.json").write_text(json.dumps({"fetched_at": stamp, "items": board}))
    return {"jobs": len(jobs), "new_jobs": len(jobs) - before, "board_entries": len(board), "board_file": f"board_{stamp}.json"}


def _ts(s: str) -> datetime:
    return datetime.fromisoformat(s.replace("Z", "+00:00"))


def parse_block(spec: str) -> tuple[str, str, datetime, datetime]:
    label, _, rest = spec.partition("=")
    name, _, window = rest.partition("@")
    lo, _, hi = window.partition("..")
    return label, name, _ts(lo) if lo else datetime.min.replace(tzinfo=timezone.utc), \
        _ts(hi) if hi else datetime.max.replace(tzinfo=timezone.utc)


def load(data: Path) -> tuple[list[dict], dict]:
    jobs = list(json.loads((data / "jobs.json").read_text()).values())
    boards = sorted(data.glob("board_*.json"))
    if not boards:
        raise SystemExit(f"no board_*.json in {data}")
    board = {r["display_name"]: r["rating"] for r in json.loads(boards[-1].read_text())["items"] if r.get("rating")}
    return jobs, board


def fit_scale(jobs: list[dict], board: dict) -> float:
    diffs = []
    for j in jobs:
        ps, rk = j["participants"], j["result"]["ranks"]
        for a in ps:
            for b in ps:
                if a["seat"] < b["seat"] and rk[a["seat"]] != rk[b["seat"]] and a["display_name"] in board and b["display_name"] in board:
                    diffs.append((board[a["display_name"]] - board[b["display_name"]], 1.0 if rk[a["seat"]] < rk[b["seat"]] else 0.0))

    def nll(s: float) -> float:
        t = 0.0
        for d, y in diffs:
            p = min(max(1 / (1 + math.exp(-d / s)), 1e-9), 1 - 1e-9)
            t -= y * math.log(p) + (1 - y) * math.log(1 - p)
        return t

    return float(min((nll(s), s) for s in range(50, 2001, 25))[1])


def block_obs(jobs: list[dict], board: dict, name: str, lo: datetime, hi: datetime) -> list[list[tuple]]:
    """Per match of ``name`` in the window: (opponent rating, 1 if we finished ahead) for each decided rated pair."""
    out = []
    for j in jobs:
        if not lo <= _ts(j["created_at"]) < hi:
            continue
        rk = j["result"]["ranks"]
        mine = [p["seat"] for p in j["participants"] if p["display_name"] == name]
        if not mine:
            continue
        seat = mine[0]
        obs = [(board[p["display_name"]], 1.0 if rk[seat] < rk[p["seat"]] else 0.0)
               for p in j["participants"]
               if p["seat"] != seat and p["display_name"] in board and rk[p["seat"]] != rk[seat]]
        out.append(obs + [("place", rk[seat] + 1)])
    return out


def fit_rating(matches: list[list[tuple]], s: float) -> float | None:
    obs = [o for m in matches for o in m if o[0] != "place"]
    if not obs:
        return None

    def nll(r: float) -> float:
        t = 0.0
        for ro, y in obs:
            p = min(max(1 / (1 + math.exp(-(r - ro) / s)), 1e-9), 1 - 1e-9)
            t -= y * math.log(p) + (1 - y) * math.log(1 - p)
        return t

    return float(min((nll(r), r) for r in range(0, 4501, 10))[1])


def rate(jobs: list[dict], board: dict, blocks: list[tuple], vs: str | None, boots: int = 300, seed: int = 7) -> dict:
    s = fit_scale(jobs, board)
    data = {label: block_obs(jobs, board, name, lo, hi) for label, name, lo, hi in blocks}
    rng = random.Random(seed)
    samples = {label: [] for label in data}
    for _ in range(boots):
        for label, ms in data.items():
            if ms:
                samples[label].append(fit_rating([ms[rng.randrange(len(ms))] for _ in ms], s))
    out = {"scale_s": s, "jobs": len(jobs), "blocks": {}}
    for (label, name, lo, hi) in blocks:
        ms, bs = data[label], sorted(x for x in samples[label] if x is not None)
        places = [o[1] for m in ms for o in m if o[0] == "place"]
        out["blocks"][label] = {
            "entry": name, "window": [lo.isoformat(), hi.isoformat()], "n": len(ms),
            "mean_place": sum(places) / len(places) if places else None,
            "rating": fit_rating(ms, s) if ms else None,
            "ci90": [bs[int(0.05 * len(bs))], bs[int(0.95 * len(bs)) - 1]] if bs else None,
        }
    if vs:
        base = samples[vs]
        for label in data:
            if label == vs or not samples[label] or not base:
                continue
            d = sorted(a - b for a, b in zip(samples[label], base) if a is not None and b is not None)
            point = out["blocks"][label]["rating"] - out["blocks"][vs]["rating"]
            out["blocks"][label]["vs_" + vs] = {"diff": point, "lower90_one_sided": d[int(0.10 * len(d))], "pass": d[int(0.10 * len(d))] > 0}
    return out


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("mode", choices=("fetch", "rate"))
    p.add_argument("--out", type=Path, default=Path("runs/live"))
    p.add_argument("--data", type=Path, default=Path("runs/live"))
    p.add_argument("--pages", type=int, default=10)
    p.add_argument("--block", action="append", default=[], help="label=<display name>@<start>..<end>")
    p.add_argument("--vs", default=None, help="block label to difference against")
    p.add_argument("--ref", default=None, help="extra block (e.g. MAIN v7 in the same window), same syntax without label=")
    args = p.parse_args(argv)
    if args.mode == "fetch":
        print(json.dumps(fetch(args.out, args.pages), indent=1))
        return 0
    jobs, board = load(args.data)
    blocks = [parse_block(b) for b in args.block]
    if args.ref:
        blocks.append(parse_block("ref=" + args.ref))
    print(json.dumps(rate(jobs, board, blocks, args.vs), indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
