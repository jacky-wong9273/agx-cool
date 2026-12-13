"""CPU verification tests for official v13 trace diagnosis, cross-actor v13 continuation setup,
and the argmax ``unidentified`` fine-tune guard.
"""

from __future__ import annotations

import copy
import hashlib
import json
import os
import shutil
import tempfile
import unittest

import torch

from tank.v10 import diagnose, export, finetune, guard, official, playcheck, splits, status
from tank.v10.spec import HERE, REPO
from tank.v10.train import Trainer, blob_sha, load_config

V13_SHA = "582b829e8d58b86c909a178518059e4f24ff5ec42349c38181dfdaf8b4a9215a"
LEAGUE_SHA = "a9759ab1ae8184c249c0b667e3ada868e8746ad70192cdc0f096f96493fc2ad4"
V14_SHA = "ef6bef78d3d9ca3cffbe4d40ae456411708dbea752615334693f501c582376cb"
MAIN1_CKPT_SHA = "10b973fe78b12eed88dc726df4c130018dcf9d1fd61cd1754efb3339723a9e0c"
RESEARCH_DEV = range(10000, 13400)


def _sha_file(path: str) -> str:
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def _synthetic_export(
    job_id: str,
    source_hash: str,
    *,
    seat: int = 0,
    loadout: str = "boost",
    rank: int = 3,
    reason: str = "time_limit",
    steps: int = 1200,
    winner: int = 1,
    fault: bool = False,
    rows_spec: list[dict] | None = None,
) -> bytes:
    meta = {
        "type": "metadata",
        "schema": "agent-tournament.training-export.v2",
        "game_id": "tank",
        "rules_version": "rsi-tank-3.1",
        "seed": 42,
        "job_id": job_id,
        "participants": [{"seat": seat, "agent_id": "ours", "version_id": "v13", "source_hash": source_hash}],
    }
    if rows_spec is None:
        rows_spec = [
            {
                "tick": 1,
                "hp": 3,
                "lives": 3,
                "deaths": 0,
                "score": 6,
                "kills": 0,
                "stars": 0,
                "board": [[0, 6, 3, 1], [1, 6, 3, 1], [2, 6, 3, 1], [3, 6, 3, 1]],
                "rivals": [{"seat": 1, "effects": {"boost": 10}}],
                "events": [],
            },
            {
                "tick": 420,
                "hp": 1,
                "lives": 1,
                "deaths": 2,
                "score": 14,
                "kills": 2,
                "stars": 3,
                "board": [[0, 14, 1, 1], [1, 8, 2, 1], [2, 8, 2, 1], [3, 6, 2, 1]],
                "rivals": [
                    {"seat": 1, "effects": {"boost": 8}},
                    {"seat": 2, "effects": {"boost": 5}},
                    {"seat": 3, "effects": {"boost": 4}},
                ],
                "events": [["hit_taken", seat, 1], ["died", -1], ["respawn", 2, 2]],
            },
        ]
    rows = []
    for i, sp in enumerate(rows_spec):
        act = {"commands": [{"type": "fire"}], "speech": []}
        if i == 0:
            act["loadout"] = loadout
        rows.append({
            "seat": seat,
            "step": sp["tick"],
            "observation": {
                "tick": sp["tick"],
                "first": i == 0,
                "size": 21,
                "center": [10.5, 10.5],
                "me": {
                    "seat": seat,
                    "x": 2.5,
                    "y": 2.5,
                    "cell": [2, 2],
                    "moving": False,
                    "hull": 0,
                    "turret": 0,
                    "hp": sp["hp"],
                    "ammo": sp.get("ammo", 2),
                    "lives": sp["lives"],
                    "deaths": sp["deaths"],
                    "score": sp["score"],
                    "kills": sp["kills"],
                    "stars": sp["stars"],
                },
                "rivals": sp.get("rivals", []),
                "board": sp["board"],
                "shells": [],
                "pickups": [],
                "bombs": [],
                "events": sp.get("events", []),
            },
            "action": act,
            "applied_action": {"commands": act["commands"]},
            "fault": {"kind": "err"} if fault else False,
        })
    ranks = [0, 1, 2, 3]
    ranks[seat] = rank
    ranks[(seat + 1) % 4] = 0 if rank != 0 else 1
    outcome = {
        "type": "outcome",
        "winner": winner,
        "reason": reason,
        "ranks": ranks,
        "steps": steps,
        "faults": [1 if fault else 0, 0, 0, 0],
        "config": {"map_size": 21, "max_ticks": 1200, "lives": 3},
    }
    done = {"type": "export_complete", "complete": True, "rows": len(rows)}
    return "".join(json.dumps(x) + "\n" for x in [meta, *rows, outcome, done]).encode()


