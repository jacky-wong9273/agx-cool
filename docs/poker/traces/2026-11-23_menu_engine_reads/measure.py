"""Train-split menu count and local-engine diff.

Reads menu.json, then the 29 sealed train projections. Inner and holdout
files are hashed and not parsed. Deals no hands. Starts no GPU job.
"""

from __future__ import annotations

import hashlib
import json
import subprocess
import time
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
TRACE = Path(__file__).resolve().parent
DATA = ROOT / "poker" / "caiduo_hbc" / "data"
PROTOCOL = ROOT / "docs" / "poker" / "traces" / "2026-11-14_caiduo_hbc_line.json"
MENU_PATH = TRACE / "menu.json"
GUI_COMMIT = "917d0d6dbd0ae3f1743185b025c0e50614de484d"
BB = 100
SB = 50
STACK = 10000
POS6 = ["BTN", "SB", "BB", "UTG", "HJ", "CO"]
STREETS = ["preflop", "flop", "turn", "river"]
SIX = ("fold", "check", "call", "bet", "raise", "allin")
ENTRY_IDS = (
    "min_raise",
    "half_pot",
    "one_pot",
    "gui_open_250",
    "gui_open_300",
    "gui_threebet_850",
    "gui_threebet_1000",
    "gui_threebet_1020",
    "gui_075",
)
SOURCE_CAP = 4096 * 1024
ACTION_CAP = 64 * 1024
HEAP_CAP = 128 * 1024 * 1024


def sha256_bytes(raw: bytes) -> str:
    return hashlib.sha256(raw).hexdigest()


def sha256_file(path: Path) -> str:
    return sha256_bytes(path.read_bytes())


def half_up(cur: int, pot_after: int, numer: int, denom: int) -> int:
    """floor(cur + (numer/denom)*pot_after + 0.5) in integer arithmetic."""
    num = 2 * denom * cur + 2 * numer * pot_after + denom
    den = 2 * denom
    return num // den


def gui_075(me_bet: int, pot: int) -> int:
    """me.bet + nearest integer to 0.75*pot, ties toward the lower integer."""
    quote, rem = divmod(3 * pot, 4)
    snapped = quote + (1 if rem > 2 else 0)
    return me_bet + snapped


def load_menu() -> dict:
    menu = json.loads(MENU_PATH.read_text())
    if menu.get("declared_before_count") is not True:
        raise SystemExit("menu.json is not a pre-count declaration")
    if menu.get("uses_train_histogram") is not False:
        raise SystemExit("menu.json was marked as fit from the train histogram")
    expected = [
        "min_raise",
        "half_pot",
        "one_pot",
        "gui_open_250",
        "gui_open_300",
        "gui_threebet_850",
        "gui_threebet_1000",
        "gui_threebet_1020",
        "gui_075",
    ]
    got = [item["id"] for item in menu["entries"]]
    if got != expected:
        raise SystemExit(f"menu entries moved: {got}")
    three = menu["threebet_to"]
    if three != {"BB": 1020, "BTN": 850, "CO": 850, "HJ": 850, "SB": 1000, "UTG": 850}:
        raise SystemExit("threebet_to does not match the recorded GUI table")
    return menu


def menu_integers(obs: dict) -> dict[str, int]:
    me = obs["me"]
    cur = int(me["bet"]) + int(obs["toCall"])
    pot_after = int(obs["pot"]) + int(obs["toCall"])
    return {
        "min_raise": int(obs["minRaiseTo"]),
        "half_pot": half_up(cur, pot_after, 1, 2),
        "one_pot": half_up(cur, pot_after, 1, 1),
        "gui_open_250": 250,
        "gui_open_300": 300,
        "gui_threebet_850": 850,
        "gui_threebet_1000": 1000,
        "gui_threebet_1020": 1020,
        "gui_075": gui_075(int(me["bet"]), int(obs["pot"])),
    }


def expected_desired(obs: dict, spot: str, threebet: dict) -> float:
    me = obs["me"]
    pos = me["position"]
    if spot in ("open", "vs_limp"):
        return 300 if pos == "SB" else 250
    if spot == "vs1":
        return threebet[pos]
    if spot == "vs4":
        return int(me["bet"]) + int(me["stack"])
    if int(obs["toCall"]) > 0:
        return int(me["bet"]) + int(obs["toCall"]) + int(obs["pot"]) + int(obs["toCall"])
    return int(me["bet"]) + 0.75 * int(obs["pot"])


def gap_bucket(gap: int) -> str:
    if gap == 0:
        return "0"
    if gap == 1:
        return "1"
    if gap <= 10:
        return "2_10"
    if gap <= 50:
        return "11_50"
    if gap <= 200:
        return "51_200"
    return "gt_200"


