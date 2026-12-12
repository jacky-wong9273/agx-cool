"""Synthetic match files in the official trace formats, for tests and the dry run.

NOT official traces. A `poker.sim` match is played at 6-max 50/100 with our
participant driven by a cash-rnn checkpoint's int8 sampled export policy (the
policy `export_rnn.render(source, "sample", "int8")` computes) and the other
five by scripted choosers whose bet sizes are jittered off the nine-action grid.
The match is written as a job JSON, a training export (v2 with that export's
code sha256 as `source_hash`, or v3 without one), a public replay, and a corpus
`manifest.json`. Every file carries a top-level `synthetic` note, which
`traces.py` refuses unless `allow_synthetic` is set, and every dataset built
from them says `"synthetic": true`.

The job JSON gives the display name `jacky-wong9273` to a participant that is
NOT ours (`is_mine` false), so a loader that attributed by display name would
pick the wrong seat. Our participant is not 0 and its chair moves every phase.
"""

from __future__ import annotations

import hashlib
import json
import random
import uuid
from pathlib import Path

import numpy as np
import torch

from poker.sim.cards import card_str
from poker.sim.holdem import Hand
from poker.train import actions as act
from poker.train import traces as tr
from poker.train.features_rnn import EncoderRNN, quantize_v2
from poker.train.model import build_model
from poker.train.model_rnn import batch_to_tensors_rnn
from poker.train.official import HANDS_PER_ROTATION, OFFICIAL_BLINDS, official_action_types, official_view

NOTE = "poker.train trace_fixture: a poker.sim match in the official file formats for tests; not an official trace"
FIXTURE_COMPETITION = "synthetic-fixture"
RULES_STRING = "rsi-poker-4.0"
DECOY_NAME = "jacky-wong9273"
STYLES = {"tight": (0.55, 0.35, 0.10), "loose": (0.25, 0.55, 0.20), "aggressive": (0.25, 0.35, 0.40)}


def _fixture_job_id(seed: int) -> str:
    return str(uuid.uuid5(uuid.NAMESPACE_URL, f"poker.train.trace_fixture/{seed}"))


class _OurPolicy:
    def __init__(self, ckpt: str | Path, rng: np.random.Generator, policy: str = "sample") -> None:
        from poker.train import export_rnn

        source = export_rnn.load_source(ckpt)
        rendered = export_rnn.render(source, policy, "int8")
        self.policy = policy
        self.code_sha256 = hashlib.sha256(rendered.text.encode("utf-8")).hexdigest()
        self.fractions = tuple(source.cfg.raise_fractions)
        self.encoder = EncoderRNN(self.fractions, source.cfg.mc_samples, ban_free_fold=source.cfg.ban_free_fold)
        self.model = build_model(source.model_config)
        self.model.load_state_dict({key: value.float() for key, value in {**source.weights, **rendered.exported}.items()})
        self.model.eval()
        self.rng = rng

    def act(self, view: dict) -> dict:
        batch = quantize_v2(self.encoder.encode_batch([view]))
        with torch.inference_mode():
            logits, _ = self.model(**batch_to_tensors_rnn({key: batch[key] for key in
                                                            ("scalars", "hand_class", "street", "tokens",
                                                             "token_mask", "legal")}))
        probs = torch.softmax(logits.float(), dim=-1)[0].numpy().astype(np.float64)
        probs = np.where(batch["legal"][0], probs, 0.0)
        if self.policy == "greedy":
            index = int(np.argmax(probs))
        else:
            index = int(self.rng.choice(len(probs), p=probs / probs.sum()))
        return act.decode(index, view, self.fractions)


