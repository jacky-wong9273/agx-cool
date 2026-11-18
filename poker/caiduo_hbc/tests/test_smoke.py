"""CPU smokes. No 4080, no official files, no gradient on a real card."""

from __future__ import annotations

import hashlib
import json
import math
import os
import tempfile
import time
import unittest
from pathlib import Path

import torch

from poker.caiduo_hbc.errors import RecipeError
from poker.caiduo_hbc.examples import load_manifest
from poker.caiduo_hbc.fetch import retry_delay, training_url
from poker.caiduo_hbc.fit import assert_new_run_dir, consider_epoch, open_holdout
from poker.caiduo_hbc.g0 import execute_g0, scan_files
from poker.caiduo_hbc.metrics import epoch_log, g1_pass, g2_pass, g3_pass, summarize
from poker.caiduo_hbc.model import (
    LineNet,
    assert_parameter_band,
    batch_loss,
    collate,
    loss_terms,
    decay_groups,
    decode_actions,
    decode_to,
    parameter_count,
)
from poker.caiduo_hbc.preflight import (
    assert_gpu_free,
    assert_isolated_dir,
    assert_virtualenv,
    conda_or_venv,
    gpu_conflict,
    redact,
    repo_root,
)
from poker.caiduo_hbc.protocol import assert_overlay_body, file_for, learning_rate, load_protocol
from poker.caiduo_hbc.replay import check_jobs, compare_job, shape_report
from poker.caiduo_hbc.schema import (
    featurize_row,
    file_sha256,
    hand_scale,
    inspect_edges,
    opponent_rows,
    parse_examples,
    sort_hole,
)
from poker.caiduo_hbc.score_split import claim_g3
from poker.caiduo_hbc.sealed import (
    G3_EXPANDED_MIN,
    G3_EXPANDED_N,
    G3_ORIGINAL_MIN,
    G3_ORIGINAL_N,
    INNER_JOBS_IDS,
    MASKED_LOGIT,
    PARAM_COUNT_WITHOUT_RECENT,
    POSITIONS,
    PROTOCOL_SHA256,
    STATIC_WIDTH,
    TRAIN_ROWS,
    V2_PROTOCOL_SHA256,
    V3_PROTOCOL_SHA256,
)
from poker.caiduo_hbc.train_epoch import build_optimizer, run_epoch

POSITIONS_BY_SEAT = ("BTN", "SB", "BB", "UTG", "HJ", "CO")
# seat -> player id. Hero player 2 sits at seat 5, so me.seat != me.player.
PLAYER_BY_SEAT = (1, 3, 4, 5, 0, 2)


def _players() -> list[dict]:
    rows = []
    for seat, pid in enumerate(PLAYER_BY_SEAT):
        rows.append(
            {
                "seat": seat,
                "player": pid,
                "position": POSITIONS_BY_SEAT[seat],
                "stack": 5000 - seat,
                "bet": seat,
                "invested": 100 + seat,
                "state": "in",
            }
        )
    return rows


def _me() -> dict:
    hero = _players()[5]
    return {
        "player": hero["player"],
        "seat": hero["seat"],
        "cards": ["As", "Kd"],
        "stack": hero["stack"],
        "bet": hero["bet"],
        "invested": hero["invested"],
        "position": hero["position"],
    }


def observation(**overrides) -> dict:
    obs = {
        "me": _me(),
        "player": 2,
        "players": _players(),
        "street": "flop",
        "board": ["Qh", "7c", "2d"],
        "legal": ["fold", "call", "raise", "allin"],
        "minRaiseTo": 200,
        "maxRaiseTo": 1000,
        "canRaise": True,
        "pot": 300,
        "toCall": 100,
        "level": {"sb": 50, "bb": 100},
        "rotation": 4,
        "hand": 9,
        "rotationHand": 2,
        "actions": [
            {
                "seat": 5,
                "player": 2,
                "street": "preflop",
                "type": "raise",
                "to": 300,
                "position": "CO",
            },
            {
                "seat": 1,
                "player": 3,
                "street": "preflop",
                "type": "call",
                "to": 300,
                "position": "SB",
            },
            {
                "seat": 2,
                "player": 4,
                "street": "preflop",
                "type": "fold",
                "to": 0,
                "position": "BB",
            },
        ],
        "recent": [{"board": [], "hand": 1, "shown": [], "winners": []}],
        "rules": "rsi-poker-4.0",
    }
    obs.update(overrides)
    return obs


def decision(obs: dict | None = None, action: dict | None = None, applied: dict | None = None) -> dict:
    return {
        "seat": 2,
        "step": 1,
        "fault": False,
        "observation": observation() if obs is None else obs,
        "action": {"type": "raise", "to": 400} if action is None else action,
        "applied_action": {"type": "raise", "to": 400} if applied is None else applied,
    }


def job_for(role: str, rows: int, file_hash: str, trailer: str, job_id: str = "job-train") -> dict:
    return {
        "job_id": job_id,
        "seat": 2,
        "role": role,
        "rows": rows,
        "sha256": file_hash,
        "trailer_sha256": trailer,
        "in_original_holdout4": False,
    }


