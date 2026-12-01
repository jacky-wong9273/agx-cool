"""Official-trace fine-tune: place weights, hash gate, KL, and the seat bars."""

import json
import os
import tempfile
import unittest

import numpy as np
import torch

from tank.v10.export import LIMITS
from tank.v10.finetune import (
    BASE_SHA256,
    assert_bars,
    assert_out,
    assert_weights,
    policy_kl,
    weighted_nll,
)
from tank.v10.model import Actor
from tank.v10.official import (
    MAIN_CODE_HASH,
    TEST_CODE_HASH,
    admission,
    compare_inventory,
    corpus_blocker,
    load_matches,
    place_weights,
    split_holdout,
)
from tank.v10.spec import Layout, load

SPEC = load()
HERE = os.path.dirname(os.path.abspath(__file__))
CONFIG = os.path.join(os.path.dirname(HERE), "config.finetune.json")


def _export(job, source, loadout="boost", rank=0, fault=None):
    meta = {
        "type": "metadata", "game_id": "tank", "rules_version": "rsi-tank-3.1", "seed": 1, "job_id": job,
        "participants": [{"seat": 0, "agent_id": "ours", "version_id": "v", "source_hash": source}],
    }
    row = {"seat": 0, "step": 0, "observation": {"tick": 0, "me": {}},
           "action": {"commands": ["wait", "wait"], "loadout": loadout}, "fault": fault}
    outcome = {"type": "outcome", "ranks": [rank, 1, 2, 3], "faults": [1 if fault else 0, 0, 0, 0], "config": {"max_ticks": 1200}}
    done = {"type": "export_complete", "complete": True, "rows": 1}
    return "".join(json.dumps(x) + "\n" for x in (meta, row, outcome, done)).encode()


def _blank(n):
    layout = Layout(SPEC)
    rec = np.zeros((n, SPEC["rec"]), np.float32)
    rec[:, layout.active] = -1
    rec[:, layout.n_hull] = 1
    rec[:, layout.n_tur] = 1
    rec[:, layout.tail + 2] = 1
    rec[:, layout.tail + 4] = 1
    lab = np.zeros((n, SPEC["labelCols"]), np.float32)
    lab[:, 0] = 1
    lab[:, 1] = 1
    return rec, lab


class PlaceWeights(unittest.TestCase):
    def test_order_and_conservative_losses(self):
        table = place_weights({"1": 1.0, "2": 0.35, "3": 0.05, "4": 0.0})
        self.assertGreaterEqual(table[1], table[2])
        self.assertGreaterEqual(table[2], table[3])
        self.assertGreaterEqual(table[3], table[4])
        self.assertLessEqual(table[4], 0.05)
        self.assertLessEqual(table[3], 0.15)
        for value in table.values():
            self.assertGreaterEqual(value, 0)

    def test_a_heavier_loss_is_refused(self):
        with self.assertRaises(ValueError):
            place_weights({"1": 1, "2": 0.2, "3": 0.5, "4": 0})
        with self.assertRaises(ValueError):
            place_weights({"1": 1, "2": 0.3, "3": 0.05, "4": 0.2})
        with self.assertRaises(ValueError):
            place_weights({"1": 1, "2": 0.3, "3": 0.05, "4": -1})