def _scripted(view: dict, style: str, rng: random.Random) -> dict:
    """A public-facts chooser with sizes off the cash-rnn grid. Never folds when checking is free."""
    legal = view["legal"]
    fold_p, call_p, raise_p = STYLES[style]
    if "fold" not in legal:
        fold_p = 0.0
    if not view["canRaise"]:
        raise_p *= 0.3 if "allin" in legal else 0.0
    roll = rng.random() * (fold_p + call_p + raise_p)
    if roll < fold_p:
        return {"type": "fold"}
    if roll < fold_p + call_p:
        return {"type": "check" if "check" in legal else "call"}
    if not view["canRaise"] or view["minRaiseTo"] >= view["maxRaiseTo"] or rng.random() < 0.08:
        return {"type": "allin"} if "allin" in legal else {"type": "check" if "check" in legal else "call"}
    curbet = max(row["bet"] for row in view["players"])
    to = int(curbet + rng.choice((0.4, 0.66, 1.1, 2.0)) * (view["pot"] + view["toCall"])) + rng.randint(-37, 37)
    to = min(max(to, view["minRaiseTo"]), view["maxRaiseTo"] - 1)
    return {"type": "raise" if "raise" in legal else "bet", "to": to}


def _sim_requested(requested: dict, obs: dict) -> tuple[dict, bool]:
    """Translate an action against a platform-vocabulary view into a `poker.sim` action and `auto` flag."""
    kind = requested["type"]
    if kind in ("bet", "raise"):
        if not obs["canRaise"]:
            if requested["to"] < 1 and "check" in obs["legal"]:
                return {"type": "check"}, True
            return {"type": "allin"}, True
        return {"type": "raise" if "raise" in obs["legal"] else "bet", "to": requested["to"]}, False
    return dict(requested), False


class _Phase:
    def __init__(self, seating, hand, rotation, rotation_hand, recent):
        self.players = list(seating)
        self.hand, self.rotation, self.rotation_hand = hand, rotation, rotation_hand
        self.hands_per_rotation = HANDS_PER_ROTATION
        self.recent = list(recent)


def _settlement(result: dict) -> tuple[list[int], list[tuple[int, int]]]:
    """Chips won from pots of two or more contributors (the official `awards`), and uncalled refunds."""
    won = [0] * tr.SEATS
    uncalled: list[tuple[int, int]] = []
    previous = 0
    for layer in result["layers"]:
        step = layer["level"] - previous
        previous = layer["level"]
        if step > 0 and layer["amount"] // step >= 2:
            for paid in layer["paid"]:
                won[paid["seat"]] += paid["chips"]
        elif step > 0:
            uncalled.append((layer["paid"][0]["seat"], layer["amount"]))
    return won, uncalled