def in_range(value: int, lo: int, hi: int) -> bool:
    return lo <= value <= hi


def put(stack, bet, inv, state, seat: int, to: int) -> bool:
    amt = int(to) - bet[seat]
    if amt < 0 or amt > stack[seat]:
        return False
    stack[seat] -= amt
    bet[seat] = int(to)
    inv[seat] += amt
    if stack[seat] == 0:
        state[seat] = "allin"
    if stack[seat] + inv[seat] != STACK:
        return False
    return True


def engine_view(stack, bet, inv, state, seat: int, curbet: int, last_raise: int, raise_ok: list[bool]) -> dict:
    """Pre-correction labels, frozen so this file still reproduces the #237 count.

    `poker.py` `observation_labels` is the corrected rule. This copy still
    names an unopened street `bet` and sets canRaise false when a shove is
    short of a full min-raise.
    """
    to_call = min(curbet - bet[seat], stack[seat])
    ins = [s for s in range(6) if state[s] == "in"]
    others_in = len(ins) - (1 if state[seat] == "in" else 0)
    max_to = bet[seat] + stack[seat]
    full_min = curbet + last_raise
    can_raise = bool(
        raise_ok[seat] and others_in >= 1 and stack[seat] > to_call and max_to >= full_min
    )
    min_to = min(full_min, max_to)
    can_allin = stack[seat] > 0
    sized_ok = can_raise and min_to <= max_to - 1
    legal = ["fold", "call"] if to_call > 0 else ["check"]
    if can_raise:
        legal.append("raise" if curbet > 0 else "bet")
    if can_allin:
        legal.append("allin")
    return {
        "toCall": to_call,
        "minRaiseTo": min_to,
        "maxRaiseTo": max_to,
        "canRaise": can_raise,
        "legal": legal,
        "pot": sum(inv),
        "stack": stack[seat],
        "bet": bet[seat],
        "invested": inv[seat],
        "state": list(state),
        "stacks": list(stack),
        "bets": list(bet),
        "invested_all": list(inv),
        "sized_ok": sized_ok,
    }


def replay(obs: dict) -> tuple[dict | None, str]:
    """Replay recorded actions from a 100bb reset. Returns (view, reason)."""
    button = obs.get("button")
    if not isinstance(button, int) or isinstance(button, bool) or not 0 <= button < 6:
        return None, "button"
    hero = obs["me"].get("seat")
    if not isinstance(hero, int) or isinstance(hero, bool) or not 0 <= hero < 6:
        return None, "hero_seat"
    stack = [STACK] * 6
    bet = [0] * 6
    inv = [0] * 6
    state = ["in"] * 6
    sbs = (button + 1) % 6
    bbs = (button + 2) % 6
    if not put(stack, bet, inv, state, sbs, SB) or not put(stack, bet, inv, state, bbs, BB):
        return None, "blind_post"
    actions = obs.get("actions")
    if not isinstance(actions, list):
        return None, "actions"
    index = 0
    target = obs.get("street")
    for street_i, street in enumerate(STREETS):
        if street_i:
            bet = [0] * 6
            curbet, last_raise = 0, BB
            ptr = (button + 1) % 6
        else:
            curbet, last_raise = BB, BB
            ptr = (bbs + 1) % 6
        raise_ok = [True] * 6
        pending = {s for s in range(6) if state[s] == "in"}
        guard = 0
        while pending:
            guard += 1
            if guard > 80:
                return None, "loop"
            live = [s for s in range(6) if state[s] != "folded"]
            if len(live) <= 1:
                break
            ins = [s for s in range(6) if state[s] == "in"]
            if len(ins) == 1 and curbet - bet[ins[0]] <= 0:
                break
            if ptr not in pending:
                ptr = (ptr + 1) % 6
                continue
            seat = ptr
            if index >= len(actions) or actions[index].get("street") != street:
                if street != target:
                    return None, "street_ended_early"
                view = engine_view(stack, bet, inv, state, seat, curbet, last_raise, raise_ok)
                view["actor"] = seat
                view["curbet"] = curbet
                view["last_raise"] = last_raise
                return view, "ok"
            act = actions[index]
            if act.get("seat") != seat or act.get("street") != street:
                return None, "actor_order"
            typ = act.get("type")
            index += 1
            if typ == "fold":
                state[seat] = "folded"
            elif typ == "check":
                pass
            elif typ in ("call", "bet", "raise", "allin"):
                raw_to = act.get("to")
                if not isinstance(raw_to, int) or isinstance(raw_to, bool):
                    return None, "action_to"
                to = int(raw_to)
                increases = typ != "call" and to > curbet
                if not put(stack, bet, inv, state, seat, to):
                    return None, "chip_put"
                if increases:
                    size = to - curbet
                    if size >= last_raise:
                        last_raise = size
                        for other in range(6):
                            if other != seat:
                                raise_ok[other] = True
                    curbet = to
                    for other in range(6):
                        if other != seat and state[other] == "in":
                            pending.add(other)
            else:
                return None, "action_type"
            pending.discard(seat)
            raise_ok[seat] = False
            ptr = (ptr + 1) % 6
        if street == target:
            return None, "street_closed"
    return None, "no_decision"


