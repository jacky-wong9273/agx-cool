"""Official-trace fine-tune: place weights, hash gate, KL, and the seat bars."""

import json
import os
import tempfile
import unittest

import numpy as np
import torch

from tank.v10.export import LIMITS
from tank.v10.finetune import (
    BASE_DECISIONS,
    BASE_SHA256,
    LEAGUE_WEIGHTS,
    PROVENANCE_MIN_AGREE,
    assert_bars,
    assert_fresh,
    assert_out,
    assert_weights,
    check_objective,
    check_plan,
    check_update,
    confirm_command,
    identification,
    live_actor,
    lr_at,
    measure,
    policy_kl,
    provenance,
    train_loop,
    weighted_nll,
)
from tank.v10.fit import NOT_SAID
from tank.v10.model import Actor
from tank.v10.official import (
    LIVE_ACTORS,
    MAIN_CODE_HASH,
    TEST_CODE_HASH,
    V13_CODE_HASH,
    admission,
    compare_inventory,
    corpus_blocker,
    load_matches,
    manifest_ids,
    place_weights,
    split_holdout,
)
from tank.v10.spec import REPO, Layout, load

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

    def test_a_manifest_without_corpus_marks_admits_the_jobs_of_its_hash(self):
        with tempfile.TemporaryDirectory() as tmp:
            os.makedirs(os.path.join(tmp, "training"))
            for name, source in (("job-v13", V13_CODE_HASH), ("job-unlisted", V13_CODE_HASH), ("job-v12", MAIN_CODE_HASH)):
                with open(os.path.join(tmp, "training", name + "_training.jsonl"), "wb") as f:
                    f.write(_export(name, source))
            jobs = [{"id": "job-v13", "source_hash": V13_CODE_HASH, "version": 13},
                    {"id": "job-v12", "source_hash": MAIN_CODE_HASH, "version": 12}]  # fmt: skip
            with open(os.path.join(tmp, "manifest.json"), "w") as f:
                json.dump({"jobs": jobs}, f)
            self.assertEqual(manifest_ids({"jobs": jobs}, V13_CODE_HASH), {"job-v13"})
            included, rejected = load_matches(tmp, V13_CODE_HASH)
            self.assertEqual([m["job_id"] for m in included], ["job-v13"])
            self.assertEqual({r["job_id"]: r["why"] for r in rejected}, {"job-unlisted": "not_in_manifest", "job-v12": "not_in_manifest"})
            # a manifest that marks its jobs keeps the marks, whatever the hash
            marked = [{**jobs[0], "included_in_corpus": False}, {**jobs[1], "included_in_corpus": True}]
            self.assertEqual(manifest_ids({"jobs": marked}, V13_CODE_HASH), {"job-v12"})

    def test_the_3_dec_corpus_is_171_v13_matches(self):
        data = os.path.join(REPO, "docs", "tank", "traces", "2026-12-03_08hkt")
        included, rejected = load_matches(data, V13_CODE_HASH)
        self.assertEqual(rejected, [])
        self.assertEqual(len(included), 171)
        self.assertEqual(sum(len(m["rows"]) for m in included), 83145)
        self.assertEqual([sum(m["place"] == p for m in included) for p in (1, 2, 3, 4)], [37, 48, 45, 41])
        self.assertTrue(all(m["source_hash"] == V13_CODE_HASH for m in included))
        # the v12 part of the window is under excluded/ and never read
        self.assertEqual(load_matches(data, MAIN_CODE_HASH)[0], [])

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
        # the live actor on its own traces: v13 weights on the v13 corpus
        self.assertEqual(cfg["code_hash"], V13_CODE_HASH)
        self.assertEqual(cfg["weights_sha256"], LIVE_ACTORS[V13_CODE_HASH]["weights_sha256"])
        self.assertEqual(live_actor(cfg)["version"], 13)
        self.assertEqual(cfg["weights"], "runs/finetune_official_2026-12-01_adv/weights/latest.bin")
        self.assertEqual(cfg["data"], "docs/tank/traces/2026-12-03_08hkt")
        self.assertEqual(cfg["run"], "runs/finetune_official_2026-12-03_audit")
        self.assertEqual(cfg["stage"], "finetune")
        self.assertEqual(cfg["update"]["kl_target"], 0.003)
        self.assertEqual(cfg["update"]["kl_stop"], 1.5)
        self.assertEqual(cfg["update"]["kl_coef"], 0.8)
        self.assertEqual(cfg["holdout_nll_rise"], 0.05)
        self.assertLessEqual(cfg["update"]["epochs"], 8)
        check_update(cfg["update"])
        place_weights(cfg["place_weight"])
        self.assertEqual(check_objective(cfg), {"objective": "advantage", "lambda": 0.98, "clip": 0.2})
        plan = check_plan(cfg)
        self.assertNotIn("screen", cfg)
        self.assertEqual((plan["split"], plan["z"]), ("dev", 1.645))
        self.assertEqual(plan["head_to_head"], {"first": 17000, "seeds": 600})
        self.assertEqual(plan["pool"], {"first": 18000, "seeds": 400, "pool": "calibration"})
        self.assertNotIn("looks", plan)
        self.assertNotEqual(cfg["run"], os.path.dirname(os.path.dirname(cfg["weights"])))
        for earlier in ("runs/finetune_official_2026-12-01", "runs/finetune_official_2026-12-01_warm",
                        "runs/finetune_official_2026-12-01_adv"):  # fmt: skip
            self.assertNotEqual(cfg["run"], earlier)
        sbatch = os.path.join(os.path.dirname(CONFIG), "finetune.sbatch")
        with open(sbatch) as f:
            text = f.read()
        self.assertIn("#SBATCH -p batch --nodes=1 --gres=gpu:1 --cpus-per-task=4 --time=04:00:00 --mail-type=ALL", text)
        self.assertIn(". $HOME/anaconda3/etc/profile.d/conda.sh\nconda activate base", text)
        self.assertIn("--loadout boost --mode argmax", text)
        self.assertIn(f'WEIGHTS="${{WEIGHTS:-{cfg["weights"]}}}"', text)
        self.assertIn(f'DATA="${{DATA:-{cfg["data"]}}}"', text)
        self.assertIn(f'OUT="${{OUT:-{cfg["run"]}}}"', text)
        self.assertIn('CONFIG="${CONFIG:-tank/v10/config.finetune.json}"', text)
        self.assertIn('--config "$CONFIG"', text)
        # the expected hash is the config's, read before the weights are checked
        self.assertNotRegex(text, r"\nEXPECT=[0-9a-f]{64}")
        self.assertLess(text.index('["weights_sha256"]'), text.index('GOT="$('))
        self.assertLess(text.index('if [[ ! -f "$CONFIG" ]]'), text.index("EXPECT="))
        self.assertLess(text.index("already holds a fine-tune"), text.index(". tank/v10/deps.sh"))
        # unidentified and keep_league verdicts exit before the export
        self.assertLess(text.index('if [[ "$VERDICT" == "unidentified" ]]'), text.index("python3 -m tank.v10.export"))
        self.assertLess(text.index('if [[ "$VERDICT" != "candidate" ]]'), text.index("python3 -m tank.v10.export"))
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

    def test_an_earlier_fine_tune_is_not_overwritten(self):
        with tempfile.TemporaryDirectory() as tmp:
            assert_fresh(tmp)
            assert_fresh(os.path.join(tmp, "not_yet"))
            with open(os.path.join(tmp, "finetune.json"), "w") as f:
                f.write("{}")
            with self.assertRaises(SystemExit):
                assert_fresh(tmp)
            os.remove(os.path.join(tmp, "finetune.json"))
            os.makedirs(os.path.join(tmp, "weights"))
            np.zeros(4, "<f4").tofile(os.path.join(tmp, "weights", "latest.bin"))
            with self.assertRaises(SystemExit):
                assert_fresh(tmp)