class V13TraceDiagnosisTests(unittest.TestCase):
    def test_diagnosis_selects_v13_only_deduplicates_and_is_deterministic(self):
        with tempfile.TemporaryDirectory() as tmp:
            w1 = os.path.join(tmp, "2026-12-03_08hkt")
            w2 = os.path.join(tmp, "2026-12-04_08hkt")
            os.makedirs(os.path.join(w1, "training"))
            os.makedirs(os.path.join(w1, "jobs"))
            os.makedirs(os.path.join(w1, "excluded", "v12", "training"))
            os.makedirs(os.path.join(w2, "training"))

            v13_blob = _synthetic_export("job-v13-early-elim", official.V13_CODE_HASH, rank=3, reason="time_limit", steps=1200)
            v12_blob = _synthetic_export("job-v12", official.MAIN_CODE_HASH)
            v11_blob = _synthetic_export("job-v11", official.PREVIOUS_MAIN_CODE_HASH)
            test_blob = _synthetic_export("job-test", official.TEST_CODE_HASH)
            shield_blob = _synthetic_export("job-v13-shield", official.V13_CODE_HASH, loadout="shield")
            fault_blob = _synthetic_export("job-v13-fault", official.V13_CODE_HASH, fault=True)

            sole_surv_rows = [
                {
                    "tick": 1,
                    "hp": 3,
                    "lives": 3,
                    "deaths": 0,
                    "score": 6,
                    "kills": 0,
                    "stars": 0,
                    "board": [[0, 6, 3, 1], [1, 6, 3, 1], [2, 6, 3, 1], [3, 6, 3, 1]],
                    "rivals": [{"seat": 1, "effects": {"shield": 10}}],
                    "events": [],
                },
                {
                    "tick": 900,
                    "hp": 2,
                    "lives": 2,
                    "deaths": 1,
                    "score": 14,
                    "kills": 2,
                    "stars": 2,
                    "board": [[0, 14, 2, 1], [1, 24, 0, 0], [2, 10, 0, 0], [3, 8, 1, 1]],
                    "rivals": [{"seat": 3, "effects": {"boost": 12}}],
                    "events": [["rejected", "go", "blocked_tank"]],
                },
            ]
            v13_sole = _synthetic_export(
                "job-v13-sole-loss",
                official.V13_CODE_HASH,
                rank=1,
                reason="last_standing",
                steps=901,
                winner=1,
                rows_spec=sole_surv_rows,
            )

            for name, blob in (
                ("job-v13-early-elim", v13_blob),
                ("job-v12", v12_blob),
                ("job-v11", v11_blob),
                ("job-test", test_blob),
                ("job-v13-shield", shield_blob),
                ("job-v13-fault", fault_blob),
            ):
                with open(os.path.join(w1, "training", f"{name}_training.jsonl"), "wb") as f:
                    f.write(blob)
            with open(os.path.join(w1, "excluded", "v12", "training", "job-excl_training.jsonl"), "wb") as f:
                f.write(v12_blob)
            with open(os.path.join(w1, "jobs", "job-v13-early-elim.json"), "w", encoding="utf-8") as f:
                json.dump(
                    {
                        "id": "job-v13-early-elim",
                        "created_at": "2026-12-02T18:00:00+08:00",
                        "participants": [{"seat": 1, "display_name": "rival-alpha"}],
                    },
                    f,
                )

            # Second window has a duplicate of job-v13-early-elim plus one new v13 match
            with open(os.path.join(w2, "training", "job-v13-early-elim_training.jsonl"), "wb") as f:
                f.write(v13_blob)
            with open(os.path.join(w2, "training", "job-v13-sole-loss_training.jsonl"), "wb") as f:
                f.write(v13_sole)

            d1 = diagnose.diagnose_v13([w1, w2], weights_path=None)
            d2 = diagnose.diagnose_v13([w1, w2], weights_path=None)
            self.assertEqual(json.dumps(d1, sort_keys=True), json.dumps(d2, sort_keys=True))
            self.assertEqual(diagnose.render_markdown(d1), diagnose.render_markdown(d2))

            self.assertEqual(d1["corpus"]["matches"], 2)
            self.assertEqual(d1["corpus"]["decision_rows"], 4)
            self.assertEqual(d1["corpus"]["excluded_dir_files_skipped"], 1)
            rej = d1["corpus"]["rejected_by_reason"]
            self.assertEqual(rej["duplicate_job_id"], 1)
            self.assertEqual(rej["source_hash"], 1)
            self.assertEqual(rej["previous_main_code_hash"], 1)
            self.assertEqual(rej["test_code_hash"], 1)
            self.assertEqual(rej["loadout_shield"], 1)
            self.assertEqual(rej["seat_faults"], 1)

            # Verify measured failure modes on the 2 admitted v13 matches
            self.assertEqual(d1["survival_and_elimination"]["pre_end_life_runout"]["matches"], 1)
            self.assertEqual(
                d1["survival_and_elimination"]["pre_end_elimination_by_quarter"]["q2_tick_301_600"]["matches"], 1
            )
            self.assertEqual(d1["survival_and_elimination"]["lead_throws"]["lead_ge_6"]["finished_3rd_or_4th"], 1)
            self.assertEqual(d1["combat_and_tactical_modes"]["self_damage"]["own_ricochet_shell_hits"], 1)
            self.assertEqual(d1["combat_and_tactical_modes"]["self_damage"]["confirmed_nonterminal_self_kills"], 1)
            self.assertEqual(
                d1["survivor_point_races"]["last_standing_sole_survivor_lives_ge_2"]["lost_first_place"], 1
            )

    def test_real_3dec_mixed_window_admits_171_v13_only_and_committed_report_matches(self):
        dec3 = os.path.join(REPO, "docs", "tank", "traces", "2026-12-03_08hkt")
        doc3 = diagnose.diagnose_v13(dec3)
        self.assertEqual(doc3["corpus"]["matches"], 171)
        self.assertEqual(doc3["corpus"]["decision_rows"], 83145)
        self.assertEqual(doc3["corpus"]["places"], {"1": 37, "2": 48, "3": 45, "4": 41})
        self.assertEqual(doc3["corpus"]["excluded_dir_files_skipped"], 117)
        self.assertEqual(doc3["corpus"]["rejected_total"], 0)
        self.assertEqual(
            doc3["survival_and_elimination"]["paradigm_3dec_heuristic"]["by_place"],
            {"1": 0, "2": 13, "3": 20, "4": 29},
        )

        # Verify committed full 9-window diagnosis artifact
        diag_json = os.path.join(REPO, "docs", "tank", "V13_TRACE_DIAGNOSIS.json")
        diag_md = os.path.join(REPO, "docs", "tank", "V13_TRACE_DIAGNOSIS.md")
        self.assertTrue(os.path.isfile(diag_json))
        self.assertTrue(os.path.isfile(diag_md))
        with open(diag_json, encoding="utf-8") as f:
            full = json.load(f)
        self.assertEqual(full["actor"]["code_hash"], official.V13_CODE_HASH)
        self.assertEqual(full["actor"]["weights_sha256"], V13_SHA)
        self.assertTrue(full["actor"]["verified_binary"]["matches_v13_weights_sha256"])
        self.assertTrue(full["actor"]["verified_binary"]["matches_v13_code_hash"])
        self.assertEqual(full["corpus"]["windows_with_v13_matches"], 9)
        self.assertEqual(full["corpus"]["matches"], 2475)
        self.assertEqual(full["corpus"]["decision_rows"], 1192557)
        self.assertEqual(full["corpus"]["places"], {"1": 550, "2": 715, "3": 607, "4": 603})