def direct_checks(obs: dict) -> list[str]:
    faults = []
    players = obs.get("players")
    me = obs.get("me") or {}
    if not isinstance(players, list) or len(players) != 6:
        return ["players"]
    seats = [p.get("seat") for p in players]
    if seats != list(range(6)):
        faults.append("seat_index")
    level = obs.get("level") or {}
    if level.get("sb") != SB or level.get("bb") != BB:
        faults.append("level")
    if obs.get("startingStack") != STACK:
        faults.append("startingStack")
    if obs.get("rules") != "rsi-poker-4.0":
        faults.append("rules_string")
    bets = []
    invested = []
    for player in players:
        if not isinstance(player.get("stack"), int) or not isinstance(player.get("invested"), int):
            faults.append("chip_type")
            return faults
        if player["stack"] + player["invested"] != STACK:
            faults.append("stack_reset")
        bets.append(player["bet"])
        invested.append(player["invested"])
        button = obs.get("button")
        if isinstance(button, int) and not isinstance(button, bool):
            expect = POS6[(player["seat"] - button) % 6]
            if player.get("position") != expect:
                faults.append("position")
    if int(obs.get("pot", -1)) != sum(invested):
        faults.append("pot")
    if not bets:
        return faults
    curbet = max(bets)
    me_bet = int(me.get("bet", -1))
    me_stack = int(me.get("stack", -1))
    expect_call = min(curbet - me_bet, me_stack)
    if obs.get("toCall") != expect_call:
        faults.append("toCall")
    if obs.get("maxRaiseTo") != me_bet + me_stack:
        faults.append("maxRaiseTo")
    legal = obs.get("legal")
    if not isinstance(legal, list):
        faults.append("legal_missing")
        return faults
    unknown = [item for item in legal if item not in SIX]
    if unknown:
        faults.append("legal_unknown")
    if ("fold" in legal) != (expect_call > 0):
        faults.append("legal_fold")
    if ("call" in legal) != (expect_call > 0):
        faults.append("legal_call")
    if ("check" in legal) != (expect_call == 0):
        faults.append("legal_check")
    if ("allin" in legal) != (me_stack > 0):
        faults.append("legal_allin")
    aggressive = [item for item in ("bet", "raise") if item in legal]
    if len(aggressive) > 1:
        faults.append("legal_both_aggr")
    if aggressive:
        want = "bet" if curbet == 0 else "raise"
        if aggressive[0] != want:
            faults.append("legal_bet_vs_raise")
    return list(dict.fromkeys(faults))


def compare_replay(obs: dict, view: dict) -> list[str]:
    faults = []
    hero = obs["me"]["seat"]
    if view["actor"] != hero:
        faults.append("actor")
    for key in ("toCall", "minRaiseTo", "maxRaiseTo", "canRaise", "pot"):
        if obs.get(key) != view[key]:
            faults.append(key)
    if obs["me"].get("stack") != view["stack"] or obs["me"].get("bet") != view["bet"]:
        faults.append("me_chips")
    if obs["me"].get("invested") != view["invested"]:
        faults.append("me_invested")
    players = obs["players"]
    for seat in range(6):
        player = players[seat]
        if player.get("stack") != view["stacks"][seat] or player.get("bet") != view["bets"][seat]:
            faults.append("player_chips")
        if player.get("invested") != view["invested_all"][seat]:
            faults.append("player_invested")
        if player.get("state") != view["state"][seat]:
            faults.append("player_state")
    if set(obs.get("legal") or []) != set(view["legal"]):
        faults.append("legal_set")
    lo = int(obs["minRaiseTo"])
    hi = int(obs["maxRaiseTo"]) - 1
    requested = obs.get("_requested")
    if requested and requested["type"] in ("bet", "raise"):
        to = requested["to"]
        if to is None or to < lo or to > hi:
            faults.append("to_interval")
    return list(dict.fromkeys(faults))