class Pairing(unittest.TestCase):
    def test_each_live_export_is_paired_with_the_weights_it_plays(self):
        self.assertEqual(LIVE_ACTORS[MAIN_CODE_HASH]["weights_sha256"], BASE_SHA256)
        self.assertEqual(LIVE_ACTORS[MAIN_CODE_HASH]["trained_decisions"], BASE_DECISIONS)
        v13 = LIVE_ACTORS[V13_CODE_HASH]
        self.assertEqual(v13["version"], 13)
        self.assertEqual(v13["weights_sha256"], "582b829e8d58b86c909a178518059e4f24ff5ec42349c38181dfdaf8b4a9215a")
        self.assertEqual(v13["trained_decisions"], 2000194298)
        for entry in LIVE_ACTORS.values():
            self.assertEqual((entry["mode"], entry["loadout"]), ("argmax", "boost"))
        self.assertNotIn(TEST_CODE_HASH, LIVE_ACTORS)

    def test_a_base_that_did_not_play_the_traces_is_refused(self):
        good = {"code_hash": V13_CODE_HASH, "weights_sha256": LIVE_ACTORS[V13_CODE_HASH]["weights_sha256"], "loadout": "boost",
                "base_trained_decisions": 2000194298}  # fmt: skip
        played_by = live_actor(good)
        self.assertEqual((played_by["version"], played_by["code_hash"]), (13, V13_CODE_HASH))
        self.assertEqual(live_actor({k: v for k, v in good.items() if k != "base_trained_decisions"})["trained_decisions"], 2000194298)
        # the league weights on v13 traces, v12 traces under the v13 weights, TEST, another loadout, another count
        for change in ({"weights_sha256": BASE_SHA256}, {"code_hash": MAIN_CODE_HASH}, {"code_hash": TEST_CODE_HASH},
                       {"loadout": "shield"}, {"base_trained_decisions": BASE_DECISIONS}):  # fmt: skip
            with self.assertRaises(SystemExit, msg=str(change)):
                live_actor({**good, **change})

    def test_argmax_traces_are_not_identified_and_other_weights_are_refused(self):
        argmax = {"code_hash": V13_CODE_HASH, "mode": "argmax"}
        ident = identification(argmax, {"agree_all": 0.99995, "rows": 20000})
        self.assertFalse(ident["identified"])
        self.assertTrue(os.path.isfile(os.path.join(REPO, ident["doc"])))
        for agree in (PROVENANCE_MIN_AGREE - 1e-4, 0.5, None):
            with self.assertRaises(SystemExit, msg=str(agree)):
                identification(argmax, {"agree_all": agree, "rows": 20000})
        # a sampled export plays other options with known probabilities; its own argmax agrees less
        self.assertTrue(identification({**argmax, "mode": "sample"}, {"agree_all": 0.7, "rows": 20000})["identified"])

    def test_the_tip_bar_is_the_league_weights_whatever_the_start(self):
        on_league = confirm_command("o", "/x/league.bin", BASE_SHA256, "boost", "argmax")
        self.assertIn("--reference v10:/x/league.bin:boost:argmax --split validation --allow-validation --seeds 1200", on_league)
        on_v13 = confirm_command("o", "/x/v13.bin", LIVE_ACTORS[V13_CODE_HASH]["weights_sha256"], "boost", "argmax")
        self.assertIn(f"--reference v10:{LEAGUE_WEIGHTS}:boost:argmax", on_v13)
        self.assertEqual(LEAGUE_WEIGHTS, "runs/main1/weights/latest.bin")

    def test_provenance_counts_the_base_argmax_per_head(self):
        base = Actor(SPEC, seed=14)
        with torch.no_grad():
            base.bu.fill_(-10.0)  # both coins stay down: the base's argmax never throws
        rec, lab = _blank(8)
        rec[5:, Layout(SPEC).tail + 3] = 1  # decisions 5-7 threw the skill coin
        lab[7, 2] = NOT_SAID  # decision 7 is one the option list cannot say
        audit = provenance(base, [{"job_id": "j", "rec": rec, "lab": lab}], torch.device("cpu"))
        self.assertEqual((audit["matches"], audit["rows"], audit["disagree_rows"]), (1, 7, 2))
        self.assertAlmostEqual(audit["agree_all"], 5 / 7)
        self.assertAlmostEqual(audit["agree_skill"], 5 / 7)
        self.assertEqual((audit["agree_hull"], audit["agree_turret"], audit["agree_bomb"]), (1.0, 1.0, 1.0))
        self.assertEqual(audit["first_disagreements"], [{"job_id": "j", "decision": 5}, {"job_id": "j", "decision": 6}])
        self.assertEqual(provenance(base, [{"job_id": "j", "rec": rec, "lab": lab}], torch.device("cpu"), keep=1)["first_disagreements"],
                         [{"job_id": "j", "decision": 5}])  # fmt: skip