def write_export(path: Path, decisions: list, job_id: str = "job-train") -> tuple[str, str]:
    meta = {
        "type": "metadata",
        "schema": "agent-tournament.training-export.v3",
        "rules_version": "rsi-poker-4.1",
        "observation_semantics": "recorded_policy_input",
        "seat": 2,
        "job_id": job_id,
        "game_id": "poker",
        "complete": False,
    }
    body = [json.dumps(meta) + "\n"]
    for row in decisions:
        if isinstance(row, str):
            body.append(row if row.endswith("\n") else row + "\n")
        else:
            body.append(json.dumps(row) + "\n")
    decision_bytes = "".join(body[1:]).encode()
    trailer_sha = hashlib.sha256(decision_bytes).hexdigest()
    outcome = json.dumps({"type": "outcome"}) + "\n"
    trailer = {
        "type": "export_complete",
        "complete": True,
        "rows": len(decisions),
        "raw_bytes": len(decision_bytes),
        "sha256": trailer_sha,
    }
    raw = ("".join(body) + outcome + json.dumps(trailer) + "\n").encode()
    path.write_bytes(raw)
    return hashlib.sha256(raw).hexdigest(), trailer_sha


def _dummy(length: int = 1, type_index: int = 0, size_row: bool = False) -> dict:
    return {
        "type_idx": [1] * length,
        "street_idx": [1] * length,
        "pos_idx": [1] * length,
        "self_bit": [0.0] * length,
        "size_frac": [0.0] * length,
        "recent_bit": [0.0] * length,
        "length": length,
        "static": [0.0] * STATIC_WIDTH,
        "type_index": type_index,
        "mask": [True, True, True, True, True, True],
        "size_row": size_row,
        "u_star": 0.5 if size_row else 0.0,
        "lo": 100,
        "hi": 200,
        "scale": 100,
    }


class ProtocolTests(unittest.TestCase):
    def test_sealed_protocol_loads_and_locks_the_split(self) -> None:
        doc = load_protocol()
        self.assertEqual(doc["_sha256"], PROTOCOL_SHA256)
        self.assertEqual(doc["paradigm_id"], "caiduo-hbc-line-v1")
        self.assertEqual(doc["trainer_paradigm_id"], "caiduo-hbc-line-v3")
        self.assertEqual(doc["_trainer_sha256"], V3_PROTOCOL_SHA256)
        v2 = repo_root() / "docs/poker/traces/2026-11-17_caiduo_hbc_size.json"
        self.assertEqual(hashlib.sha256(v2.read_bytes()).hexdigest(), V2_PROTOCOL_SHA256)
        roles = {}
        for job in doc["jobs"]:
            roles[job["role"]] = roles.get(job["role"], 0) + 1
        self.assertEqual(roles, {"train": 29, "inner": 8, "holdout": 17})
        inner = tuple(job["job_id"] for job in doc["jobs"] if job["role"] == "inner")
        self.assertEqual(inner, INNER_JOBS_IDS)
        self.assertEqual(learning_rate(1), 3e-4)
        self.assertAlmostEqual(learning_rate(40), 3e-5, places=12)

    def test_tampered_protocol_hash_fails(self) -> None:
        raw = (repo_root() / "docs/poker/traces/2026-11-14_caiduo_hbc_line.json").read_bytes()
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "protocol.json"
            path.write_bytes(raw.replace(b"caiduo-hbc-line-v1", b"caiduo-hbc-line-v9"))
            with self.assertRaises(RecipeError):
                load_protocol(path)

    def test_cited_prose_hashes_stay_the_ones_in_the_json(self) -> None:
        doc = json.loads((repo_root() / "docs/poker/traces/2026-11-14_caiduo_hbc_line.json").read_bytes())
        note = repo_root() / "docs/poker/CAIDUO_HBC_LINE.md"
        trace = repo_root() / "docs/poker/traces/2026-11-14_caiduo_hbc_line.md"
        self.assertEqual(hashlib.sha256(note.read_bytes()).hexdigest(), doc["prose"]["model_note_sha256"])
        self.assertEqual(hashlib.sha256(trace.read_bytes()).hexdigest(), doc["prose"]["trace_note_sha256"])
        folder = repo_root() / "docs/poker/traces/2026-11-18_caiduo_hbc_bb_offset"
        measurement = json.loads((folder / "measurement.json").read_bytes())
        self.assertEqual(
            hashlib.sha256((folder / "why.md").read_bytes()).hexdigest(),
            measurement["prose"]["why_sha256"],
        )
        self.assertEqual(
            hashlib.sha256((folder / "what.md").read_bytes()).hexdigest(),
            measurement["prose"]["what_sha256"],
        )
        self.assertEqual(measurement["run_dir"], "$HOME/caiduo-hbc/runs/size-bb-offset-stopgrad")
        self.assertFalse(measurement["claims_g2_pass"])
        self.assertTrue(measurement["loss"]["stop_grad_into_trunk"])