def write_gui_oracle(directory: Path) -> None:
    directory.mkdir(parents=True, exist_ok=True)
    for name in ("bot.js", "tables.js", "test_policy.js"):
        blob = subprocess.check_output(
            ["git", "show", f"{GUI_COMMIT}:poker/gui_mock1/{name}"],
            cwd=ROOT,
        )
        (directory / name).write_bytes(blob)
    (directory / "oracle.js").write_text(
        """
var fs = require("fs");
var vm = require("vm");
var dir = __dirname;
vm.runInThisContext(fs.readFileSync(dir + "/tables.js", "utf8"), {filename: "tables.js"});
vm.runInThisContext(fs.readFileSync(dir + "/bot.js", "utf8"), {filename: "bot.js"});
var lines = fs.readFileSync(process.argv[2], "utf8").split("\\n");
for (var i = 0; i < lines.length; i++) {
  if (!lines[i]) continue;
  var row = JSON.parse(lines[i]);
  var view = row.view;
  var spot = guiSpot(view);
  var desired = guiDesiredTo(view, spot);
  var sized = guiSized(view, desired);
  process.stdout.write(JSON.stringify({i: row.i, spot: spot, desired: desired, type: sized && sized.type, to: sized && sized.to}) + "\\n");
}
"""
    )


def minimal_view(obs: dict) -> dict:
    """Fields guiSpot and guiDesiredTo read. Cards are not required for the snap."""
    me = obs["me"]
    return {
        "street": obs["street"],
        "pot": obs["pot"],
        "toCall": obs["toCall"],
        "minRaiseTo": obs["minRaiseTo"],
        "maxRaiseTo": obs["maxRaiseTo"],
        "canRaise": obs["canRaise"],
        "legal": obs["legal"],
        "board": [],
        "me": {
            "seat": me["seat"],
            "cards": ["2s", "3d"],
            "stack": me["stack"],
            "bet": me["bet"],
            "invested": me["invested"],
            "position": me["position"],
        },
        "players": [
            {
                "seat": player["seat"],
                "stack": player["stack"],
                "bet": player["bet"],
                "invested": player["invested"],
                "state": player["state"],
                "position": player["position"],
            }
            for player in obs["players"]
        ],
        "actions": obs["actions"],
    }


def run_oracle(obs_rows: list[dict]) -> list[dict]:
    import tempfile

    with tempfile.TemporaryDirectory(prefix="gui-menu-") as tmp:
        directory = Path(tmp)
        write_gui_oracle(directory)
        check = subprocess.run(
            ["node", str(directory / "test_policy.js")],
            cwd=directory,
            capture_output=True,
            text=True,
        )
        if check.returncode != 0:
            raise SystemExit(f"GUI-MOCK-1 policy tests failed: {check.stderr}")
        feed = directory / "views.jsonl"
        with feed.open("w") as handle:
            for index, obs in enumerate(obs_rows):
                handle.write(json.dumps({"i": index, "view": minimal_view(obs)}) + "\n")
        proc = subprocess.run(
            ["node", str(directory / "oracle.js"), str(feed)],
            cwd=directory,
            capture_output=True,
            text=True,
        )
        if proc.returncode != 0:
            raise SystemExit(f"GUI oracle failed: {proc.stderr[-2000:]}")
        out = [json.loads(line) for line in proc.stdout.splitlines() if line]
    if len(out) != len(obs_rows) or [row["i"] for row in out] != list(range(len(obs_rows))):
        raise SystemExit("GUI oracle row count does not match train decisions")
    return out


def formula_self_check() -> None:
    if half_up(100, 250, 1, 1) != 350 or half_up(100, 250, 1, 2) != 225:
        raise SystemExit("pot half-up disagrees with the DESIGN.md 350 / 225 example")
    if gui_075(0, 400) != 300:
        raise SystemExit("0.75 pot snap disagrees with the GUI test, pot 400 -> 300")
    if gui_075(0, 6) != 4:
        raise SystemExit("0.75 pot tie did not keep the lower integer")


def artifact_sizes() -> dict:
    paths = [
        "poker/runscript.js",
        "poker/v8/export/smoke_net0.js",
        "poker/v10/export/smoke_gaussian_net0.js",
    ]
    found = {}
    for rel in paths:
        path = ROOT / rel
        found[rel] = path.stat().st_size if path.is_file() else None
    sample = json.dumps({"type": "raise", "to": 350}).encode()
    return {
        "source_cap_bytes": SOURCE_CAP,
        "source_cap_rule": "poker/v10/export_js.py rejects an export above 4096 KiB",
        "action_cap_bytes": ACTION_CAP,
        "heap_cap_bytes": HEAP_CAP,
        "per_act_seconds": 0.2,
        "cumulative_cpu_seconds": 20,
        "artifacts": found,
        "sample_action_bytes": len(sample),
        "readme_mlp_ms_per_act": 0.173,
        "readme_location": "poker/v8/README.md size/budget section",
    }