class Corpus(unittest.TestCase):
    def test_main_hash_is_kept_and_test_hash_is_not(self):
        with tempfile.TemporaryDirectory() as tmp:
            os.makedirs(os.path.join(tmp, "training"))
            os.makedirs(os.path.join(tmp, "jobs"))
            for name, blob in (
                ("job-main", _export("job-main", MAIN_CODE_HASH)),
                ("job-test", _export("job-test", TEST_CODE_HASH)),
                ("job-other", _export("job-other", "ab" * 32)),
            ):
                with open(os.path.join(tmp, "training", name + "_training.jsonl"), "wb") as f:
                    f.write(blob)
            with open(os.path.join(tmp, "jobs", "job-main.json"), "w") as f:
                f.write(json.dumps({
                    "id": "job-main", "created_at": "2026-11-30T03:25:00+00:00",
                    "participants": [{"seat": 1, "display_name": "other-bot"}],
                }))
            included, rejected = load_matches(tmp, MAIN_CODE_HASH)
        self.assertEqual([m["job_id"] for m in included], ["job-main"])
        self.assertEqual(included[0]["opponents"], [{"seat": 1, "display_name": "other-bot"}])
        why = {row["job_id"]: row["why"] for row in rejected}
        self.assertEqual(why["job-test"], "test_code_hash")
        self.assertEqual(why["job-other"], "source_hash")

    def test_an_excluded_directory_is_not_a_train_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            kept = os.path.join(tmp, "training")
            hidden = os.path.join(tmp, "excluded", "v11", "training")
            os.makedirs(kept)
            os.makedirs(hidden)
            with open(os.path.join(kept, "job-main_training.jsonl"), "wb") as f:
                f.write(_export("job-main", MAIN_CODE_HASH))
            with open(os.path.join(hidden, "job-v11_training.jsonl"), "wb") as f:
                f.write(_export("job-v11", MAIN_CODE_HASH))
            included, rejected = load_matches(tmp, MAIN_CODE_HASH)
        self.assertEqual([m["job_id"] for m in included], ["job-main"])
        self.assertEqual(rejected, [])

    def test_inventory_checksums_and_a_blocked_manifest(self):
        report = compare_inventory(
            [{"id": "a", "training_sha256": "aa", "source_hash": "h", "rows": 2, "place": 1}],
            [{"id": "a", "training_sha256": "bb", "source_hash": "h", "decision_rows": 2, "place": 1},
             {"job_id": "b", "training_jsonl_sha256": "cc"}],
        )
        self.assertFalse(report["ok"])
        self.assertEqual(report["missing"], ["b"])
        self.assertEqual(report["mismatches"][0]["field"], "training_sha256")
        with tempfile.TemporaryDirectory() as tmp:
            with open(os.path.join(tmp, "manifest.json"), "w") as f:
                json.dump({"fetch_status": "blocked", "blocker": "MAIN key rejected"}, f)
            self.assertEqual(corpus_blocker(tmp), "MAIN key rejected")
            os.remove(os.path.join(tmp, "manifest.json"))
            self.assertIsNone(corpus_blocker(tmp))

    def test_shield_and_a_fault_stay_out(self):
        from tank.v10.clones import parse
        self.assertEqual(admission(parse(_export("j", MAIN_CODE_HASH, loadout="shield")), MAIN_CODE_HASH)[1], "loadout_shield")
        body = _export("j", MAIN_CODE_HASH, fault={"kind": "x"})
        # seat-level faults are a separate reason; this file has both, and the seat check is first
        self.assertEqual(admission(parse(body), MAIN_CODE_HASH)[1], "seat_faults")
        self.assertEqual(admission(parse(_export("j", MAIN_CODE_HASH)), MAIN_CODE_HASH)[0], True)

    def test_newest_fifth_is_held_out(self):
        matches = [{"job_id": f"j{i}", "created_at": f"2026-11-30T0{i}:00:00+00:00"} for i in range(5)]
        train, held = split_holdout(matches, 0.2)
        self.assertEqual([m["job_id"] for m in held], ["j4"])
        self.assertNotIn("j4", [m["job_id"] for m in train])
        train4, held4 = split_holdout(matches[:4], 0.2)
        self.assertEqual(held4, [])
        self.assertEqual(len(train4), 4)