class ModelTests(unittest.TestCase):
    def test_parameter_count_and_shapes(self) -> None:
        plain = LineNet(False).float()
        flagged = LineNet(True).float()
        self.assertEqual(assert_parameter_band(plain), PARAM_COUNT_WITHOUT_RECENT)
        self.assertEqual(parameter_count(flagged), PARAM_COUNT_WITHOUT_RECENT + 48)
        self.assertEqual(assert_parameter_band(flagged), PARAM_COUNT_WITHOUT_RECENT + 48)
        batch = collate([_dummy(), _dummy(length=0)], False, torch.device("cpu"))
        plain.eval()
        types, size = plain(
            batch["type_idx"],
            batch["street_idx"],
            batch["pos_idx"],
            batch["self_bit"],
            batch["size_frac"],
            batch["recent_bit"],
            batch["lengths"],
            batch["static"],
        )
        self.assertEqual(tuple(types.shape), (2, 6))
        self.assertEqual(tuple(size.shape), (2, 1))
        first = types.detach().clone()
        second, _ = plain(
            batch["type_idx"],
            batch["street_idx"],
            batch["pos_idx"],
            batch["self_bit"],
            batch["size_frac"],
            batch["recent_bit"],
            batch["lengths"],
            batch["static"],
        )
        self.assertTrue(torch.equal(first, second))

    def test_decay_groups(self) -> None:
        decay, plain = decay_groups(LineNet(False))
        self.assertTrue(all(param.ndim >= 2 for param in decay))
        self.assertTrue(all(param.ndim < 2 for param in plain))
        self.assertGreater(len(decay), 0)
        self.assertGreater(len(plain), 0)

    def test_size_decode_is_bb_offset_half_up_and_clamped(self) -> None:
        scale = torch.tensor([100.0])
        minimum = decode_to(torch.zeros(1, 1), torch.tensor([100.0]), torch.tensor([200.0]), scale)
        self.assertEqual(int(minimum), 100)
        one_bb = decode_to(torch.tensor([[1.0]]), torch.tensor([200.0]), torch.tensor([9999.0]), scale)
        self.assertEqual(int(one_bb), 300)
        half_up = decode_to(torch.tensor([[0.025]]), torch.tensor([0.0]), torch.tensor([10.0]), scale)
        self.assertEqual(int(half_up), 3)
        below = decode_to(torch.tensor([[0.024]]), torch.tensor([0.0]), torch.tensor([10.0]), scale)
        self.assertEqual(int(below), 2)
        top = decode_to(torch.tensor([[80.0]]), torch.tensor([200.0]), torch.tensor([999.0]), scale)
        self.assertEqual(int(top), 999)
        low = decode_to(torch.tensor([[-3.0]]), torch.tensor([200.0]), torch.tensor([999.0]), scale)
        self.assertEqual(int(low), 200)

    def test_masked_type_is_not_chosen(self) -> None:
        logits = torch.tensor([[0.0, 0.0, 0.0, 0.0, 0.0, 5.0]])
        mask = torch.tensor([[True, False, False, False, False, False]])
        filled = logits.masked_fill(~mask, MASKED_LOGIT)
        self.assertEqual(float(filled[0, 5]), MASKED_LOGIT)
        action = decode_actions(
            logits,
            torch.zeros(1, 1),
            mask,
            torch.zeros(1),
            torch.tensor([10.0]),
            torch.tensor([100.0]),
        )[0]
        self.assertEqual(action["type"], "fold")
        self.assertIsNone(action["to"])
        self.assertTrue(action["legal"])

    def test_size_loss_is_zero_without_a_sized_label(self) -> None:
        logits = torch.zeros(2, 6)
        size = torch.zeros(2, 1)
        batch = collate([_dummy(), _dummy()], False, torch.device("cpu"))
        loss = batch_loss(logits, size, batch)
        expected = torch.nn.functional.cross_entropy(logits, batch["type_index"])
        self.assertTrue(torch.allclose(loss, expected))

    def test_size_loss_is_absolute_bb_offset(self) -> None:
        lo, hi, scale, to = 200.0, 9999.0, 100.0, 400.0
        width = hi - lo
        example = _dummy(size_row=True)
        example["u_star"] = (to - lo) / width
        example["lo"] = lo
        example["hi"] = hi
        example["scale"] = scale
        batch = collate([example], False, torch.device("cpu"))
        type_logits = torch.zeros(1, 6)

        def offset_for(chip: float) -> torch.Tensor:
            return torch.tensor([[(chip - lo) / scale]], dtype=torch.float32)

        _total, _type, on_target = loss_terms(type_logits, offset_for(to), batch)
        _total, _type, off_one = loss_terms(type_logits, offset_for(to + 1), batch)
        _total, _type, off_hundred = loss_terms(type_logits, offset_for(to + 100), batch)
        self.assertLess(float(on_target), 1e-6)
        self.assertAlmostEqual(float(off_one), 0.01, places=6)
        self.assertAlmostEqual(float(off_hundred), 1.0, places=6)
        self.assertNotAlmostEqual(float(off_hundred), math.log1p(1.0), places=3)

        z = offset_for(to + 50).requires_grad_(True)
        _total, _type, size = loss_terms(type_logits, z, batch)
        size.backward()
        self.assertAlmostEqual(float(z.grad), 1.0, places=5)

    def test_size_loss_does_not_enter_the_trunk(self) -> None:
        torch.manual_seed(20261114)
        model = LineNet(False).float().train()
        with torch.no_grad():
            model.size_head.weight.zero_()
            model.size_head.bias.fill_(4.0)
        example = _dummy(size_row=True, type_index=4)
        batch = collate([example], False, torch.device("cpu"))
        type_logits, size_offset = model(
            batch["type_idx"],
            batch["street_idx"],
            batch["pos_idx"],
            batch["self_bit"],
            batch["size_frac"],
            batch["recent_bit"],
            batch["lengths"],
            batch["static"],
        )
        loss, loss_type, loss_size = loss_terms(type_logits, size_offset, batch)
        self.assertAlmostEqual(float(loss_size.detach()), 3.5, places=5)
        model.zero_grad(set_to_none=True)
        loss_type.backward(retain_graph=True)
        trunk_from_type = model.fc1.weight.grad.detach().clone()
        self.assertGreater(float(trunk_from_type.abs().sum()), 0.0)
        self.assertIsNone(model.size_head.weight.grad)
        model.zero_grad(set_to_none=True)
        loss_size.backward(retain_graph=True)
        self.assertIsNone(model.fc1.weight.grad)
        self.assertIsNone(model.fc2.weight.grad)
        self.assertIsNone(model.gru.weight_hh_l0.grad)
        self.assertIsNone(model.proj.weight.grad)
        self.assertIsNone(model.type_head.weight.grad)
        self.assertIsNotNone(model.size_head.bias.grad)
        self.assertAlmostEqual(float(model.size_head.bias.grad), 1.0, places=5)
        model.zero_grad(set_to_none=True)
        loss.backward()
        self.assertTrue(torch.allclose(model.fc1.weight.grad, trunk_from_type))
        self.assertAlmostEqual(float(model.size_head.bias.grad), 1.0, places=5)

    def test_epoch_log_prints_the_g2_clauses(self) -> None:
        trained = {
            "steps": 54,
            "loss_mean": 0.5,
            "loss_type_mean": 0.3,
            "loss_size_mean": 0.2,
            "learning_rate": 3e-4,
        }
        metrics = {
            "exact_requested_rate": 0.4,
            "exact_requested": "100/250",
            "type_requested_rate": 0.5,
            "type_requested": "125/250",
            "postflop_exact_rate": 0.2,
            "postflop_exact_n": 10,
            "postflop_n": 50,
            "both_raise_exact_rate": 0.25,
            "both_raise_exact_n": 5,
            "both_raise_n": 20,
            "legality_faults": 0,
        }
        record, text = epoch_log(14, trained, metrics, metrics, 0, 14)
        self.assertIn("type 125/250", text)
        self.assertIn("postflop 10/50", text)
        self.assertIn("both_raise 5/20", text)
        self.assertEqual(record["inner_postflop_n"], "10/50")
        self.assertEqual(record["inner_both_raise_n"], "5/20")
        self.assertEqual(record["loss_size_mean"], 0.2)

    def test_overlay_rejects_a_lowered_gate(self) -> None:
        overlay = json.loads(
            (repo_root() / "docs/poker/traces/2026-11-18_caiduo_hbc_bb_offset/measurement.json").read_text()
        )
        overlay["gates"]["g2_exact_requested_min"] = 0.5
        with self.assertRaises(RecipeError):
            assert_overlay_body(overlay, PROTOCOL_SHA256)