def time_lookup() -> dict:
    def act(_view: object) -> dict:
        return {"type": "check"}

    calls = 100000
    started = time.perf_counter()
    for _ in range(calls):
        act(None)
    elapsed = time.perf_counter() - started
    return {
        "calls": calls,
        "seconds": elapsed,
        "seconds_per_act": elapsed / calls,
        "what": "a one-branch Python return, the shape of a distilled table lookup, not a CFR iteration",
    }


def main() -> None:
    formula_self_check()
    menu = load_menu()
    menu_sha = sha256_file(MENU_PATH)
    protocol = json.loads(PROTOCOL.read_text())
    jobs = protocol["jobs"]
    by_role: dict[str, list[dict]] = {}
    for job in jobs:
        by_role.setdefault(job["role"], []).append(job)
    if [len(by_role[name]) for name in ("train", "inner", "holdout")] != [29, 8, 17]:
        raise SystemExit("protocol split is not 29/8/17")
    files = sorted(DATA.glob("*.jsonl"))
    if len(files) != 54:
        raise SystemExit(f"expected 54 jsonl files, found {len(files)}")
    hashed = []
    parsed_non_train = 0
    for job in jobs:
        path = DATA / f"{job['job_id']}_seat{job['seat']}.jsonl"
        raw = path.read_bytes()
        digest = sha256_bytes(raw)
        if digest != job["sha256"]:
            raise SystemExit(f"sha256 mismatch {path.name}")
        lines = raw.splitlines()
        if len(lines) - 3 != int(job["rows"]):
            raise SystemExit(f"line count mismatch {path.name}")
        record = {
            "job_id": job["job_id"],
            "role": job["role"],
            "rows": int(job["rows"]),
            "sha256": digest,
            "decisions_parsed": job["role"] == "train",
        }
        hashed.append(record)
        if job["role"] != "train":
            # The hash and the line count do not decode a decision.
            continue
    train_obs: list[dict] = []
    outcomes = []
    rules_meta = Counter()
    for job in by_role["train"]:
        path = DATA / f"{job['job_id']}_seat{job['seat']}.jsonl"
        lines = path.read_bytes().splitlines()
        meta = json.loads(lines[0])
        outcome = json.loads(lines[-2])
        rules_meta[meta.get("rules_version")] += 1
        net = outcome.get("net")
        outcomes.append(
            {
                "job_id": job["job_id"],
                "hands": outcome.get("hands"),
                "net_sum": sum(net) if isinstance(net, list) else None,
                "net_len": len(net) if isinstance(net, list) else None,
            }
        )
        for line in lines[1:-2]:
            row = json.loads(line)
            obs = row["observation"]
            obs["_requested"] = row.get("action")
            obs["_applied"] = row.get("applied_action")
            obs["_job_id"] = job["job_id"]
            train_obs.append(obs)
    if len(train_obs) != 13658:
        raise SystemExit(f"train decisions {len(train_obs)} != 13658")
    if parsed_non_train:
        raise SystemExit("inner or holdout decisions were parsed")

    oracle = run_oracle(train_obs)
    threebet = menu["threebet_to"]
    identity_miss = 0
    identity_examples = []
    for obs, snap in zip(train_obs, oracle):
        want = expected_desired(obs, snap["spot"], threebet)
        if abs(float(snap["desired"]) - float(want)) > 1e-6:
            identity_miss += 1
            if len(identity_examples) < 8:
                identity_examples.append(
                    {
                        "job_id": obs["_job_id"],
                        "hand": obs.get("hand"),
                        "street": obs.get("street"),
                        "spot": snap["spot"],
                        "node": snap["desired"],
                        "formula": want,
                    }
                )
    if identity_miss:
        raise SystemExit(f"GUI formula identity failed on {identity_miss} rows: {identity_examples}")

    entry_hits = Counter()
    street_rows = Counter()
    street_on = Counter()
    street_entry = {street: Counter() for street in STREETS}
    position_rows = Counter()
    position_on = Counter()
    match_hist = Counter()
    overlap = Counter()
    distance = Counter()
    outside = Counter()
    spot_rows = Counter()
    spot_gui_hit = Counter()
    type_counts = Counter()
    bet_raise = 0
    on_menu = 0
    applied_diff = 0
    to_interval_miss = 0
    for obs, snap in zip(train_obs, oracle):
        requested = obs["_requested"] or {}
        typ = requested.get("type")
        type_counts[typ] += 1
        if typ not in ("bet", "raise"):
            continue
        bet_raise += 1
        to = requested.get("to")
        if not isinstance(to, int) or isinstance(to, bool):
            raise SystemExit("bet/raise without integer to")
        applied = obs.get("_applied") or {}
        if applied.get("type") != typ or (typ in ("bet", "raise") and applied.get("to") != to):
            applied_diff += 1
        values = menu_integers(obs)
        lo = int(obs["minRaiseTo"])
        hi = int(obs["maxRaiseTo"]) - 1
        if to < lo or to > hi:
            to_interval_miss += 1
        hits = [name for name, value in values.items() if value == to]
        for name in hits:
            entry_hits[name] += 1
            street_entry[obs["street"]][name] += 1
        match_hist[len(hits)] += 1
        if len(hits) >= 2:
            overlap["+".join(hits)] += 1
        street_rows[obs["street"]] += 1
        position_rows[obs["me"]["position"]] += 1
        spot_rows[snap["spot"]] += 1
        if hits:
            on_menu += 1
            street_on[obs["street"]] += 1
            position_on[obs["me"]["position"]] += 1
        if snap["type"] in ("bet", "raise") and snap["to"] == to:
            spot_gui_hit[snap["spot"]] += 1
        legal_values = [value for value in values.values() if in_range(value, lo, hi)]
        if legal_values:
            distance[gap_bucket(min(abs(to - value) for value in legal_values))] += 1
        else:
            distance["no_legal_menu_integer"] += 1
        for name, value in values.items():
            if not in_range(value, lo, hi):
                outside[name] += 1

    off_menu = bet_raise - on_menu
    direct_faults = Counter()
    replay_reason = Counter()
    replay_faults = Counter()
    replay_examples = []
    direct_examples = []
    label_only = 0
    label_street = Counter()
    label_shape = Counter()
    canraise_empty = 0
    empty_street = Counter()
    empty_shape = Counter()
    canraise_other = 0
    canraise_requested = Counter()
    chip_fields = ("toCall", "minRaiseTo", "maxRaiseTo", "pot", "me_chips", "me_invested", "player_chips", "player_invested", "player_state", "actor", "to_interval")
    stack_sum = []
    legal_union = Counter()
    rules_obs = Counter()
    level_pair = Counter()
    starting = Counter()
    hands_per = Counter()
    for obs in train_obs:
        rules_obs[obs.get("rules")] += 1
        level = obs.get("level") or {}
        level_pair[(level.get("sb"), level.get("bb"))] += 1
        starting[obs.get("startingStack")] += 1
        hands_per[obs.get("handsPerRotation")] += 1
        for item in obs.get("legal") or []:
            legal_union[item] += 1
        for player in obs["players"]:
            stack_sum.append(int(player["stack"]) + int(player["invested"]))
        faults = direct_checks(obs)
        for name in faults:
            direct_faults[name] += 1
        if faults and len(direct_examples) < 12:
            direct_examples.append(
                {
                    "job_id": obs["_job_id"],
                    "hand": obs.get("hand"),
                    "rotation": obs.get("rotation"),
                    "street": obs.get("street"),
                    "faults": faults,
                }
            )
        view, reason = replay(obs)
        replay_reason[reason] += 1
        if view is None:
            if len(replay_examples) < 12:
                replay_examples.append(
                    {"job_id": obs["_job_id"], "hand": obs.get("hand"), "street": obs.get("street"), "reason": reason}
                )
            continue
        compared = compare_replay(obs, view)
        for name in compared:
            replay_faults[name] += 1
        obs_set = set(obs.get("legal") or [])
        eng_set = set(view["legal"])
        label_swap = obs.get("canRaise") == view["canRaise"] and obs_set.symmetric_difference(eng_set) <= {"bet", "raise"}
        empty_interval = (
            obs.get("canRaise") != view["canRaise"]
            and int(obs["minRaiseTo"]) == int(obs["maxRaiseTo"]) == int(view["minRaiseTo"]) == int(view["maxRaiseTo"])
        )
        if label_swap and "legal_set" in compared:
            label_only += 1
            label_street[obs.get("street")] += 1
            label_shape[
                (
                    obs.get("toCall") == 0,
                    view.get("curbet") == 0,
                    "raise" in obs_set,
                    "bet" in eng_set,
                    bool(obs.get("canRaise")),
                    bool(view["canRaise"]),
                )
            ] += 1
        elif empty_interval and "canRaise" in compared:
            canraise_empty += 1
            empty_street[obs.get("street")] += 1
            empty_shape[
                (
                    int(obs.get("toCall") or 0) > 0,
                    bool(obs.get("canRaise")),
                    bool(view["canRaise"]),
                    tuple(sorted(eng_set)),
                )
            ] += 1
            canraise_requested[(obs.get("_requested") or {}).get("type")] += 1
        elif "canRaise" in compared or "legal_set" in compared:
            canraise_other += 1
        if compared and len(replay_examples) < 12:
            replay_examples.append(
                {
                    "job_id": obs["_job_id"],
                    "hand": obs.get("hand"),
                    "street": obs.get("street"),
                    "faults": compared,
                    "actor": view["actor"],
                    "hero": obs["me"]["seat"],
                }
            )

    engine_hashes = {
        rel: sha256_file(ROOT / rel)
        for rel in ("poker/v8/poker.py", "poker/v9/poker.py", "poker/v10/poker.py")
    }
    engines_identical = len(set(engine_hashes.values())) == 1
    net_nonzero = [row for row in outcomes if row["net_sum"] != 0]
    chip_faults = {name: int(replay_faults[name]) for name in chip_fields if replay_faults[name]}
    material = []
    if not engines_identical:
        material.append("v8_v10_poker_py")
    if label_only:
        material.append("unopened_street_labeled_raise_not_bet")
    if canraise_empty:
        material.append("canraise_on_empty_size_interval")
    if canraise_other or chip_faults or replay_reason.get("ok", 0) != len(train_obs):
        material.append("action_replay_other")
    if direct_faults.keys() - {"legal_bet_vs_raise"}:
        material.extend(sorted(direct_faults.keys() - {"legal_bet_vs_raise"}))
    if to_interval_miss:
        material.append("to_interval")
    if net_nonzero:
        material.append("outcome_net")
    if rules_meta != Counter({"rsi-poker-4.1": 29}):
        material.append("metadata_rules")
    # The observation string is recorded. It is not material by itself.
    material = sorted(set(material))

    sizes = artifact_sizes()
    lookup = time_lookup()
    present_artifacts = {name: size for name, size in sizes["artifacts"].items() if size is not None}
    absent_artifacts = [name for name, size in sizes["artifacts"].items() if size is None]
    artifacts_inside = bool(present_artifacts) and all(size <= SOURCE_CAP for size in present_artifacts.values())
    lookup_inside = lookup["seconds_per_act"] < 0.2
    readme_inside = 0.173 / 1000 < 0.2
    open_a_closed = off_menu > on_menu
    open_b_closed = bool(material) or not artifacts_inside or not (lookup_inside and readme_inside)
    g1_ceiling = 13658 - bet_raise + on_menu
    if open_a_closed and open_b_closed:
        support = "neither"
    elif open_a_closed:
        support = "engine_diff_cfr_blueprint"
    elif open_b_closed:
        support = "predeclared_size_menu"
    else:
        support = "both_still_open"

    measurement = {
        "measured_on": "2026-11-23",
        "parent_tip": "38aa6dd5ee230d8e574a1f3eae8a95dd3cb163c0",
        "menu_sha256": menu_sha,
        "protocol": "docs/poker/traces/2026-11-14_caiduo_hbc_line.json",
        "train_decisions_parsed": len(train_obs),
        "inner_decisions_parsed": 0,
        "holdout_decisions_parsed": 0,
        "files": hashed,
        "gui_formula_identity_failures": identity_miss,
        "menu_count": {
            "bet_raise_rows": bet_raise,
            "on_menu": on_menu,
            "off_menu": off_menu,
            "on_menu_rate": on_menu / bet_raise,
            "entry_hits": {name: int(entry_hits[name]) for name in ENTRY_IDS},
            "rows_matching_k_entries": {str(key): int(match_hist[key]) for key in range(0, 10) if match_hist[key] or key == 0},
            "overlapping_entries": dict(overlap),
            "by_street": {
                street: {
                    "bet_raise": street_rows[street],
                    "on_menu": street_on[street],
                    "off_menu": street_rows[street] - street_on[street],
                    "entry_hits": {name: int(street_entry[street][name]) for name in ENTRY_IDS},
                }
                for street in STREETS
            },
            "by_position": {
                pos: {"bet_raise": position_rows[pos], "on_menu": position_on[pos]}
                for pos in ("BTN", "SB", "BB", "UTG", "HJ", "CO")
            },
            "distance_to_nearest_in_range_menu_integer": dict(distance),
            "entry_integer_outside_legal_interval": {name: int(outside[name]) for name in ENTRY_IDS},
            "requested_type_counts": {name: int(type_counts[name]) for name in SIX},
            "to_outside_interval": to_interval_miss,
            "applied_type_diff_on_bet_raise": applied_diff,
            "spot_conditional_gui": {
                "note": "Equals the integer guiSized emits. Not part of the union.",
                "by_spot": {
                    spot: {"bet_raise": spot_rows[spot], "gui_snap_hit": spot_gui_hit[spot]}
                    for spot in sorted(spot_rows)
                },
                "hits": sum(spot_gui_hit.values()),
                "bet_raise": bet_raise,
            },
            "g1_ceiling_if_perfect_type_and_on_menu_sizes": {
                "exact": g1_ceiling,
                "of": 13658,
                "bar": 9561,
                "reaches_bar": g1_ceiling >= 9561,
            },
            "open_a_closed": open_a_closed,
            "close_rule": "off_menu > on_menu",
        },
        "engine_diff": {
            "poker_py_sha256": engine_hashes,
            "v8_v9_v10_identical": engines_identical,
            "observation_rules": dict(rules_obs),
            "metadata_rules_version": dict(rules_meta),
            "level_sb_bb": {str(key): value for key, value in level_pair.items()},
            "startingStack": {str(key): value for key, value in starting.items()},
            "handsPerRotation": {str(key): value for key, value in hands_per.items()},
            "stack_plus_invested_min": min(stack_sum),
            "stack_plus_invested_max": max(stack_sum),
            "stack_plus_invested_not_10000": sum(1 for value in stack_sum if value != STACK),
            "legal_label_rows": {name: int(legal_union[name]) for name in SIX},
            "unopened_street_engine_says_bet_observation_says_raise": label_only,
            "unopened_label_by_street": dict(label_street),
            "unopened_label_shape": {
                "toCall_zero_curbet_zero_obs_raise_engine_bet_canraise_both_true": int(
                    label_shape.get((True, True, True, True, True, True), 0)
                ),
                "other": int(sum(label_shape.values()) - label_shape.get((True, True, True, True, True, True), 0)),
            },
            "canraise_true_with_empty_interval": canraise_empty,
            "empty_interval_by_street": dict(empty_street),
            "empty_interval_shape": {
                "tocall_positive_obs_canraise_true_engine_false_legal_allin_call_fold": int(
                    empty_shape.get((True, True, False, ("allin", "call", "fold")), 0)
                ),
                "other": int(
                    sum(empty_shape.values())
                    - empty_shape.get((True, True, False, ("allin", "call", "fold")), 0)
                ),
            },
            "canraise_empty_interval_requested_type": {name: int(canraise_requested[name]) for name in SIX},
            "unclassified_legal_or_canraise_mismatches": canraise_other,
            "chip_field_replay_faults": chip_faults,
            "direct_faults": dict(direct_faults),
            "direct_examples": direct_examples,
            "replay_reason": dict(replay_reason),
            "replay_faults": dict(replay_faults),
            "replay_examples": replay_examples,
            "outcome_net_sum_nonzero": net_nonzero,
            "outcome_hands": dict(Counter(row["hands"] for row in outcomes)),
            "side_pot_payout": "not checked; decision rows stop at this seat's turn and do not include the rest of the hand",
            "material_mismatches": material,
            "open_b_closed": open_b_closed,
        },
        "act_budget": {
            **sizes,
            "local_lookup": lookup,
            "artifacts_absent": absent_artifacts,
            "readme_mlp_times_519_decisions_seconds": 0.173 / 1000 * 519,
            "distilled_source_inside_cap": artifacts_inside,
            "distilled_lookup_inside_0_2s": lookup_inside,
            "readme_mlp_inside_0_2s": readme_inside,
            "search_inside_act": False,
            "cfr_iterations_run": 0,
            "hands_dealt_for_training": 0,
            "nash_claim": False,
        },
        "support": support,
        "bars_unchanged": {
            "G1_exact": 0.70,
            "G2_exact": 0.70,
            "G2_type": 0.85,
            "G2_postflop": 0.45,
            "G2_both_raise": 0.50,
            "G3": 0.90,
        },
    }
    out = TRACE / "measurement.json"
    out.write_text(json.dumps(measurement, indent=2, sort_keys=True) + "\n")
    print(
        json.dumps(
            {
                "bet_raise": bet_raise,
                "on_menu": on_menu,
                "off_menu": off_menu,
                "entry_hits": dict(entry_hits),
                "open_a_closed": open_a_closed,
                "open_b_closed": open_b_closed,
                "support": support,
                "material": material,
                "replay_reason": dict(replay_reason),
                "direct_faults": dict(direct_faults),
                "g1_ceiling": g1_ceiling,
                "type_counts": dict(type_counts),
                "distance": dict(distance),
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