class Update(unittest.TestCase):
    def test_zero_weight_rows_have_no_gradient_and_a_copy_has_no_kl(self):
        actor = Actor(SPEC, seed=2)
        base = Actor(SPEC, seed=3)
        blob = actor.blob()
        base.load_blob(blob)
        rec_np, lab_np = _blank(4)
        rec = torch.from_numpy(rec_np)
        lab = torch.from_numpy(lab_np)
        loss0 = weighted_nll(actor, rec, lab, torch.zeros(4))
        loss0.backward()
        self.assertEqual(float(actor.bu.grad.abs().sum()), 0.0)
        actor.zero_grad(set_to_none=True)
        loss1 = weighted_nll(actor, rec, lab, torch.ones(4))
        loss1.backward()
        # one legal hull option has no hull gradient; the skill coin does
        self.assertGreater(float(actor.bu.grad.detach().abs().sum()), 0.0)
        actor.zero_grad(set_to_none=True)
        kl = policy_kl(actor, base, rec)
        self.assertLess(float(kl.mean().detach()), 1e-6)

    def test_a_step_moves_toward_the_label_and_stays_near_the_base(self):
        actor = Actor(SPEC, seed=4)
        base = Actor(SPEC, seed=5)
        base.load_blob(actor.blob())
        for p in base.parameters():
            p.requires_grad_(False)
        rec_np, lab_np = _blank(8)
        rec = torch.from_numpy(rec_np)
        lab = torch.from_numpy(lab_np)
        w = torch.ones(8)
        before = float(weighted_nll(actor, rec, lab, w).detach())
        opt = torch.optim.Adam(actor.parameters(), lr=3e-5, eps=1e-5)
        opt.zero_grad()
        loss = weighted_nll(actor, rec, lab, w) + 0.8 * policy_kl(actor, base, rec).mean()
        loss.backward()
        opt.step()
        after = float(weighted_nll(actor, rec, lab, w).detach())
        self.assertLess(after, before)
        self.assertLess(float(policy_kl(actor, base, rec).mean().detach()), 0.05)


class Gates(unittest.TestCase):
    def test_documented_seat_bars_are_unchanged(self):
        self.assertEqual(LIMITS["seat_cpu_s"], 5.0)
        self.assertEqual(LIMITS["call_ms"], 50.0)
        self.assertEqual(LIMITS["init_s"], 1.0)
        assert_bars()

    def test_config_is_the_small_official_step(self):
        with open(CONFIG) as f:
            cfg = json.load(f)
        self.assertEqual(cfg["rollout"]["workers"], 4)
        self.assertGreater(cfg["update"]["kl_coef"], 0)
        self.assertLess(cfg["update"]["lr"], 3e-4)
        self.assertEqual(cfg["loadout"], "boost")
        self.assertEqual(cfg["mode"], "argmax")
        self.assertEqual(cfg["weights_sha256"], BASE_SHA256)
        self.assertEqual(cfg["code_hash"], MAIN_CODE_HASH)
        self.assertEqual(cfg["data"], "docs/tank/traces/2026-12-01_08hkt")
        self.assertEqual(cfg["run"], "runs/finetune_official_2026-12-01")
        self.assertEqual(cfg["stage"], "finetune")
        place_weights(cfg["place_weight"])
        self.assertNotEqual(cfg["run"], os.path.dirname(os.path.dirname(cfg["weights"])))
        sbatch = os.path.join(os.path.dirname(CONFIG), "finetune.sbatch")
        with open(sbatch) as f:
            text = f.read()
        self.assertIn("#SBATCH -p batch --nodes=1 --gres=gpu:1 --cpus-per-task=4 --time=04:00:00 --mail-type=ALL", text)
        self.assertIn(". $HOME/anaconda3/etc/profile.d/conda.sh\nconda activate base", text)
        self.assertIn(BASE_SHA256, text)
        self.assertIn("--loadout boost --mode argmax", text)
        self.assertIn("docs/tank/traces/2026-12-01_08hkt", text)
        self.assertIn("runs/finetune_official_2026-12-01", text)
        self.assertNotIn("apply-workers", text)
        self.assertNotIn("require-gate", text)
        self.assertNotIn("tank.v10.train", text)

    def test_wrong_hash_and_league_directory_are_refused(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = os.path.join(tmp, "weights", "latest.bin")
            os.makedirs(os.path.dirname(path))
            np.zeros(4, "<f4").tofile(path)
            with self.assertRaises(SystemExit):
                assert_weights(path, BASE_SHA256)
            with self.assertRaises(SystemExit):
                assert_out(os.path.dirname(os.path.dirname(path)), path)
            with self.assertRaises(SystemExit):
                assert_out(os.path.join(tempfile.gettempdir(), "tank", "runscript.js"), path)


if __name__ == "__main__":
    unittest.main()