class FeatureTests(unittest.TestCase):
    def test_static_width_hole_order_and_forbidden_inputs(self) -> None:
        self.assertEqual(sort_hole(["Ah", "As"]), ["As", "Ah"])
        self.assertEqual(sort_hole(["Kd", "As"]), ["As", "Kd"])
        example = featurize_row(decision(), job_for("train", 1, "0" * 64, "0" * 64), 100.0, False)
        self.assertEqual(len(example["static"]), STATIC_WIDTH)
        self.assertEqual(example["static"][:17].index(1.0), "23456789TJQKA".index("A"))
        model_keys = set(collate([example], False, torch.device("cpu")))
        for forbidden in ("job_id", "hand", "finished_at", "place", "display_name", "me.seat"):
            self.assertNotIn(forbidden, model_keys)
        self.assertNotIn(example["job_id"], example["static"])

    def test_opponent_order_and_self_bit_use_player_id(self) -> None:
        obs = observation()
        order = [row["player"] for row in opponent_rows(obs)]
        self.assertEqual(order, [3, 4, 5, 0, 1])
        example = featurize_row(decision(), job_for("train", 1, "0" * 64, "0" * 64), 100.0, False)
        self.assertEqual(example["self_bit"], [1.0, 0.0, 0.0])
        self.assertEqual(example["pos_idx"][2], POSITIONS.index("BB") + 1)
        self.assertAlmostEqual(example["u_star"], 200 / 799)

    def test_recent_drop_and_keep(self) -> None:
        dropped = featurize_row(decision(), job_for("train", 1, "0" * 64, "0" * 64), 100.0, True)
        self.assertEqual(dropped["recent_status"], "dropped-keys")
        self.assertEqual(dropped["recent_keys"], ("board", "hand", "shown", "winners"))
        self.assertEqual(dropped["length"], 3)
        kept_obs = observation(
            rotationHand=2,
            recent=[
                {
                    "seat": 0,
                    "player": 1,
                    "street": "preflop",
                    "type": "raise",
                    "to": 150,
                    "position": "BTN",
                }
            ],
        )
        kept = featurize_row(decision(kept_obs), job_for("train", 1, "0" * 64, "0" * 64), 100.0, True)
        self.assertEqual(kept["recent_status"], "keep")
        self.assertEqual(kept["recent_bit"][0], 1.0)
        self.assertEqual(kept["length"], 4)
        boundary = observation(rotationHand=1, recent=kept_obs["recent"])
        boundary_row = featurize_row(
            decision(boundary),
            job_for("train", 1, "0" * 64, "0" * 64),
            100.0,
            True,
        )
        self.assertEqual(boundary_row["recent_status"], "rotation-boundary")
        self.assertEqual(boundary_row["length"], 3)

    def test_chip_scale_and_illegal_label(self) -> None:
        row = decision()
        self.assertEqual(hand_scale([row]), 100.0)
        other = decision()
        other["observation"]["level"] = {"bb": 200}
        with self.assertRaises(RecipeError):
            hand_scale([row, other])
        illegal = decision(action={"type": "raise", "to": 1000})
        with self.assertRaises(RecipeError):
            featurize_row(illegal, job_for("train", 1, "0" * 64, "0" * 64), 100.0, False)
        allin = featurize_row(
            decision(action={"type": "allin"}, applied={"type": "raise", "to": 999}),
            job_for("train", 1, "0" * 64, "0" * 64),
            100.0,
            False,
        )
        self.assertEqual(allin["requested_type"], "allin")
        self.assertIsNone(allin["requested_to"])
        self.assertFalse(allin["size_row"])
        self.assertEqual(allin["applied_to"], 999)

    def test_identity_uses_me_player(self) -> None:
        obs = observation()
        self.assertNotEqual(obs["me"]["seat"], obs["me"]["player"])
        featurize_row(decision(obs), job_for("train", 1, "0" * 64, "0" * 64), 100.0, False)
        bad = decision()
        bad["seat"] = 5
        with self.assertRaises(RecipeError):
            featurize_row(bad, job_for("train", 1, "0" * 64, "0" * 64), 100.0, False)