UPDATE = {"epochs": 3, "minibatch": 4, "lr": 1e-4, "warmup_epochs": 1, "lr_end": 1e-5, "kl_coef": 0.8,
          "kl_target": 0.003, "kl_stop": 1.5, "kl_backoff": 1.5, "kl_backoffs": 2, "max_grad_norm": 1.0}  # fmt: skip


class Schedule(unittest.TestCase):
    def test_warmup_then_cosine(self):
        total, warm, peak, end = 20, 5, 1e-4, 1e-5
        rates = [lr_at(s, total, warm, peak, end) for s in range(total)]
        self.assertAlmostEqual(rates[0], peak / warm)
        self.assertAlmostEqual(rates[warm - 1], peak)
        self.assertAlmostEqual(rates[warm], peak)
        self.assertAlmostEqual(rates[-1], end)
        for a, b in zip(rates[:warm], rates[1:warm]):
            self.assertLess(a, b)
        for a, b in zip(rates[warm:], rates[warm + 1 :]):
            self.assertGreaterEqual(a, b)
        self.assertTrue(all(0 < r <= peak for r in rates))
        self.assertEqual([lr_at(s, 4, 0, 3e-5, 3e-5) for s in range(4)], [3e-5] * 4)

    def test_out_of_envelope_schedules_are_refused(self):
        check_update(UPDATE)
        for change in ({"lr": 3e-4}, {"lr": 0}, {"lr_end": 2e-4}, {"lr_end": 0}, {"warmup_epochs": 3},
                       {"warmup_epochs": -1}, {"kl_coef": 0}, {"kl_backoffs": -1}, {"kl_backoffs": 1.5},
                       {"kl_backoff": 1.0}, {"kl_target": 0}, {"kl_stop": 0.5}, {"epochs": 0}):  # fmt: skip
            with self.assertRaises(SystemExit, msg=str(change)):
                check_update({**UPDATE, **change})