def play_match(ckpt: str | Path, *, seed: int = 1, hands: int = 48, participant: int = 3,
               policy: str = "sample") -> dict:
    """Play the synthetic match. Returns events, our export rows, nets, and our policy's code sha256."""
    if not 1 <= hands <= 240 or not tr._is_index(participant) or policy not in ("sample", "greedy"):
        raise ValueError("hands must be 1..240, participant 0..5, policy sample or greedy")
    rng = random.Random(seed)
    ours = _OurPolicy(ckpt, np.random.default_rng(seed), policy)
    events: list[dict] = []
    rows: list[dict] = []
    net = [0] * tr.SEATS
    recent: list[dict] = []
    seating: list[int] = []
    styles: list[str] = []
    step = 0

    def emit(kind: str, hand: int, rotation: int, rotation_hand: int, **fields) -> None:
        events.append({"event": kind, "i": len(events), "hand": hand, "rotation": rotation,
                       "rotation_hand": rotation_hand, "source_tick": 1000 * len(events),
                       "t": {"numerator": 1000 * len(events), "denominator": 24000}, **fields})

    for hand_number in range(1, hands + 1):
        rotation, rotation_hand = (hand_number - 1) // HANDS_PER_ROTATION, (hand_number - 1) % HANDS_PER_ROTATION + 1
        button = (1 + rotation_hand - 1) % tr.SEATS
        if rotation_hand == 1:
            seating = rng.sample(range(tr.SEATS), tr.SEATS)
            styles = [rng.choice(tuple(STYLES)) for _ in range(tr.SEATS)]
            recent = []
            emit("rotation_start", hand_number, rotation, 0, A=list(seating), button=button)
        deck = [card_str(card) for card in range(52)]
        random.Random(seed * 1000 + hand_number).shuffle(deck)
        table = Hand(tr.SEATS, button, random.Random(0), starting_stacks=[tr.STARTING_STACK] * tr.SEATS, deck=deck,
                     blinds=OFFICIAL_BLINDS)
        holes = [deck[2 * chair:2 * chair + 2] for chair in range(tr.SEATS)]
        if any(table.observation(chair)["me"]["cards"] != holes[chair] for chair in range(tr.SEATS)):
            raise RuntimeError("poker.sim did not deal the deck in the order traces.py rebuilds it")
        emit("hand_start", hand_number, rotation, rotation_hand, A=list(seating), button=button,
             start_stacks=[tr.STARTING_STACK] * tr.SEATS, holes=holes, net_before=list(net),
             forfeited=[False] * tr.SEATS)
        emit("blind", hand_number, rotation, rotation_hand, blind="small", seat=table.sb_seat, amount=OFFICIAL_BLINDS[0])
        emit("blind", hand_number, rotation, rotation_hand, blind="big", seat=table.bb_seat, amount=OFFICIAL_BLINDS[1])
        emit("deal", hand_number, rotation, rotation_hand, street="preflop", cards=[])
        ctx = _Phase(seating, hand_number, rotation, rotation_hand, recent)
        board_seen = 0
        while table.to_act is not None:
            chair = table.to_act
            obs = table.observation(chair)
            view = tr.normalize_legal(json.loads(json.dumps(official_view(obs, ctx))),
                                      raise_open=bool(table.raise_ok[chair]))
            view["rules"] = RULES_STRING
            player = seating[chair]
            if player == participant:
                requested = ours.act(view)
            else:
                requested = _scripted(view, styles[player], rng)
            sim_action, auto = _sim_requested(requested, obs)
            before = table.invested[chair]
            table.act(chair, sim_action)
            logged = table.observation(chair)["actions"]
            kind = official_action_types(logged, OFFICIAL_BLINDS[1])[-1]
            to = logged[-1]["to"]
            all_in = table.stack[chair] == 0
            emit("act", hand_number, rotation, rotation_hand, seat=chair, player=player, street=obs["street"],
                 action=kind, amount=table.invested[chair] - before, to=to, all_in=all_in, auto=auto, forfeited=False)
            if player == participant:
                step += 1
                applied_kind = "raise" if kind == "bet" else kind
                applied = {"type": applied_kind, "auto": auto} if applied_kind in ("fold", "check") else \
                    {"type": applied_kind, "to": to, "auto": auto}
                rows.append({"seat": participant, "step": step, "observation": view, "action": requested,
                             "applied_action": applied, "fault": False})
            if len(table.board) > board_seen:
                board_seen = len(table.board)
                emit("street", hand_number, rotation, rotation_hand, street={3: "flop", 4: "turn", 5: "river"}[board_seen],
                     board=[card_str(card) for card in table.board])
        result = table.result()
        won, uncalled = _settlement(result)
        for chair, amount in uncalled:
            emit("uncalled", hand_number, rotation, rotation_hand, seat=chair, amount=amount)
        shown: list[int] = []
        if result["status"] == "showdown":
            live = [row["seat"] for row in result["shown"]]
            runout = table.observation(0)["actions"][-1]["street"] != "river"
            if runout:
                emit("table", hand_number, rotation, rotation_hand, to_act=None,
                     tabled=[chair in live for chair in range(tr.SEATS)], pot=result["pot"])
            for chair in live:
                if runout or won[chair] > 0:
                    emit("show", hand_number, rotation, rotation_hand, player=seating[chair], cards=holes[chair])
                    shown.append(chair)
                else:
                    emit("muck", hand_number, rotation, rotation_hand, player=seating[chair])
        emit("award", hand_number, rotation, rotation_hand, awards=won)
        for chair in range(tr.SEATS):
            net[seating[chair]] += result["deltas"][chair]
        emit("hand_end", hand_number, rotation, rotation_hand,
             end_stacks=[tr.STARTING_STACK + delta for delta in result["deltas"]], net=list(net), awards=won,
             forfeited=[False] * tr.SEATS)
        final_board = [card_str(card) for card in table.board]
        summary = {"hand": hand_number,
                   "board": final_board if result["status"] == "showdown" else [],
                   "winners": [{"seat": c, "player": seating[c], "amount": won[c]} for c in range(tr.SEATS) if won[c] > 0],
                   "shown": [{"seat": c, "player": seating[c], "cards": holes[c], "rank": tr._rank(holes[c], final_board)}
                             for c in shown]}
        recent = (recent + [summary])[-3:]
    ranks = [sorted(range(tr.SEATS), key=lambda p: -net[p]).index(p) for p in range(tr.SEATS)]
    events.append({"event": "match_end", "i": len(events), "hand": hands, "net": list(net), "ranks": ranks,
                   "hands": hands})
    events.append({"event": "final", "i": len(events), "hand": hands, "net": list(net), "ranks": ranks, "hands": hands})
    return {"events": events, "rows": rows, "net": net, "ranks": ranks, "code_sha256": ours.code_sha256,
            "hands": hands, "participant": participant}