class GateTests(unittest.TestCase):
    def _export(self, directory: Path, name: str, rows: list, role: str, job_id: str) -> dict:
        path = directory / f"{job_id}_seat2.jsonl"
        digest, trailer = write_export(path, rows, job_id)
        job = job_for(role, len(rows), digest, trailer, job_id)
        path.rename(directory / file_for(job))
        return job

    def test_holdout_decisions_are_not_parsed_at_g0(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            holdout = self._export(root, "hold", ["{not json"], "holdout", "job-hold")
            report = scan_files(root, [holdout])
            self.assertEqual(report["holdout_decisions_parsed"], 0)
            with self.assertRaises(RecipeError):
                parse_examples(root / file_for(holdout), holdout, False)
            with self.assertRaises(RecipeError):
                execute_g0(root, [holdout])

    def test_g0_encodes_a_kept_recent_token(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            obs = observation(
                recent=[
                    {
                        "seat": 0,
                        "player": 1,
                        "street": "preflop",
                        "type": "fold",
                        "position": "BTN",
                    }
                ]
            )
            job = self._export(root, "train", [decision(obs)], "train", "job-train")
            report = scan_files(root, [job])
            self.assertTrue(report["recent_flag"])
            broken = observation(
                recent=[{"seat": 0, "player": 1, "type": "fold", "position": "BTN"}]
            )
            bad = self._export(root, "bad", [decision(broken)], "train", "job-bad")
            with self.assertRaises(RecipeError):
                scan_files(root, [bad])

    def test_g3_counts_are_not_rounded(self) -> None:
        def row(n: int, exact: int, faults: int = 0) -> dict:
            return {
                "n": n,
                "exact_requested_n": exact,
                "legality_faults": faults,
                "exact_requested_rate": exact / n,
            }

        self.assertFalse(g3_pass(row(G3_EXPANDED_N, G3_EXPANDED_MIN - 1), row(G3_ORIGINAL_N, G3_ORIGINAL_MIN)))
        self.assertTrue(g3_pass(row(G3_EXPANDED_N, G3_EXPANDED_MIN), row(G3_ORIGINAL_N, G3_ORIGINAL_MIN)))
        self.assertFalse(g3_pass(row(G3_EXPANDED_N, G3_EXPANDED_MIN), row(G3_ORIGINAL_N, G3_ORIGINAL_MIN - 1)))
        self.assertFalse(g3_pass(row(G3_EXPANDED_N, G3_EXPANDED_N, 1), row(G3_ORIGINAL_N, G3_ORIGINAL_N)))
        self.assertFalse(g3_pass(row(G3_EXPANDED_N - 1, G3_EXPANDED_MIN), row(G3_ORIGINAL_N, G3_ORIGINAL_MIN)))

    def test_g2_fails_closed_on_an_empty_denominator(self) -> None:
        summary = {
            "legality_faults": 0,
            "exact_requested_rate": 0.9,
            "type_requested_rate": 0.9,
            "postflop_exact_n": 0,
            "postflop_n": 0,
            "both_raise_exact_n": 1,
            "both_raise_n": 1,
        }
        self.assertFalse(g2_pass(summary))

    def test_g1_official_count(self) -> None:
        summary = {"legality_faults": 0, "exact_requested_rate": 0.8, "n": 10}
        self.assertTrue(g1_pass(summary))
        self.assertFalse(g1_pass(summary) and summary["n"] == TRAIN_ROWS)

    def test_early_stop_and_best(self) -> None:
        def candidate(epoch: int, exact: float, faults: int = 0, gap: float | None = 1.0) -> dict:
            return {
                "epoch": epoch,
                "inner": {
                    "exact_requested_rate": exact,
                    "type_requested_rate": exact,
                    "both_raise_abs_gap": gap,
                    "legality_faults": faults,
                },
            }

        best, rate, stall, updated = consider_epoch(None, candidate(1, 0.50), None, 0)
        self.assertTrue(updated)
        self.assertEqual(best["epoch"], 1)
        self.assertEqual(stall, 0)
        best, rate, stall, updated = consider_epoch(best, candidate(2, 0.503), rate, stall)
        self.assertTrue(updated)
        self.assertEqual(best["epoch"], 2)
        self.assertEqual(stall, 1)
        self.assertEqual(rate, 0.50)
        best, rate, stall, _updated = consider_epoch(best, candidate(3, 0.40, faults=2), rate, stall)
        self.assertEqual(best["epoch"], 2)
        self.assertEqual(stall, 2)
        self.assertFalse(open_holdout(True, False))
        self.assertFalse(open_holdout(False, True))
        self.assertTrue(open_holdout(True, True))

    def test_summarize_requested_versus_applied(self) -> None:
        examples = [
            {
                "requested_type": "allin",
                "requested_to": None,
                "applied_type": "raise",
                "applied_to": 999,
                "street": "turn",
            },
            {
                "requested_type": "raise",
                "requested_to": 200,
                "applied_type": "raise",
                "applied_to": 200,
                "street": "flop",
            },
        ]
        preds = [
            {"type": "allin", "to": None, "legal": True},
            {"type": "raise", "to": 250, "legal": True},
        ]
        summary = summarize(examples, preds)
        self.assertEqual(summary["exact_requested_n"], 1)
        self.assertEqual(summary["exact_applied_n"], 0)
        self.assertEqual(summary["both_raise_n"], 1)
        self.assertEqual(summary["both_raise_size_gap"]["11_50"], 1)


class IsolationTests(unittest.TestCase):
    def test_gpu_conflict_does_not_kill(self) -> None:
        self.assertEqual(gpu_conflict(["python -m tank.v10.train"]), "tank.v10")
        self.assertEqual(gpu_conflict(["/opt/poker/v10/train.py"]), "poker/v10/train")
        self.assertEqual(gpu_conflict(["python -m poker.v10.league"]), "poker.v10")
        self.assertIsNone(gpu_conflict(["python -m poker.caiduo_hbc fit"]))
        with self.assertRaises(RecipeError) as caught:
            assert_gpu_free(["python -m tank.v10.train"])
        self.assertIn("without killing", str(caught.exception))

    def test_paths_and_redaction(self) -> None:
        with self.assertRaises(RecipeError):
            assert_isolated_dir(repo_root() / "poker" / "caiduo_hbc", "run dir")
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(RecipeError):
                assert_isolated_dir(Path(tmp) / "tank" / "runs", "run dir")
            with self.assertRaises(RecipeError):
                assert_isolated_dir(Path(tmp) / "poker" / "v10" / "runs" / "x", "data dir")
            kept = assert_isolated_dir(Path(tmp) / "caiduo-hbc" / "runs", "run dir")
            self.assertTrue(str(kept).startswith(tmp))
            for name in ("first-fit", "size-bb-v2"):
                refused = Path(tmp) / "caiduo-hbc" / "runs" / name
                refused.mkdir(parents=True)
                with self.assertRaises(RecipeError):
                    assert_new_run_dir(refused)
            fresh = Path(tmp) / "caiduo-hbc" / "runs" / "size-bb-offset-stopgrad"
            fresh.mkdir()
            self.assertEqual(assert_new_run_dir(fresh).name, "size-bb-offset-stopgrad")
            (fresh / "gradient_started.json").write_text("{}\n")
            with self.assertRaises(RecipeError):
                assert_new_run_dir(fresh)
        saved = os.environ.get("agx_cool_api_key")
        os.environ["agx_cool_api_key"] = "unit-test-key-not-real"
        try:
            self.assertNotIn("unit-test-key-not-real", redact("saw unit-test-key-not-real"))
            url = training_url("abc", 2)
            self.assertEqual(url, "https://agx.cool/api/v1/jobs/abc/training.jsonl?seat=2")
            self.assertNotIn("unit-test-key-not-real", url)
            self.assertEqual(retry_delay("60"), 60)
            self.assertEqual(retry_delay(None), 60)
            self.assertEqual(retry_delay("0"), 1)
            self.assertEqual(retry_delay("999"), 120)
        finally:
            if saved is None:
                os.environ.pop("agx_cool_api_key", None)
            else:
                os.environ["agx_cool_api_key"] = saved

    def test_holdout_manifest_and_g3_claim(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            manifest = root / "holdout.json"
            manifest.write_text(
                json.dumps(
                    {
                        "role": "holdout",
                        "g3": False,
                        "jobs": [{"role": "holdout", "path": str(root / "missing.jsonl")}],
                    }
                )
            )
            with self.assertRaises(RecipeError) as caught:
                load_manifest(manifest)
            self.assertIn("not loaded until G3", str(caught.exception))
            checkpoint = root / "best.pt"
            checkpoint.write_bytes(b"checkpoint-bytes")
            digest = hashlib.sha256(checkpoint.read_bytes()).hexdigest()
            with self.assertRaises(RecipeError):
                claim_g3(root, checkpoint)
            (root / "g2_pass.json").write_text(json.dumps({"checkpoint_sha256": digest}))
            claim_g3(root, checkpoint)
            with self.assertRaises(RecipeError):
                claim_g3(root, checkpoint)


class TrainStepTests(unittest.TestCase):
    def test_one_cpu_step_and_a_past_deadline(self) -> None:
        torch.manual_seed(20261114)
        model = LineNet(False).float()
        before = model.fc1.weight.detach().clone()
        optimizer = build_optimizer(model, 1, None)
        examples = [_dummy(), _dummy(length=2)]
        import poker.caiduo_hbc.train_epoch as train_epoch

        original = train_epoch.BATCH_DECISIONS
        train_epoch.BATCH_DECISIONS = 2
        try:
            result = run_epoch(model, examples, optimizer, 1, torch.device("cpu"), None, 0)
        finally:
            train_epoch.BATCH_DECISIONS = original
        self.assertTrue(result["completed"])
        self.assertEqual(result["steps"], 1)
        self.assertTrue(torch.isfinite(torch.tensor(result["loss_mean"])))
        self.assertFalse(torch.equal(before, model.fc1.weight))
        stalled = run_epoch(
            model,
            examples,
            optimizer,
            1,
            torch.device("cpu"),
            time.time() - 5,
            0,
        )
        self.assertEqual(stalled["steps"], 0)
        self.assertFalse(stalled["completed"])
        self.assertEqual(stalled["stopped"], "wall")

    def test_short_last_batch_and_gradient_marker(self) -> None:
        model = LineNet(False).float()
        optimizer = build_optimizer(model, 1, None)
        examples = [_dummy(length=0) for _ in range(5)]
        import poker.caiduo_hbc.train_epoch as train_epoch

        original = train_epoch.BATCH_DECISIONS
        train_epoch.BATCH_DECISIONS = 2
        with tempfile.TemporaryDirectory() as tmp:
            run_dir = Path(tmp) / "run"
            run_dir.mkdir()
            try:
                result = run_epoch(
                    model,
                    examples,
                    optimizer,
                    1,
                    torch.device("cpu"),
                    None,
                    0,
                    run_dir,
                )
            finally:
                train_epoch.BATCH_DECISIONS = original
            self.assertEqual(result["steps"], 3)
            self.assertTrue((run_dir / "gradient_started.json").is_file())


class ReplayTests(unittest.TestCase):
    def test_chunk_descriptor_is_skipped_and_inline_acts_are_compared(self) -> None:
        skipped = shape_report(
            {"schema": "agx.public-replay.v1", "streams": {"public_events": {"chunks": 1}}}
        )
        self.assertEqual(skipped["status"], "skipped")
        doc = {
            "schema": "agx.public-replay.v1",
            "streams": {
                "public_events": [
                    {
                        "event": "hand_start",
                        "rotation": 1,
                        "hand": 2,
                        "holes": {"0": ["As", "Kd"]},
                    },
                    {
                        "event": "deal",
                        "rotation": 1,
                        "hand": 2,
                        "street": "preflop",
                        "cards": [],
                    },
                    {
                        "event": "act",
                        "rotation": 1,
                        "hand": 2,
                        "seat": 0,
                        "player": 1,
                        "street": "preflop",
                        "action": "raise",
                        "to": 200,
                    },
                    {
                        "event": "street",
                        "rotation": 1,
                        "hand": 2,
                        "street": "flop",
                        "board": ["Qh", "7c", "2d"],
                    },
                    {
                        "event": "act",
                        "rotation": 1,
                        "hand": 2,
                        "seat": 5,
                        "player": 2,
                        "street": "flop",
                        "action": "check",
                        "to": 0,
                    },
                ]
            },
        }
        self.assertIsNone(shape_report(doc))
        rows = [
            {
                "observation": {
                    "rotation": 1,
                    "hand": 2,
                    "street": "flop",
                    "board": ["Qh", "7c", "2d"],
                    "actions": [
                        {
                            "seat": 0,
                            "player": 1,
                            "street": "preflop",
                            "type": "raise",
                            "to": 200,
                        }
                    ],
                }
            }
        ]
        compare_job(rows, doc, seat=2, job_id="j")
        rows[0]["observation"]["actions"][0]["to"] = 201
        with self.assertRaises(RecipeError):
            compare_job(rows, doc, seat=2, job_id="j")

    def test_replay_check_refuses_holdout(self) -> None:
        with self.assertRaises(RecipeError):
            check_jobs(Path("/tmp"), [{"role": "holdout", "job_id": "x", "seat": 0}])


class EntrypointTests(unittest.TestCase):
    def test_commands_invoke_this_trainer(self) -> None:
        root = repo_root() / "poker" / "caiduo_hbc"
        script = (root / "run_fit.sh").read_text()
        sbatch = (root / "train.sbatch").read_text()
        readme = (root / "README.md").read_text()
        fit_src = (root / "fit.py").read_text()
        for text in (script, sbatch):
            self.assertIn("python -m poker.caiduo_hbc fetch", text)
            self.assertIn("python -m poker.caiduo_hbc g0", text)
            self.assertIn("python -m poker.caiduo_hbc fit", text)
            self.assertNotRegex(text, r"git\s+checkout")
            self.assertNotIn("submit.sh", text)
        self.assertIn(
            "#SBATCH -p batch --nodes=1 --gres=gpu:1 --cpus-per-task=4 --time=02:00:00 --mail-type=ALL",
            sbatch,
        )
        self.assertIn(". $HOME/anaconda3/etc/profile.d/conda.sh\nconda activate base\n", sbatch)
        self.assertIn("#SBATCH --job-name=caiduo-hbc", sbatch)
        self.assertIn("#SBATCH --output=runs/slurm/%x-%j.out", sbatch)
        self.assertIn("#SBATCH --error=runs/slurm/%x-%j.err", sbatch)
        self.assertIn('cd "$HOME/poker"\ncd poker/caiduo_hbc', sbatch)
        self.assertNotIn("import torch, numpy", sbatch)
        self.assertNotIn("|| pip install", sbatch)
        self.assertIn('. "$HOME/poker/poker/caiduo_hbc/deps.sh"', sbatch)
        self.assertNotIn('if [[ -z "${agx_cool_api_key:-}" ]]; then', sbatch)
        self.assertNotIn('if [[ -z "${agx_cool_api_key:-}" ]]; then', script)
        self.assertNotIn('echo "$agx_cool_api_key"', sbatch)
        self.assertNotIn('echo "${agx_cool_api_key}"', sbatch)
        self.assertNotIn('echo "$agx_cool_api_key"', script)
        sbatch_commands = "\n".join(
            line for line in sbatch.splitlines() if not line.lstrip().startswith("#")
        )
        script_commands = "\n".join(
            line for line in script.splitlines() if not line.lstrip().startswith("#")
        )
        self.assertNotIn("--refresh", sbatch_commands)
        self.assertNotIn("--refresh", script_commands)
        self.assertIn("poker/caiduo_hbc/data", sbatch)
        self.assertIn('DATA="${CAIDUO_DATA:-$HOME/caiduo-hbc/data}"', sbatch)
        self.assertIn('DATA="${CAIDUO_DATA:-$HOME/caiduo-hbc/data}"', script)
        run_line = 'RUN="${CAIDUO_RUN:-$HOME/caiduo-hbc/runs/size-bb-offset-stopgrad}"'
        self.assertIn(run_line, sbatch)
        self.assertIn(run_line, script)
        for text in (sbatch, script):
            for line in text.splitlines():
                if line.startswith("RUN="):
                    self.assertNotIn("first-fit", line)
                    self.assertNotIn("size-bb-v2", line)
        deps_at = sbatch.index('. "$HOME/poker/poker/caiduo_hbc/deps.sh"')
        self.assertLess(sbatch.index("conda activate base"), sbatch.index('cd "$HOME/poker"'))
        self.assertLess(deps_at, sbatch.index("python -m poker.caiduo_hbc fetch"))
        self.assertFalse((root / "deps.sh").is_symlink())
        self.assertIn("python3 -m poker.caiduo_hbc.deps", (root / "deps.sh").read_text())
        self.assertNotIn("quickjs", (root / "deps.sh").read_text())
        self.assertNotIn("nodejs", (root / "deps.sh").read_text())
        self.assertNotIn("EDIT_PARTITION", sbatch)
        self.assertNotIn("module load", sbatch)
        self.assertNotIn("--exclusive", sbatch)
        self.assertFalse((root / "train.sbatch").is_symlink())
        self.assertNotIn("--seed", fit_src)
        self.assertNotIn("--epochs", fit_src)
        self.assertIn(
            "cd ~/poker && mkdir -p runs/slurm && sbatch poker/caiduo_hbc/train.sbatch",
            readme,
        )
        self.assertNotIn("EDIT_PARTITION", readme)
        self.assertTrue((root / "train.sbatch").stat().st_mode & 0o111)
        self.assertTrue(conda_or_venv("/opt/anaconda3", "/opt/anaconda3", "/opt/anaconda3"))
        self.assertFalse(conda_or_venv("/usr", "/usr", ""))
        self.assertTrue(conda_or_venv("/tmp/venv", "/usr", ""))
        with tempfile.TemporaryDirectory() as tmp:
            bad = Path(tmp) / "train" / "tank-v10"
            bad.mkdir(parents=True)
            cwd = os.getcwd()
            os.chdir(bad)
            try:
                with self.assertRaises(RecipeError):
                    assert_virtualenv()
            finally:
                os.chdir(cwd)


if __name__ == "__main__":
    unittest.main()