def _rows(n, flip=False, weight=1.0):
    rec, lab = _blank(n)
    if flip:
        # the skill and bomb coins were taken: the opposite of _blank's label
        tail = Layout(SPEC).tail
        rec[:, tail + 3] = 1
        rec[:, tail + 5] = 1
    return {"rec": rec, "lab": lab, "w": np.full(n, weight, np.float32)}


def _pair(seed):
    actor = Actor(SPEC, seed=seed)
    base = Actor(SPEC, seed=seed + 1)
    base.load_blob(actor.blob())
    base.eval()
    for p in base.parameters():
        p.requires_grad_(False)
    return actor, base


class Loop(unittest.TestCase):
    def test_full_minibatches_and_measures(self):
        actor, base = _pair(6)
        train, hold = _rows(10), _rows(4)
        res = train_loop(actor, base, train, hold, {**UPDATE, "lr": 1e-2, "kl_target": 10.0}, torch.device("cpu"), seed=1, rise=0.05)
        self.assertIsNone(res["stop"])
        self.assertEqual(res["schedule"]["steps_per_epoch"], 2)
        self.assertEqual(res["schedule"]["dropped_tail_rows"], 2)
        self.assertEqual(res["schedule"]["warmup_steps"], 2)
        self.assertEqual([row["steps"] for row in res["log"]], [2, 2, 2])
        self.assertEqual(res["kl_undone"], 0)
        self.assertEqual(res["holdout_before"]["kl"], 0.0)
        before = res["holdout_before"]["nll"]
        self.assertLess(measure(actor, hold, torch.device("cpu"))["nll"], before)
        self.assertEqual(res["best_epoch"], 3)
        for row in res["log"]:
            for key in ("holdout_agree", "holdout_kl", "kl_mean", "kl_max", "lr", "lr_scale", "undone"):
                self.assertIn(key, row)

    def test_a_worse_holdout_keeps_the_league_weights(self):
        actor, base = _pair(8)
        start = actor.blob().copy()
        train, hold = _rows(8), _rows(4, flip=True)
        res = train_loop(actor, base, train, hold, {**UPDATE, "lr": 1e-2, "kl_target": 10.0}, torch.device("cpu"),
                         seed=1, rise=0.05, patience=1)  # fmt: skip
        self.assertEqual(res["best_epoch"], 0)
        self.assertIn(res["stop"], ("holdout_plateau", "holdout_nll"))
        self.assertTrue(np.array_equal(actor.blob(), start))

    def test_kl_overshoot_backs_off_then_stops(self):
        actor, base = _pair(10)
        start = actor.blob().copy()
        train, hold = _rows(8), _rows(4, flip=True)
        # synthetic rows move the actor little; the ceiling sits above float32 noise (~1e-8) and below one step
        res = train_loop(actor, base, train, hold, {**UPDATE, "lr": 1e-2, "kl_target": 1e-7}, torch.device("cpu"),
                         seed=1, rise=0.05)  # fmt: skip
        self.assertEqual(res["stop"], "kl")
        self.assertEqual(res["kl_undone"], UPDATE["kl_backoffs"] + 1)
        self.assertAlmostEqual(res["lr_scale"], 1.5 ** -UPDATE["kl_backoffs"])
        self.assertEqual(sum(row["steps"] for row in res["log"]), UPDATE["kl_backoffs"] + 1)
        self.assertTrue(np.array_equal(actor.blob(), start))

    def test_without_a_holdout_the_last_weights_are_kept(self):
        actor, base = _pair(12)
        start = actor.blob().copy()
        empty = {"rec": np.zeros((0, SPEC["rec"]), np.float32), "lab": np.zeros((0, SPEC["labelCols"]), np.float32),
                 "w": np.zeros(0, np.float32)}  # fmt: skip
        res = train_loop(actor, base, _rows(8), empty, {**UPDATE, "lr": 1e-2, "kl_target": 10.0}, torch.device("cpu"), seed=1, rise=0.05)
        self.assertEqual(res["best_epoch"], 3)
        self.assertFalse(np.array_equal(actor.blob(), start))


if __name__ == "__main__":
    unittest.main()