def write_match(out: str | Path, ckpt: str | Path, *, seed: int = 1, hands: int = 48, participant: int = 3,
                schema: str = "v2", policy: str = "sample") -> dict:
    """Write one synthetic job in the corpus layout under `out`, with a manifest.json. Returns its paths."""
    if schema not in ("v2", "v3"):
        raise ValueError("schema must be v2 or v3")
    out = Path(out)
    match = play_match(ckpt, seed=seed, hands=hands, participant=participant, policy=policy)
    job_id = _fixture_job_id(seed)
    if schema == "v2":
        meta = {"type": "metadata", "schema": tr.TRAINING_SCHEMAS[0], "complete": False, "job_id": job_id,
                "game_id": tr.GAME_ID, "rules_version": tr.RULES_VERSION,
                "participants": [{"seat": participant, "agent_id": "synthetic", "version_id": "synthetic",
                                  "source_hash": match["code_sha256"], "team": participant, "role": 0}]}
    else:
        meta = {"type": "metadata", "schema": tr.TRAINING_SCHEMAS[1], "complete": False, "job_id": job_id,
                "game_id": tr.GAME_ID, "rules_version": tr.RULES_VERSION,
                "participants": [{"seat": i, "team": i, "role": 0, "display_name": f"Participant {i + 1}"}
                                 for i in range(tr.SEATS)], "seat": participant}
    meta.update(decision_encoding="original-jsonl-bytes", observation_semantics="recorded_policy_input",
                completion_record="export_complete", synthetic=NOTE)
    lines = [json.dumps(row, separators=(",", ":")).encode("utf-8") for row in match["rows"]]
    digest = hashlib.sha256(b"".join(line + b"\n" for line in lines)).hexdigest()
    outcome = {"type": "outcome", "net": match["net"], "ranks": match["ranks"], "hands": match["hands"],
               "seating_id": "synthetic"}
    trailer = {"type": "export_complete", "complete": True, "rows": len(lines),
               "raw_bytes": sum(len(line) + 1 for line in lines), "sha256": digest,
               "seat_calls": {str(participant): len(lines)} if lines else {}}
    training = out / "training" / f"{job_id}_training.jsonl"
    training.parent.mkdir(parents=True, exist_ok=True)
    training.write_bytes(b"".join(part + b"\n" for part in
                                  [json.dumps(meta, separators=(",", ":")).encode("utf-8"), *lines,
                                   json.dumps(outcome, separators=(",", ":")).encode("utf-8"),
                                   json.dumps(trailer, separators=(",", ":")).encode("utf-8")]))
    names = [f"Participant {i + 1}" for i in range(tr.SEATS)]
    decoy = (participant + 2) % tr.SEATS
    names[decoy] = DECOY_NAME
    result = {"net": match["net"], "ranks": match["ranks"], "hands": match["hands"], "rotations": 6,
              "base_hands": HANDS_PER_ROTATION, "reason": "synthetic"}
    job = {"id": job_id, "game_id": tr.GAME_ID, "competition_id": FIXTURE_COMPETITION, "status": "succeeded",
           "participants": [{"seat": i, "team": i, "role": 0, "display_name": names[i], "is_mine": i == participant,
                             "avatar_url": None} for i in range(tr.SEATS)],
           "training_seats": list(range(tr.SEATS)), "result": result, "synthetic": NOTE}
    job_path = out / "jobs" / f"{job_id}.json"
    job_path.parent.mkdir(parents=True, exist_ok=True)
    job_path.write_text(json.dumps(job, indent=1) + "\n", encoding="utf-8")
    size, events_sha = tr.event_lines_digest(match["events"])
    static = [{"type": "replay_metadata", "replay": {"game_id": tr.GAME_ID, "rules_version": tr.RULES_VERSION,
                                                      "hands": match["hands"], "rotations": 6}}]
    replay = {"schema": tr.REPLAY_SCHEMA,
              "descriptor": {"schema": tr.REPLAY_DESCRIPTOR, "job_id": job_id, "game_id": tr.GAME_ID,
                             "rules_version": tr.RULES_VERSION, "participant_count": tr.SEATS, "result": result,
                             "streams": {"public_static": {"chunks": 1, "rows": 1},
                                         "public_frames": {"chunks": 0, "rows": 0},
                                         "public_events": {"chunks": 1, "rows": len(match["events"]),
                                                           "raw_bytes": size, "sha256": events_sha}},
                             "complete": True, "simulation_version": RULES_STRING},
              "streams": {"public_static": static, "public_frames": [], "public_events": match["events"]},
              "complete": True, "synthetic": NOTE}
    replay_path = out / "replay" / f"{job_id}_replay.json"
    replay_path.parent.mkdir(parents=True, exist_ok=True)
    replay_path.write_text(json.dumps(replay) + "\n", encoding="utf-8")
    entry = {"id": job_id, "synthetic": NOTE, "files": {
        kind: {"path": f"{folder}/{path.name}", "sha256": tr.sha256_file(path), "bytes": path.stat().st_size}
        for kind, folder, path in (("job", "jobs", job_path), ("training", "training", training),
                                   ("replay", "replay", replay_path))}}
    manifest_path = out / "manifest.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8")) if manifest_path.is_file() else \
        {"corpus": "synthetic fixture (not official)", "synthetic": NOTE, "jobs": []}
    manifest["jobs"] = [item for item in manifest["jobs"] if item["id"] != job_id] + [entry]
    manifest_path.write_text(json.dumps(manifest, indent=1) + "\n", encoding="utf-8")
    return {"job_id": job_id, "job": job_path, "training": training, "replay": replay_path, "manifest": manifest_path,
            "code_sha256": match["code_sha256"], "participant": participant, "rows": len(lines),
            "decoy_participant": decoy}


def write_random_checkpoint(path: str | Path, seed: int = 7) -> Path:
    """A random-init checkpoint of the rnn-distill shape, in the best.pt layout. Not trained."""
    from poker.train import export_rnn
    from poker.train.checkpoint import atomic_save
    from poker.train.features_rnn import ENCODING_VERSION_V2

    source = export_rnn.random_source(seed)
    atomic_save({"learner": {"model": source.weights},
                 "meta": {"config": source.cfg.to_dict(), "model_config": source.model_config.to_dict(),
                          "encoding_version": ENCODING_VERSION_V2, "state": {"updates": 0},
                          "synthetic": f"random-init weights, seed {seed}; not trained"}}, path)
    return Path(path)