class V13ContinuationConfigAndLoaderTests(unittest.TestCase):
    def setUp(self):
        self.cfg_path = os.path.join(HERE, "config.continue_v13.json")
        self.cfg = load_config(self.cfg_path)

    def test_v13_continuation_config_names_v13_actor_league_critic_and_disjoint_seeds(self):
        cfg = self.cfg
        self.assertEqual(guard.check_config(cfg), [])
        self.assertEqual(splits.check(), [])
        self.assertEqual((export.LIMITS["seat_cpu_s"], export.LIMITS["call_ms"], export.LIMITS["init_s"]), (5.0, 50.0, 1.0))

        init = cfg["init_from"]
        self.assertEqual(init["weights_sha256"], V13_SHA)
        self.assertNotEqual(init["weights_sha256"], V14_SHA)
        self.assertNotEqual(init["weights_sha256"], LEAGUE_SHA)
        self.assertEqual(init["trained_decisions"], 2000194298)
        self.assertEqual(
            init["critic"],
            {
                "checkpoint": "evidence/runs/main1/ckpt.pt",
                "checkpoint_sha256": MAIN1_CKPT_SHA,
                "actor_sha256": LEAGUE_SHA,
            },
        )
        self.assertEqual(cfg["continuation"], {"critic_warmup_iterations": 40, "actor_warmup_iterations": 20})
        self.assertEqual(cfg["league"]["learner_loadouts"], {"boost": 1.0})
        for k in guard.LR_KEYS:
            self.assertTrue(0 < cfg["ppo"][k] < guard.LR_CAP, k)

        with tempfile.TemporaryDirectory() as tmp:
            run_dir = os.path.join(tmp, "continue_v13_check")
            start = guard.check_start(cfg, run_dir)
            self.assertEqual(start["weights"]["sha256"], V13_SHA)
            self.assertEqual(start["frozen"]["sha256"], V13_SHA)
            self.assertEqual(start["critic"]["sha256"], MAIN1_CKPT_SHA)
            st = status.inspect(run_dir, self.cfg_path)
            self.assertEqual((st["phase"], st["problems"]), ("new", []), st)

        # Dev play_check seeds must be strictly disjoint from all other configs and reserved ranges
        used: list[tuple[str, set[int]]] = [
            ("gates_0_199", set(range(0, 200))),
            ("research_dev", set(RESEARCH_DEV)),
        ]
        for fname, key in (
            ("config.continue_v13.json", "play_check"),
            ("config.continue_boost.json", "play_check"),
            ("config.continue_funded.json", "play_check"),
            ("config.finetune.json", "check"),
            ("config.finetune_v13_all.json", "check"),
            ("config.finetune_v12_all.json", "check"),
        ):
            plan = load_config(os.path.join(HERE, fname))[key]
            for name in playcheck.plan_readings(plan):
                r = plan[name]
                used.append((f"{fname}:{name}", set(range(r["first"], r["first"] + r["seeds"]))))
        for i, (n1, s1) in enumerate(used):
            for n2, s2 in used[i + 1 :]:
                self.assertFalse(s1 & s2, f"dev seed overlap between {n1} and {n2}")

        # Tip bar in continue.sbatch remains anchored against league weights a9759ab1
        with open(os.path.join(HERE, "continue.sbatch"), encoding="utf-8") as f:
            sbatch_text = f.read()
        self.assertIn(f"LEAGUE_SHA={LEAGUE_SHA}", sbatch_text)

    def test_cross_actor_trainer_loads_v13_actor_and_main1_critic_and_refuses_faked_hash(self):
        smoke_cfg = copy.deepcopy(self.cfg)
        smoke_cfg["stage"] = "smoke"
        smoke_cfg["seed_stream"] = "smoke"
        smoke_cfg["rollout"]["workers"] = 0
        smoke_cfg["rollout"]["decisions_per_iteration"] = 256
        smoke_cfg["ppo"]["minibatch"] = 64
        smoke_cfg["run"] = {"iterations": 60, "max_decisions": 100000, "max_hours": 1, "checkpoint_every": 10}
        smoke_cfg["play_check"]["split"] = "smoke"
        smoke_cfg["play_check"]["looks"] = [50]
        smoke_cfg["play_check"]["futility_from"] = 50

        with tempfile.TemporaryDirectory() as tmp:
            # 1. Faking critic.actor_sha256 to v13 must be refused
            fake_actor_cfg = copy.deepcopy(smoke_cfg)
            fake_actor_cfg["init_from"]["critic"]["actor_sha256"] = V13_SHA
            with self.assertRaisesRegex(guard.Refused, "actor saved with .* has sha256"):
                Trainer(fake_actor_cfg, os.path.join(tmp, "fake_actor"), torch.device("cpu"), workers=0)

            # 2. Wrong checkpoint_sha256 must be refused before loading
            bad_ckpt_cfg = copy.deepcopy(smoke_cfg)
            bad_ckpt_cfg["init_from"]["critic"]["checkpoint_sha256"] = "0" * 64
            with self.assertRaisesRegex(guard.Refused, "init_from critic"):
                Trainer(bad_ckpt_cfg, os.path.join(tmp, "bad_ckpt"), torch.device("cpu"), workers=0)

            # 3. Intended cross-actor load: v13 actor + main1 league critic
            ok_dir = os.path.join(tmp, "ok_cross_actor")
            tr = Trainer(smoke_cfg, ok_dir, torch.device("cpu"), workers=0)
            try:
                self.assertEqual(blob_sha(tr.actor), V13_SHA)
                self.assertEqual(_sha_file(os.path.join(ok_dir, "weights", "frozen.bin")), V13_SHA)
                src_ck = torch.load(
                    os.path.join(REPO, "evidence", "runs", "main1", "ckpt.pt"),
                    map_location="cpu",
                    weights_only=False,
                )
                for k, v in tr.critic.state_dict().items():
                    self.assertTrue(torch.equal(v, src_ck["critic"][k]), k)
                self.assertEqual(tr.opt_a.state_dict()["state"], {})
                self.assertEqual(tr.opt_c.state_dict()["state"], {})

                init_rec = tr.meta["initialization"]
                self.assertEqual(init_rec["weights"]["sha256"], V13_SHA)
                self.assertEqual(init_rec["critic"]["sha256"], MAIN1_CKPT_SHA)
                self.assertEqual(init_rec["critic"]["actor_sha256"], LEAGUE_SHA)
                self.assertFalse(init_rec["critic"]["actor_matches_start"])
                self.assertIn(LEAGUE_SHA, init_rec["critic"]["note"])
                self.assertIn(V13_SHA, init_rec["critic"]["note"])
            finally:
                tr.close()


class ArgmaxGuardTests(unittest.TestCase):
    def test_argmax_trace_finetune_on_real_v13_matches_is_refused_as_unidentified(self):
        dec3_dir = os.path.join(REPO, "docs", "tank", "traces", "2026-12-03_08hkt")
        two_files = official.training_paths(dec3_dir)[:2]
        self.assertEqual(len(two_files), 2)

        with tempfile.TemporaryDirectory() as tmp:
            corpus = os.path.join(tmp, "mini_v13")
            os.makedirs(os.path.join(corpus, "training"))
            for p in two_files:
                shutil.copyfile(p, os.path.join(corpus, "training", os.path.basename(p)))

            ft_cfg = load_config(os.path.join(HERE, "config.finetune.json"))
            ft_cfg["weights"] = os.path.join(
                REPO, "evidence", "runs", "finetune_official_2026-12-01_adv", "weights", "latest.bin"
            )
            ft_cfg["data"] = corpus
            ft_cfg["device"] = "cpu"
            ft_cfg["label_workers"] = 0
            out_dir = os.path.join(tmp, "audit_out")

            report = finetune.run(ft_cfg, weights=ft_cfg["weights"], data=corpus, out=out_dir)
            self.assertEqual(report["verdict"], "unidentified")
            self.assertFalse(report["identification"]["identified"])
            self.assertEqual(report["finetune_rows"], 0)
            self.assertIsNone(report["latest_weights_sha256"])
            self.assertGreaterEqual(report["audit"]["agree_all"], finetune.PROVENANCE_MIN_AGREE)
            self.assertFalse(os.path.exists(os.path.join(out_dir, "weights", "latest.bin")))


if __name__ == "__main__":
    unittest.main()
