"""poker-v11 trainer. Not a tip. Does not post and does not touch poker/runscript.js.

VERSION=v11. Same learner and reward as v10; v11 changes selection, the
frozen pool, batch plumbing and logging (docs/poker/PLAN_v11_pretrain_2026-10-31.md).

Six learnable continuous nets, plus a frozen pool, sit as 12
slots shuffled into two 6-max tables every pair. Experience is GAE(λ) on the
learnable seats only, and the update is clipped PPO. The raise head is the
continuous-v1 latent (not 0.5/1/2 pot buckets). Stacks reset to 100bb inside
play_hand. Logged reward is the raw chip delta (platform mbb = delta × 10).

The learnable trunk is one GRU layer (H=128) plus a GELU projection.
Hidden state resets every hand. Old MLP ReLU checkpoints do not load.

Train-only shaping (GAE units, reward_scale=1000): ordinary fold −0.02,
free-check fold −0.20, check +0.01. Raise and call keep the raw chip
delta through GAE. Reward clamps default off. Heat is not applied unless
`--heat-fold-bias` is set above 0. Escalators and the narrow check-back /
call-down aux stay. feat-bump stays 0. Entropy and ε end at 0.008 and 0.05
(temperature still ends at 1.0). After 5M table-hands, three consecutive
log windows with fold mass ≥ 0.85 stop the run
(stop_reason=fold_dist_abort) and do not promote the live nets.

--hands counts table-hands. Each pair is two table-hands and seats every
learnable bot once, so seat-hands per bot = --hands / 2 (even). The 10M
seat-hand budget is --hands 20000000.

v9 (continuous-v1 out to ~20M, same A2C self-play as v8) is a different run.
This script refuses to resume a continuous-v1 latest.pt, and refuses a
checkpoint whose feat-bump or d_in is not the 120-d trunk. It also refuses
to resume a checkpoint into a different --hands budget. A pilot 2M
latest.pt is not a prefix of a 20M run. Amendment B does not tip.
"""
import argparse
import collections
import copy
import json
import math
import os
import random
import sys
import time
from pathlib import Path

import numpy as np
import torch

import bootstrap  # noqa: F401
from actors import (
    FrozenContinuousActor,
    FrozenDiscreteActor,
    LearnableActor,
    Population,
    RuleActor,
    load_continuous,
    load_discrete,
)
from escalators import ACT_FNS, ESCALATOR_IDS, adjust_escalator_weights
from features import feat_dim
from gae import behavior_logp, heat_fold_loss, policy_value_loss, size_shortfall_loss
from league import (
    DISCRETE_CANDIDATES,
    V8_CANDIDATES,
    V10_LIVE_CANDIDATES,
    checkpoint_feat_mismatch,
    counter_semantics,
    even_target,
    find_checkpoint,
    best_fid,
    league_insert,
    pair_tables,
    pfsp_weights,
    resume_hands_mismatch,
)
from league import observe_table
import panel_eval as PE
from model import HIDDEN, PokerNet, trunk_param_count
from poker import ALLIN, CHECK_CALL, RAISE
from reward_xform import raw_mbb, train_chip_delta
from schedule import (
    ENT0,
    ENT1,
    EPS0,
    EPS1,
    FOLD_DIST_K,
    FOLD_DIST_MIN_HANDS,
    FOLD_DIST_THRESH,
    HEAT1,
    TEMP0,
    TEMP1,
    aux_coef,
    checkpoint_blocks_resume,
    explore_schedule,
    fold_abort_message,
    heat_applied,
    heat_fold_bias,
    observe_fold_window,
)
from tables import learnable_returns, play_tables


p = argparse.ArgumentParser(description="poker-v11 league + GAE/PPO trainer (not a tip)")
p.add_argument("--hands", type=int, default=20000, help="table-hands (even). 20000000 = 10M seat-hands per learnable bot")
p.add_argument("--seats", type=int, default=6, choices=(6,), help="live 6-max; two tables of 6")
p.add_argument("--hidden", type=int, default=HIDDEN, help="GRU hidden size. 128 is the provisional width that fits the AGX tip budget.")
p.add_argument("--device", default="auto", help="auto|cpu|cuda|cuda:0 (optimizer device; acting is CPU)")
p.add_argument("--tables", type=int, default=8, help="table-hands per lockstep iteration; must be even")
p.add_argument("--accum", type=int, default=4, help="iterations of experience per PPO update")
p.add_argument("--eval-every", type=int, default=1000, help="eval.csv row every this many table-hands (RULES 9: every 1000)")
p.add_argument("--roll-window", type=int, default=2000, help="rolling window in seat-hands per learnable bot")
p.add_argument("--panel-every", type=int, default=250000, help="table-hands between duplicate panel evals (V11-M2); the last hand always evals")
p.add_argument("--panels", default=",".join(PE.MAIN_PANELS), help="composite panels, each paired against MAIN v10 on the same deals")
p.add_argument("--diag-panels", default=",".join(PE.DIAG_PANELS), help="scored at confirm only and reported; never in the composite. Empty = none")
p.add_argument("--panel-screen-deals", type=int, default=500, help="deals per panel for the screen (x6 seat rotations), fresh seeds each eval")
p.add_argument("--panel-confirm-deals", type=int, default=3000, help="deals per panel for the confirm, fixed seed set")
p.add_argument("--panel-diag-deals", type=int, default=1000, help="deals per diagnostic panel at confirm")
p.add_argument("--panel-seed", type=int, default=91110001, help="screen seed for eval e, panel j: this + 7919*e + j")
p.add_argument("--confirm-seed", type=int, default=91119001, help="confirm seed for panel j: this + j. Disjoint from every screen seed")
p.add_argument("--confirm-max", type=int, default=2, help="nets re-scored at confirm size per eval; the final eval confirms all 6")
p.add_argument("--confirm-z", type=float, default=2.0, help="confirm a net when screen composite + z*SE >= the k-th confirmed LCB90")
p.add_argument("--panel-workers", type=int, default=1, help="panel subprocesses (CPU). 1 = in-process")
p.add_argument("--v10-live-ckpt", default="", help="MAIN v10 net3_h505000 .pt; empty searches frozen/. Required: pinned in the pool and the panel reference")
p.add_argument("--keep", type=int, default=3, help="global top-k confirmed snapshots (by confirm LCB90) that sit in the pool as best:")
p.add_argument("--lr", type=float, default=3e-4)
p.add_argument("--lr-min", type=float, default=3e-5)
p.add_argument("--warmup-frac", type=float, default=0.05)
p.add_argument("--wd", type=float, default=1e-4)
p.add_argument("--clip", type=float, default=1.0, help="grad clip")
p.add_argument("--clip-eps", type=float, default=0.2, help="PPO clip ε")
p.add_argument("--gae-lambda", type=float, default=0.95, help="GAE λ")
p.add_argument("--gamma", type=float, default=1.0, help="discount; 1.0 matches one-hand chip delta")
p.add_argument("--ppo-epochs", type=int, default=3)
p.add_argument("--minibatch", type=int, default=512)
p.add_argument("--adv-norm", default="batch", choices=("batch", "running"),
               help="batch = v10 per-update standardisation; running = per-net EMA of mean / second moment (V11-M7 arm A1)")
p.add_argument("--adv-beta", type=float, default=0.99, help="EMA decay per update for --adv-norm running")
p.add_argument("--vcoef", type=float, default=0.5)
p.add_argument("--ent0", type=float, default=ENT0)
p.add_argument("--ent1", type=float, default=ENT1)
p.add_argument("--temp0", type=float, default=TEMP0)
p.add_argument("--temp1", type=float, default=TEMP1)
p.add_argument("--eps0", type=float, default=EPS0)
p.add_argument("--eps1", type=float, default=EPS1)
p.add_argument("--reward-scale", type=float, default=1000.0, help="GAE reward = train chip delta / scale. Logs stay on the raw delta.")
p.add_argument("--reward-cap-bb", type=float, default=0.0, help="GAE winsorize |delta| at this many bb; 0=off (default). True mbb stays raw. AA/KK/QQ exempt when a cap is on.")
p.add_argument("--spr-jam-cap-bb", type=float, default=0.0, help="tighter GAE cap when the hand ended all-in and eff SPR > --spr-jam-thr; 0=off (default). AA/KK/QQ exempt when a cap is on.")
p.add_argument("--spr-jam-thr", type=float, default=6.0, help="effective SPR above this is a deep jam, and the high-SPR check-back gate")
p.add_argument("--heat-fold-bias", type=float, default=0.0, help="nats at frac=0. Default 0: heat_fold_loss is not applied. A positive value is an opt-in post-mask nudge on pf_raise_n>=2 that anneals to --heat-fold-bias-end. Not the anti-war tool.")
p.add_argument("--heat-fold-bias-end", type=float, default=HEAT1, help="nats at frac=1 when heat is opted in. Must stay > 0 when --heat-fold-bias > 0. Ignored while the start bias is 0.")
p.add_argument("--fold-penalty", type=float, default=-0.02, help="R1, GAE units, ordinary fold (toCall>0).")
p.add_argument("--free-check-fold-penalty", type=float, default=-0.20, help="R2, GAE units, fold when toCall=0 and check is legal. More negative than R1.")
p.add_argument("--check-bonus", type=float, default=0.01, help="R3, GAE units, on a check. Positive and smaller than |R1|.")
p.add_argument("--min-post-potfrac", type=float, default=0.25, help="postflop raise pot fraction below this takes the size aux. Does not change latent_to_chips.")
p.add_argument("--size-aux-coef", type=float, default=0.03, help="size-too-small aux, annealed toward one fifth of this value. Must be in [0, 0.05].")
p.add_argument("--checkback-bonus", type=float, default=0.02, help="GAE bonus for an IP multiway high-SPR weak-made postflop check. Not blanket. [0, 0.05].")
p.add_argument("--calldown-bonus", type=float, default=0.02, help="GAE bonus for calling a postflop bet with made>=pair. [0, 0.05].")
p.add_argument("--escalators", type=int, default=1, choices=(0, 1), help="1 seats esc3/esc4/esc5 in the frozen pool")
p.add_argument("--no-escalators", action="store_true", help="omit esc3/esc4/esc5")
p.add_argument("--escalator-floor", type=float, default=0.20, help="PFSP prior and later minimum for esc3/esc4/esc5. Unseen weight is this, not 1. A raw weight already above the floor is not pinned. Cap stays --escalator-cap.")
p.add_argument("--escalator-cap", type=float, default=1.50, help="PFSP cap so a hot escalator cannot fill every frozen seat")
p.add_argument("--feat-bump", type=int, default=0, help="must stay 0. Refuses a feature-width change; tip schema is 120-d continuous-v1.")
p.add_argument("--pfsp-floor", type=float, default=0.05)
p.add_argument("--pfsp-power", type=float, default=1.0)
p.add_argument("--pfsp-mbb-scale", type=float, default=10000.0, help="weight += max(0, -mean_mbb) / this. Platform mbb; v10 was 100 on a 100x-small mbb, so the weight is unchanged")
p.add_argument("--spike-min-hands", type=int, default=50000, help="no snapshot can enter best: before this many table-hands")
p.add_argument("--v8-ckpt", default="", help="MAIN v8 continuous net1_h1440000 .pt or export .js; empty searches")
p.add_argument("--discrete-ckpt", default="", help="TEST v1 discrete net4_h14000 .pt; empty searches")
p.add_argument("--no-v8", action="store_true")
p.add_argument("--no-discrete", action="store_true")
p.add_argument("--no-rule", action="store_true", help="omit the H1-v7 rule opponent")
p.add_argument("--ckpt-every", type=int, default=5000)
p.add_argument("--seed", type=int, default=20261018)
p.add_argument("--out", default="runs/run0")
p.add_argument("--resume", action="store_true", help="Continue the same --out and the same --hands after a queue kill. Refuses a checkpoint whose saved --hands differs. Do not resume a pilot 2M latest.pt into 20M.")
p.add_argument("--init-from", default="", help="V11-O1, opt-in: 'v10mix' (init/v10mix.pt), a .pt with 6 'nets' state dicts, or one snapshot copied to all 6. Weights only; optimisers and schedules start fresh. Not a resume.")
a = p.parse_args()
t_start = time.time()


class _Tee:
    """Mirror a stream into {out}/train.log (V11-M6). Appends on resume."""

    def __init__(self, stream, log):
        self.stream, self.log = stream, log

    def write(self, text):
        self.stream.write(text)
        self.log.write(text)
        return len(text)

    def flush(self):
        self.stream.flush()
        self.log.flush()

    def isatty(self):
        return False


os.makedirs(a.out, exist_ok=True)
_train_log = open(a.out + "/train.log", "a", buffering=1)
sys.stdout = _Tee(sys.stdout, _train_log)
sys.stderr = _Tee(sys.stderr, _train_log)
print("======== VERSION poker-v11 ========", flush=True)

if a.tables < 2 or a.tables % 2:
    raise SystemExit("--tables must be an even integer >= 2 (pairs of 6-max tables)")
if a.hands < 2:
    raise SystemExit("--hands must be >= 2 table-hands")
if a.ppo_epochs < 1:
    raise SystemExit("--ppo-epochs must be >= 1")
if not (0.0 < a.adv_beta < 1.0):
    raise SystemExit("--adv-beta must be in (0, 1)")
if not (0.0 < a.clip_eps < 1.0):
    raise SystemExit("--clip-eps must be in (0, 1)")
if a.feat_bump != 0:
    raise SystemExit(
        f"--feat-bump {a.feat_bump} refused. Tip schema stays continuous-v1 / 120-d. "
        "This trainer does not widen features."
    )
for _name, _val in (
    ("size-aux-coef", a.size_aux_coef),
    ("checkback-bonus", a.checkback_bonus),
    ("calldown-bonus", a.calldown_bonus),
):
    if _val < 0.0 or _val > 0.05:
        raise SystemExit(f"--{_name} must be in [0, 0.05] (signed aux cap)")
if a.heat_fold_bias < 0:
    raise SystemExit("--heat-fold-bias must be >= 0")
if a.heat_fold_bias > 0 and a.heat_fold_bias_end <= 0:
    raise SystemExit(
        "--heat-fold-bias-end must be > 0 when heat is on "
        "(residual anti-war floor; heat1=0 is not this schedule)"
    )
if a.heat_fold_bias > 0 and a.heat_fold_bias_end > a.heat_fold_bias:
    raise SystemExit("--heat-fold-bias-end must be <= --heat-fold-bias (the bias never increases)")
if a.reward_cap_bb < 0 or a.spr_jam_cap_bb < 0:
    raise SystemExit("reward caps must be >= 0 (0 disables that cap)")
if not (a.free_check_fold_penalty < a.fold_penalty < 0):
    raise SystemExit("R2 must be more negative than R1, and R1 must be negative")
if not (0 < a.check_bonus < abs(a.fold_penalty)):
    raise SystemExit("R3 must be positive and smaller than |R1|")
if a.escalator_floor <= 0 or a.escalator_cap < a.escalator_floor:
    raise SystemExit("--escalator-floor must be > 0 and --escalator-cap must be >= floor")
if PE.TIP_EXPORT:
    raise SystemExit(
        "Amendment B6: this trainer does not tip. Composite LCB is not a tip go, "
        "and a clean composite fold count does not export."
    )
panels = [x for x in a.panels.split(",") if x]
diag_panels = [x for x in a.diag_panels.split(",") if x and x not in panels]
if not panels:
    raise SystemExit("--panels must name at least one panel")
for _pn in panels + diag_panels:
    PE.panel_opponent(_pn)
if min(a.panel_screen_deals, a.panel_confirm_deals) < 2 or (diag_panels and a.panel_diag_deals < 2):
    raise SystemExit("panel deal counts must be >= 2 (SE needs two deals)")
if a.panel_every < 2 or a.keep < 1 or a.confirm_max < 0:
    raise SystemExit("--panel-every >= 2, --keep >= 1 and --confirm-max >= 0 are required")
confirm_seeds = {p: a.confirm_seed + j for j, p in enumerate(panels + diag_panels)}
use_escalators = bool(a.escalators) and not a.no_escalators
target = even_target(a.hands)
if target != a.hands:
    print(f"note: odd --hands {a.hands} rounded down to {target} even table-hands", flush=True)

dev = torch.device("cuda" if (a.device == "auto" and torch.cuda.is_available()) else ("cpu" if a.device == "auto" else a.device))
os.makedirs(a.out + "/snapshots", exist_ok=True)
rng = random.Random(a.seed)
torch.manual_seed(a.seed)
np.random.seed(a.seed)
D = feat_dim()
nets = [PokerNet(D, a.hidden).to(dev) for _ in range(6)]
opts = [torch.optim.AdamW(n.parameters(), lr=a.lr, weight_decay=a.wd) for n in nets]
n_params = sum(x.numel() for x in nets[0].parameters())
expect_params = trunk_param_count(D, a.hidden)
if n_params != expect_params or D != 120:
    raise SystemExit(
        f"unexpected arch params={n_params} expected={expect_params} d_in={D}; "
        "v11 learnable trunk is one GRU + GELU projection (same as v10)"
    )

INIT_ALIASES = {"v10mix": "init/v10mix.pt"}


def load_init_states(spec):
    """Six learnable state dicts for --init-from, shape-checked against this trunk."""
    path = find_checkpoint(INIT_ALIASES.get(spec, spec), [])
    if not path:
        raise SystemExit(f"--init-from {spec!r}: file not found")
    ck = torch.load(path, map_location="cpu", weights_only=False)
    if isinstance(ck, dict) and isinstance(ck.get("nets"), list):
        states, names = ck["nets"], ck.get("names") or [f"{Path(path).stem}[{k}]" for k in range(len(ck["nets"]))]
    else:
        sd = ck["state_dict"] if isinstance(ck, dict) and "state_dict" in ck else ck
        states, names = [sd] * 6, [Path(path).stem] * 6
    if len(states) != 6:
        raise SystemExit(f"--init-from {spec!r} has {len(states)} nets; need 6")
    for k, sd in enumerate(states):
        w = sd.get("gru.weight_ih_l0")
        if w is None or "size.weight" not in sd or tuple(w.shape) != (3 * a.hidden, D):
            raise SystemExit(f"--init-from {spec!r} net {k} is not the GRU {D}->{a.hidden} continuous trunk")
    return states, names, str(path)


init_names = None
if a.init_from:
    if a.resume and os.path.exists(a.out + "/latest.pt"):
        raise SystemExit("--init-from starts a fresh run; drop it to --resume, or use a new --out")
    _states, init_names, init_path = load_init_states(a.init_from)
    for _net, _sd in zip(nets, _states):
        _net.load_state_dict(_sd)
    print(f"init-from {init_path}: " + ", ".join(f"net{k}<-{nm}" for k, nm in enumerate(init_names)), flush=True)

pop = Population()
learn_actors = []
for i, net in enumerate(nets):
    actor = LearnableActor(copy.deepcopy(net).cpu().eval())
    learn_actors.append(actor)
    pop.put("learn", i, actor)

base_ids = []
frozen_paths = {"v8": None, "discrete_v1": None, PE.REF_ID: None}


def _add_v8(path):
    net, _ck = load_continuous(path)
    pop.put("frozen", "v8", FrozenContinuousActor(net, "v8"))
    frozen_paths["v8"] = str(path)
    if "v8" not in base_ids:
        base_ids.append("v8")


def _add_discrete(path):
    net, _ck = load_discrete(path)
    pop.put("frozen", "discrete_v1", FrozenDiscreteActor(net, "discrete_v1"))
    frozen_paths["discrete_v1"] = str(path)
    if "discrete_v1" not in base_ids:
        base_ids.append("discrete_v1")


if not a.no_rule:
    pop.put("frozen", "h1v7", RuleActor("h1v7"))
    base_ids.append("h1v7")
if use_escalators:
    for fid in ESCALATOR_IDS:
        pop.put("frozen", fid, RuleActor(fid, ACT_FNS[fid]))
        base_ids.append(fid)
if not a.no_v8:
    found = find_checkpoint(a.v8_ckpt, V8_CANDIDATES)
    if found:
        _add_v8(found)
        print(f"frozen v8 <- {found}", flush=True)
    else:
        print("frozen v8 not found (searched .pt then export .js); pool without MAIN v8", flush=True)
if not a.no_discrete:
    found = find_checkpoint(a.discrete_ckpt, DISCRETE_CANDIDATES)
    if found:
        _add_discrete(found)
        print(f"frozen discrete v1 <- {found}", flush=True)
    else:
        print("frozen discrete v1 not found; pool without net4_h14000", flush=True)
v10_live_path = find_checkpoint(a.v10_live_ckpt, V10_LIVE_CANDIDATES)
if not v10_live_path:
    raise SystemExit(
        "MAIN v10 (frozen/v10_live_net3_h505000.pt) not found. v11 pins it in the pool "
        "and pairs every panel against it (V11-M3); pass --v10-live-ckpt."
    )
_v10_net, _ck = load_continuous(v10_live_path)
pop.put("frozen", PE.REF_ID, FrozenContinuousActor(_v10_net, PE.REF_ID))
frozen_paths[PE.REF_ID] = str(v10_live_path)
base_ids.append(PE.REF_ID)
print(f"frozen MAIN v10 (pinned) <- {v10_live_path}", flush=True)
ref_state = {k: v.detach().cpu().clone() for k, v in _v10_net.state_dict().items()}
# Panels need their opponents even when the training pool drops them (--no-v8 etc.).
panel_paths = {
    "v8": find_checkpoint(a.v8_ckpt, V8_CANDIDATES),
    "discrete_v1": find_checkpoint(a.discrete_ckpt, DISCRETE_CANDIDATES),
    PE.REF_ID: v10_live_path,
}
panel_runner = PE.PanelRunner(panel_paths, panels + diag_panels, a.panel_workers, a.out + "/panel_tmp")

best_ids = []
iters = math.ceil(target / a.tables)
total_updates = max(1, iters // a.accum)
warm = max(1, int(a.warmup_frac * total_updates))


def lr_at(u):
    if u < warm:
        return a.lr * (u + 1) / warm
    t = (u - warm) / max(1, total_updates - warm)
    return a.lr_min + 0.5 * (a.lr - a.lr_min) * (1 + math.cos(math.pi * min(1.0, t)))


roll = [collections.deque(maxlen=a.roll_window) for _ in range(6)]
roll_train = [collections.deque(maxlen=a.roll_window) for _ in range(6)]
league = []
pfsp = {}
panel_state = {"evals": 0, "history": [], "gate_rejects": [], "panel_s": 0.0}
adv_stats = [{"m1": 0.0, "m2": 0.0, "n": 0} for _ in range(6)]
CUT_COUNTERS = {
    "train_cap_hit": 0,
    "heat_spots": 0,
    "checkback_spots": 0,
    "checkback_checks": 0,
    "calldown_spots": 0,
    "calldown_calls": 0,
    "premium_spots": 0,
    "premium_allin": 0,
    "premium_raise": 0,
}
st = {"hands": 0, "it": 0, "upd": 0, "illegal": 0, "decisions": 0, "learn_decisions": 0}
st.update(CUT_COUNTERS)


def pool_ids():
    return list(base_ids) + list(best_ids)


def refresh_best():
    global best_ids
    for key in list(pop.actors):
        if key[0] == "frozen" and str(key[1]).startswith("best:"):
            del pop.actors[key]
    ids = []
    for row in league:
        fid = best_fid(row["path"])
        net, _ck = load_continuous(row["path"])
        pop.put("frozen", fid, FrozenContinuousActor(net, fid))
        ids.append(fid)
    best_ids = ids


def pack_net(net, hands, score, eligible, extra=None):
    body = {
        "state_dict": {k: v.detach().cpu() for k, v in net.state_dict().items()},
        "hands": int(hands),
        "panel_lcb90": None if score is None else float(score),
        "d_in": D,
        "hidden": a.hidden,
        "seats": 6,
        "arch": "poker-v11",
        "version": "v11",
        "trunk": "gru",
        "activation": "gelu",
        "n_actions": 4,
        "feat_bump": 0,
        "pick_eligible": bool(eligible),
    }
    if extra:
        body.update(extra)
    return body


def save_torch(path, payload):
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    torch.save(payload, path)


if a.resume and os.path.exists(a.out + "/latest.pt"):
    ck = torch.load(a.out + "/latest.pt", map_location=dev, weights_only=False)
    if ck.get("arch") != "poker-v11" or ck.get("version") != "v11":
        raise SystemExit(
            f"refusing to resume {a.out}/latest.pt arch={ck.get('arch')!r}. "
            "Only a poker-v11 latest.pt resumes here. v10 nets can seed a fresh --out via --init-from."
        )
    pi = ck["nets"][0]["pi.weight"]
    if tuple(pi.shape) != tuple(nets[0].pi.weight.shape) or "size.weight" not in ck["nets"][0]:
        raise SystemExit("refusing to resume: learnable head is not the continuous 4-way + size head")
    gru_w = ck["nets"][0].get("gru.weight_ih_l0")
    if gru_w is None:
        raise SystemExit(
            "refusing to resume: checkpoint has no GRU trunk. "
            "ReLU MLP checkpoints are incompatible with the GRU+GELU trunk. "
            "Start a fresh --out. Do not load an old .pt into this run."
        )
    if int(gru_w.shape[1]) != D or int(gru_w.shape[0]) != 3 * a.hidden:
        raise SystemExit(
            f"refusing to resume: GRU shape {tuple(gru_w.shape)} does not match "
            f"d_in={D} hidden={a.hidden}"
        )
    feat_why = checkpoint_feat_mismatch(ck, D)
    if feat_why:
        raise SystemExit(f"refusing to resume: {feat_why}")
    if checkpoint_blocks_resume(ck):
        raise SystemExit(
            f"refusing to resume {a.out}/latest.pt stop_reason={ck.get('stop_reason')!r}. "
            "fold_dist_abort is fail-closed: the live nets are not tippable and the run does not continue."
        )
    hands_why = resume_hands_mismatch((ck.get("args") or {}).get("hands"), a.hands)
    if hands_why:
        raise SystemExit(f"refusing to resume {a.out}/latest.pt: {hands_why}")
    for i in range(6):
        nets[i].load_state_dict(ck["nets"][i])
        opts[i].load_state_dict(ck["opts"][i])
        learn_actors[i].sync_from(nets[i])
    st = ck["st"]
    league = ck.get("league", [])
    panel_state = ck.get("panel_state", panel_state)
    adv_stats = ck.get("adv_stats") or adv_stats
    pfsp = ck.get("pfsp", {})
    rng.setstate(ck["rng"])
    if ck.get("np_rng") is not None:
        np.random.set_state(ck["np_rng"])
    if ck.get("torch_rng") is not None:
        torch.set_rng_state(ck["torch_rng"])
    for i, r in enumerate(ck["roll"]):
        roll[i].extend(r)
    for i, r in enumerate(ck.get("roll_train") or []):
        roll_train[i].extend(r)
    for key, default in CUT_COUNTERS.items():
        st.setdefault(key, default)
    refresh_best()
    print("resumed", st, "pool", pool_ids(), flush=True)
else:
    _init_note = f"init from {a.init_from} ({init_names[0]}), not a pick" if a.init_from else "gaussian init, not a pick"
    save_torch(a.out + "/gaussian_net0.pt", pack_net(nets[0], 0, None, False, {"note": _init_note}))

if not pool_ids():
    raise SystemExit("frozen pool is empty; leave H1-v7 on, or pass a v8 / discrete checkpoint")


def running_adv_moments(stat, adv, beta):
    """Update one net's EMA of E[A] and E[A^2]; return the bias-corrected (mean, std)."""
    stat["m1"] = beta * stat["m1"] + (1.0 - beta) * float(adv.mean())
    stat["m2"] = beta * stat["m2"] + (1.0 - beta) * float((adv * adv).mean())
    stat["n"] += 1
    corr = 1.0 - beta ** stat["n"]
    mean = stat["m1"] / corr
    var = max(stat["m2"] / corr - mean * mean, 0.0)
    return mean, math.sqrt(var)


def _normalize_episodes(episodes, i):
    """Normalise advantages across every timestep. Keep each hand intact.

    batch: standardise over this update (v10; about 18 decisions per net at 8x4).
    running: subtract / divide by the net's EMA moments over past updates.
    """
    flat = [float(row[7]) for ep in episodes for row in ep]
    adv = torch.tensor(flat, dtype=torch.float32)
    if a.adv_norm == "running":
        mean, std = running_adv_moments(adv_stats[i], adv, a.adv_beta)
        adv = (adv - mean) / (std + 1e-6)
    else:
        adv = (adv - adv.mean()) / (adv.std() + 1e-6)
    out = []
    k = 0
    for ep in episodes:
        rows = []
        for row in ep:
            row = list(row)
            row[7] = float(adv[k])
            k += 1
            rows.append(tuple(row))
        out.append(rows)
    return out


def _pack_episodes(episodes):
    """Pad hands into [B, T, ...]. h is reset inside the GRU forward (h=None)."""
    lengths = [len(ep) for ep in episodes]
    tmax = max(lengths)
    batch = len(episodes)
    d_in = len(episodes[0][0][0])
    x = torch.zeros(batch, tmax, d_in, device=dev)
    msk = torch.zeros(batch, tmax, 4, dtype=torch.bool, device=dev)
    ac = torch.zeros(batch, tmax, dtype=torch.long, device=dev)
    z = torch.zeros(batch, tmax, device=dev)
    logp_old = torch.zeros(batch, tmax, device=dev)
    temp_t = torch.zeros(batch, tmax, device=dev)
    eps_t = torch.zeros(batch, tmax, device=dev)
    adv = torch.zeros(batch, tmax, device=dev)
    ret = torch.zeros(batch, tmax, device=dev)
    heat_t = torch.zeros(batch, tmax, device=dev)
    small_t = torch.zeros(batch, tmax, device=dev)
    pfrac_t = torch.zeros(batch, tmax, device=dev)
    valid = torch.zeros(batch, tmax, dtype=torch.bool, device=dev)
    for b, ep in enumerate(episodes):
        for t, row in enumerate(ep):
            x[b, t] = torch.as_tensor(row[0], dtype=torch.float32, device=dev)
            msk[b, t] = torch.as_tensor(row[1], dtype=torch.bool, device=dev)
            ac[b, t] = int(row[2])
            z[b, t] = float(row[3])
            logp_old[b, t] = float(row[4])
            temp_t[b, t] = float(row[5])
            eps_t[b, t] = float(row[6])
            adv[b, t] = float(row[7])
            ret[b, t] = float(row[8])
            heat_t[b, t] = float(row[9])
            small_t[b, t] = float(row[10])
            pfrac_t[b, t] = float(row[11])
            valid[b, t] = True
    return x, msk, ac, z, logp_old, temp_t, eps_t, adv, ret, heat_t, small_t, pfrac_t, valid


def update(buf):
    frac = min(1.0, st["hands"] / target)
    sched = explore_schedule(frac, a.ent0, a.ent1, a.eps0, a.eps1, a.temp0, a.temp1)
    ent_c = sched["ent_c"]
    size_c = aux_coef(a.size_aux_coef, frac)
    heat_b = heat_fold_bias(frac, a.heat_fold_bias, a.heat_fold_bias_end)
    lr = lr_at(st["upd"])
    infos = []
    for i in range(6):
        episodes = [ep for ep in buf[i] if ep]
        n_steps = sum(len(ep) for ep in episodes)
        if n_steps < 2:
            continue
        st["update_steps"] = st.get("update_steps", 0) + n_steps
        st["update_nets"] = st.get("update_nets", 0) + 1
        episodes = _normalize_episodes(episodes, i)
        mb = max(1, min(a.minibatch, n_steps))
        last = None
        nets[i].train()
        for _epoch in range(a.ppo_epochs):
            perm = torch.randperm(len(episodes), device=dev).tolist()
            chunk = []
            steps = 0
            batches = []
            for ei in perm:
                chunk.append(episodes[ei])
                steps += len(episodes[ei])
                if steps >= mb:
                    batches.append(chunk)
                    chunk = []
                    steps = 0
            if chunk:
                batches.append(chunk)
            for chunk in batches:
                x, msk, ac, z, logp_old, temp_t, eps_t, adv, ret, heat_t, small_t, pfrac_t, valid = _pack_episodes(chunk)
                # h=None: each hand starts at zero. Do not shuffle timesteps apart.
                lg_seq, sz_seq, v_seq, _h = nets[i](x)
                b_idx, t_idx = valid.nonzero(as_tuple=True)
                lg = lg_seq[b_idx, t_idx]
                sz = sz_seq[b_idx, t_idx]
                v = v_seq[b_idx, t_idx]
                logp = behavior_logp(
                    lg, sz, msk[b_idx, t_idx], ac[b_idx, t_idx], z[b_idx, t_idx],
                    temp_t[b_idx, t_idx], eps_t[b_idx, t_idx],
                )
                loss, info = policy_value_loss(
                    logp, logp_old[b_idx, t_idx], v, ret[b_idx, t_idx], adv[b_idx, t_idx],
                    lg, sz, msk[b_idx, t_idx], a.clip_eps, a.vcoef, ent_c,
                )
                if heat_applied(heat_b):
                    loss = loss + heat_fold_loss(lg, msk[b_idx, t_idx], heat_b, heat_t[b_idx, t_idx])
                if size_c > 0:
                    loss = loss + size_shortfall_loss(
                        sz[:, 0], pfrac_t[b_idx, t_idx], small_t[b_idx, t_idx], a.min_post_potfrac, size_c,
                    )
                for g in opts[i].param_groups:
                    g["lr"] = lr
                opts[i].zero_grad()
                loss.backward()
                torch.nn.utils.clip_grad_norm_(nets[i].parameters(), a.clip)
                opts[i].step()
                last = info
        learn_actors[i].sync_from(nets[i])
        nets[i].eval()
        if last:
            infos.append(last)
    st["upd"] += 1
    return lr, ent_c, infos


def save_latest():
    payload = {
        "nets": [n.state_dict() for n in nets],
        "opts": [o.state_dict() for o in opts],
        "st": st,
        "league": league,
        "panel_state": panel_state,
        "adv_stats": adv_stats,
        "pfsp": pfsp,
        "rng": rng.getstate(),
        "np_rng": np.random.get_state(),
        "torch_rng": torch.get_rng_state(),
        "roll": [list(r) for r in roll],
        "roll_train": [list(r) for r in roll_train],
        "args": vars(a),
        "arch": "poker-v11",
        "version": "v11",
        "trunk": "gru",
        "activation": "gelu",
        "d_in": D,
        "feat_bump": 0,
        "frozen_paths": frozen_paths,
        "counters": counter_semantics(st["hands"]) if st["hands"] % 2 == 0 else None,
    }
    if st.get("stop_reason"):
        payload["stop_reason"] = st["stop_reason"]
        payload["tippable"] = False
    torch.save(payload, a.out + "/latest.pt")


def _fail_closed_fold_abort(decision):
    """Stop the run. Leave checkpoints. Do not export or promote live nets."""
    if (
        decision["exit_code"] == 0
        or decision.get("tippable")
        or decision.get("write_export")
        or decision.get("promote_latest")
    ):
        raise SystemExit("fold_dist_abort decision is not fail-closed")
    st["stop_reason"] = decision["stop_reason"]
    st["tippable"] = False
    save_latest()
    msg = fold_abort_message(decision)
    print(msg, flush=True)
    raise SystemExit(msg)


def _cand_states():
    return {f"net{i}": {k: v.detach().cpu().clone() for k, v in nets[i].state_dict().items()} for i in range(6)}


def _screen_seeds(e):
    seeds = {p: a.panel_seed + 7919 * e + j for j, p in enumerate(panels)}
    clash = set(seeds.values()) & set(confirm_seeds.values())
    if clash:
        raise SystemExit(f"screen seeds {sorted(clash)} collide with the confirm set; move --panel-seed")
    return seeds


def _score_block(hands_by_panel, ref_by_panel, names):
    per = {p: PE.paired(hands_by_panel[p], ref_by_panel[p]) for p in names}
    beh = {p: PE.behaviour(hands_by_panel[p]) for p in names}
    return per, beh


def _round(obj, nd=1):
    if isinstance(obj, float):
        return obj if obj != obj else round(obj, nd)
    if isinstance(obj, dict):
        return {k: _round(v, nd) for k, v in obj.items()}
    if isinstance(obj, list):
        return [_round(v, nd) for v in obj]
    return obj


PANEL_COLS = ("d", "se", "abs", "vpip", "pfr", "cpv", "pf", "commit_mbb", "other_mbb")


def _panel_csv_header():
    cols = ["table_hands", "eval", "stage", "net", "hands_ok", "seed0", "deals",
            "composite", "se", "lcb90", "premium_folds", "diag_premium_folds", "gate"]
    for p in panels + diag_panels:
        cols += [f"{p}_{c}" for c in PANEL_COLS]
    return ",".join(cols) + "\n"


def _panel_csv_row(e, stage, net, hands_ok, seed0, deals, comp, per, beh, gate, folds=None):
    def f(x):
        return "" if x is None or (isinstance(x, float) and x != x) else (f"{x:.1f}" if isinstance(x, float) else str(x))
    if folds is None:
        folds = PE.split_fold_gates(beh or {}, panels, diag_panels)
    diag_scored = bool(beh) and any(p in beh for p in diag_panels)
    row = [st["hands"], e, stage, net, int(bool(hands_ok)), seed0, deals,
           f(comp and comp["mbb"]), f(comp and comp["se"]), f(comp and comp["lcb90"]),
           folds["composite_premium_folds"],
           folds["diag_premium_folds"] if diag_scored else "",
           "" if gate is None else int(bool(gate))]
    for p in panels + diag_panels:
        pr, bh = (per or {}).get(p), (beh or {}).get(p)
        if bh is None:
            row += [""] * len(PANEL_COLS)
            continue
        row += [f(pr and pr["mbb"]), f(pr and pr["se"]), f(bh["mbb"]), f(bh["vpip_pct"]), f(bh["pfr_pct"]),
                f(bh["committed_per_vpip_pct"]), bh["premium_first_action_folds"],
                f(bh["mbb_from_committed_hands"]), f(bh["mbb_from_other_hands"])]
    panel_csv.write(",".join(str(x) for x in row) + "\n")


ref_confirm = {}


def _ref_confirm():
    """MAIN v10 on the fixed confirm deals, computed once per process and kept on disk."""
    if not ref_confirm:
        specs = {p: (confirm_seeds[p], a.panel_confirm_deals) for p in panels}
        specs.update({p: (confirm_seeds[p], a.panel_diag_deals) for p in diag_panels})
        ref_confirm.update(panel_runner.score({"ref": ref_state}, specs)["ref"])
        np.savez(a.out + "/panel/ref_confirm.npz", **{p: PE.per_deal(h) for p, h in ref_confirm.items()})
        beh = {p: PE.behaviour(h) for p, h in ref_confirm.items()}
        _panel_csv_row(panel_state["evals"], "ref_confirm", "v10_live", True, a.confirm_seed,
                       a.panel_confirm_deals, None, None, beh, None)
    return ref_confirm


def _confirm(e, names, cands, hands_ok):
    ref = _ref_confirm()
    specs = {p: (confirm_seeds[p], a.panel_confirm_deals) for p in panels}
    specs.update({p: (confirm_seeds[p], a.panel_diag_deals) for p in diag_panels})
    scored = panel_runner.score({n: cands[n] for n in names}, specs)
    out = {}
    for name in names:
        per, beh = _score_block(scored[name], ref, panels + diag_panels)
        comp = PE.composite([per[p] for p in panels])
        # Pool and the tip fold HARD-BLOCK both use composite panels only.
        # discrete_v1x5 (and other diag) folds are reported and do not veto best:.
        # tip_fold_hard_ok is recorded. TIP_EXPORT is false: this does not tip.
        gates = PE.split_fold_gates(beh, panels, diag_panels)
        gate = gates["pool_admit"]
        i = int(name[3:])
        tag = f"net{i}_h{st['hands']}"
        np.savez(a.out + f"/panel/confirm_e{e}_{tag}.npz", **{p: PE.per_deal(h) for p, h in scored[name].items()})
        _panel_csv_row(e, "confirm", name, hands_ok, a.confirm_seed, a.panel_confirm_deals,
                       comp, per, beh, gate, gates)
        out[name] = {"net": i, "hands": st["hands"], "eval": e, "composite": comp,
                     "panels": {p: per[p] for p in panels}, "diag": {p: per[p] for p in diag_panels},
                     "behaviour": beh, "gate": gate,
                     "premium_folds": gates["composite_premium_folds"],
                     "diag_premium_folds": gates["diag_premium_folds"],
                     "tip_fold_hard_ok": gates["tip_fold_hard_ok"]}
    return out


def panel_eval(final):
    """V11-M2/M5: screen all 6 nets on fresh deals, confirm the close ones, keep the global top-k."""
    t_eval = time.time()
    e = panel_state["evals"]
    cands = _cand_states()
    screen_seeds = _screen_seeds(e)
    specs = {p: (screen_seeds[p], a.panel_screen_deals) for p in panels}
    scored = panel_runner.score(dict(cands, ref=ref_state), specs)
    ref = scored.pop("ref")
    _panel_csv_row(e, "ref_screen", "v10_live", True, screen_seeds[panels[0]], a.panel_screen_deals,
                   None, None, {p: PE.behaviour(ref[p]) for p in panels}, None)
    hands_ok = st["hands"] >= a.spike_min_hands
    kth = league[a.keep - 1]["score"] if len(league) >= a.keep else -float("inf")
    screen = {}
    for name in cands:
        per, beh = _score_block(scored[name], ref, panels)
        comp = PE.composite([per[p] for p in panels])
        gates = PE.split_fold_gates(beh, panels, ())
        screen[name] = {"composite": comp, "premium_folds": gates["composite_premium_folds"],
                        "gate": gates["pool_admit"]}
        _panel_csv_row(e, "screen", name, hands_ok, screen_seeds[panels[0]], a.panel_screen_deals,
                       comp, per, beh, gates["pool_admit"], gates)
    if final:
        to_confirm = list(cands)
    else:
        close = [
            n for n in cands
            if hands_ok and screen[n]["gate"]
            and screen[n]["composite"]["mbb"] + a.confirm_z * screen[n]["composite"]["se"] >= kth
        ]
        close.sort(key=lambda n: -screen[n]["composite"]["mbb"])
        to_confirm = close[:a.confirm_max]
    confirmed = _confirm(e, to_confirm, cands, hands_ok) if to_confirm else {}
    entered, evicted_paths = [], []
    for name, row in confirmed.items():
        i = row["net"]
        summary = {
            "eval": e, "net": i, "hands": row["hands"], "score": row["composite"]["lcb90"],
            "composite": row["composite"]["mbb"], "se": row["composite"]["se"], "gate": row["gate"],
            "premium_folds": row["premium_folds"], "diag_premium_folds": row["diag_premium_folds"],
            "tip_fold_hard_ok": row["tip_fold_hard_ok"], "final": bool(final),
        }
        panel_state["history"].append(_round(summary))
        if not row["gate"]:
            panel_state["gate_rejects"].append(_round(dict(summary, reason="composite premium first-action fold")))
            continue
        if not hands_ok:
            continue
        lcb = row["composite"]["lcb90"]
        path = f"{a.out}/snapshots/net{i}_h{st['hands']}_lcb{lcb:+.0f}.pt"
        entry = {
            "score": float(lcb), "hands": st["hands"], "net": i, "path": path, "eval": e,
            "composite": row["composite"], "panels": row["panels"], "diag": row["diag"],
            "behaviour": row["behaviour"],
            "confirm_seed": a.confirm_seed, "confirm_deals": a.panel_confirm_deals,
            "diag_deals": a.panel_diag_deals,
        }
        kept, evicted = league_insert(league, entry, a.keep)
        if kept:
            save_torch(path, pack_net(nets[i], st["hands"], lcb, True, {"panel": _round(entry["composite"])}))
            entered.append(i)
        evicted_paths += [old["path"] for old in evicted]
    for old in evicted_paths:
        if os.path.exists(old) and all(row["path"] != old for row in league):
            os.remove(old)
    entered = [i for i in entered if any(r["net"] == i and r["hands"] == st["hands"] for r in league)]
    refresh_best()
    dt = time.time() - t_eval
    panel_state["evals"] = e + 1
    panel_state["panel_s"] = float(panel_state.get("panel_s", 0.0)) + dt
    write_best3(screen, confirmed if final else None)
    panel_csv.flush()

    def fmt(x):
        return f"{x:+.0f}"
    print(
        f"  PANEL h={st['hands']} eval={e} screen_comp=["
        + " ".join(fmt(screen[f"net{i}"]["composite"]["mbb"]) for i in range(6)) + "] "
        f"confirmed={{{', '.join(f'{n}:{fmt(r['composite']['lcb90'])}' for n, r in confirmed.items())}}} "
        f"entered={entered} league=[" + " ".join(f"net{r['net']}@{r['hands']}:{fmt(r['score'])}" for r in league) + "] "
        f"gate_rejects={len(panel_state['gate_rejects'])} {dt:.0f}s",
        flush=True,
    )


def write_best3(screen=None, final=None):
    payload = {
        "version": "v11",
        "arch": "poker-v11",
        "table_hands": st["hands"],
        "seat_hands_per_bot": st["hands"] // 2,
        "note": (
            "league_best = global top-k by confirm LCB90 of the equal-weight composite "
            "(h1v7x5, v8x5, v10x5, mixed5, esc5x5) vs MAIN v10. "
            "Gate: premium (QQ+/AK) first-action folds == 0 on those composite panels. "
            "Diagnostic folds do not veto best:. Composite LCB is not a tip. Not a tip."
        ),
        "selection": {
            "panels": panels, "diag_panels": diag_panels, "screen_deals": a.panel_screen_deals,
            "confirm_deals": a.panel_confirm_deals, "diag_deals": a.panel_diag_deals,
            "panel_seed": a.panel_seed, "confirm_seed": a.confirm_seed, "confirm_seeds": confirm_seeds,
            "confirm_z": a.confirm_z, "confirm_max": a.confirm_max, "k": a.keep,
            "min_hands": a.spike_min_hands, "reference": PE.REF_ID, "reference_path": str(v10_live_path),
        },
        "league_best": [_round(r) for r in league],
        "pool": pool_ids(),
        "panel_evals": panel_state["evals"],
        "gate_rejects": panel_state["gate_rejects"],
        "panel_s": round(float(panel_state.get("panel_s", 0.0)), 1),
        "wall_s": round(time.time() - t_start, 1),
    }
    if screen is not None:
        payload["last_screen"] = _round(screen)
    if ref_confirm:
        payload["reference_confirm"] = _round({p: PE.behaviour(h) for p, h in ref_confirm.items()})
    if final is not None:
        payload["final_confirm"] = _round(final)
    json.dump(payload, open(a.out + "/best3.json", "w"), indent=1)


counts_sem = counter_semantics(target)
print(
    f"VERSION=v11 arch=poker-v11 device={dev} d_in={D} hidden={a.hidden} params/net={n_params} "
    f"seats=6 tables/iter={a.tables} hands={target} "
    f"seat_hands_per_bot={counts_sem['seat_hands_per_bot']} "
    f"learnable_seat_hands={counts_sem['learnable_seat_hands']} "
    f"pool={pool_ids()} clip_eps={a.clip_eps} gae_lambda={a.gae_lambda} gamma={a.gamma} "
    f"ppo_epochs={a.ppo_epochs} updates≈{total_updates} stack=10000 reward=raw-chip-delta "
    f"feat_bump=0 trunk=gru d_in={D} reward_cap_bb={a.reward_cap_bb} spr_jam_cap_bb={a.spr_jam_cap_bb} "
    f"spr_jam_thr={a.spr_jam_thr} fold_penalty={a.fold_penalty} "
    f"free_check_fold_penalty={a.free_check_fold_penalty} check_bonus={a.check_bonus} "
    f"heat_fold_bias={a.heat_fold_bias}->{a.heat_fold_bias_end} "
    f"ent={a.ent0}->{a.ent1} eps={a.eps0}->{a.eps1} temp={a.temp0}->{a.temp1} "
    f"fold_dist_abort>={FOLD_DIST_THRESH} x{FOLD_DIST_K} after {FOLD_DIST_MIN_HANDS} "
    f"escalators={int(use_escalators)} "
    f"esc_floor={a.escalator_floor} esc_cap={a.escalator_cap} size_aux={a.size_aux_coef} "
    f"min_post_potfrac={a.min_post_potfrac} checkback={a.checkback_bonus} calldown={a.calldown_bonus} "
    f"pfsp_mbb_scale={a.pfsp_mbb_scale} mbb=delta*10 accum={a.accum} minibatch={a.minibatch} "
    f"adv_norm={a.adv_norm}" + (f" adv_beta={a.adv_beta}" if a.adv_norm == "running" else "")
    + f" init={a.init_from or 'gaussian'}",
    flush=True,
)
print(
    f"panels={panels} diag={diag_panels} ref={PE.REF_ID} every={a.panel_every} "
    f"screen={a.panel_screen_deals}x6 confirm={a.panel_confirm_deals}x6 diag_deals={a.panel_diag_deals}x6 "
    f"panel_seed={a.panel_seed} confirm_seed={a.confirm_seed} confirm_max={a.confirm_max} "
    f"confirm_z={a.confirm_z} k={a.keep} min_hands={a.spike_min_hands} workers={a.panel_workers} "
    f"gate=composite_premium_folds==0 diag_not_a_veto tip=0",
    flush=True,
)
if target != 20000000:
    print(
        "note: Jacky's 10M seat-hands/bot budget is --hands 20000000 "
        f"(this process is --hands {target}, seat-hands/bot={counts_sem['seat_hands_per_bot']}). "
        "Annealing uses hands/target, so a short run is not a prefix of the 20M schedule.",
        flush=True,
    )

def _median(xs):
    if not xs:
        return float("nan")
    ys = sorted(xs)
    n = len(ys)
    mid = n // 2
    if n % 2:
        return ys[mid]
    return 0.5 * (ys[mid - 1] + ys[mid])


def _rate(num, den):
    if den <= 0:
        return float("nan")
    return float(num) / float(den)


def _fmt_rate(x):
    if x != x:
        return "n/a"
    return f"{x:.2f}"


os.makedirs(a.out + "/panel", exist_ok=True)
_new_panel_csv = not os.path.exists(a.out + "/panel.csv")
panel_csv = open(a.out + "/panel.csv", "a")
if _new_panel_csv:
    panel_csv.write(_panel_csv_header())
logf = open(a.out + "/eval.csv", "a")
if st["hands"] == 0:
    logf.write(
        "table_hands,seat_hands_per_bot,"
        + ",".join(f"net{i}_roll_mbb" for i in range(6))
        + ","
        + ",".join(f"net{i}_roll_mbb_train" for i in range(6))
        + ",lr,temp,eps,ent_c,clip_eps,gae_lambda,gamma\n"
    )
buf = [[] for _ in range(6)]
t0 = time.time()
lr = a.lr
ent_c = a.ent0
last_panel = st["hands"]
last_ckpt = st["hands"]
win_counts, win_fracs, post_fracs = [0, 0, 0, 0], [], []
while st["hands"] < target:
    frac = st["hands"] / target
    sched = explore_schedule(frac, a.ent0, a.ent1, a.eps0, a.eps1, a.temp0, a.temp1)
    temp, eps = sched["temp"], sched["eps"]
    heat_b = heat_fold_bias(frac, a.heat_fold_bias, a.heat_fold_bias_end)
    check_b = aux_coef(a.checkback_bonus, frac)
    call_b = aux_coef(a.calldown_bonus, frac)
    k_tables = min(a.tables, target - st["hands"])
    ids = pool_ids()
    weights = pfsp_weights(pfsp, ids, a.pfsp_floor, a.pfsp_power, a.pfsp_mbb_scale)
    if use_escalators:
        weights = adjust_escalator_weights(ids, weights, pfsp, a.escalator_floor, a.escalator_cap)
    seatings = []
    for _ in range(k_tables // 2):
        t0s, t1s = pair_tables(rng, ids, weights)
        seatings.append(t0s)
        seatings.append(t1s)
    result = play_tables(pop, seatings, rng, temp, eps, False, True, spr_thr=a.spr_jam_thr)
    st["decisions"] += result["decisions"]
    st["learn_decisions"] += result["learn_decisions"]
    for c in range(4):
        win_counts[c] += result["counts"][c]
    win_fracs.extend([x for x in result["potfracs"] if x is not None])
    for k, seating in enumerate(seatings):
        # PFSP and the rolling mbb use the raw chip delta. The clamp is GAE-only.
        observe_table(pfsp, seating, result["deltas"][k])
        for s, (kind, ident) in enumerate(seating):
            if kind != "learn":
                continue
            d = result["deltas"][k][s]
            roll[ident].append(raw_mbb(d))
            traj = result["traj"][k][s]
            premium = bool(traj and traj[0].get("premium"))
            train_d, capped = train_chip_delta(
                d,
                spr=result["jam_spr"][k][s],
                ended_allin=bool(result["ended_allin"][k]),
                reward_cap_bb=a.reward_cap_bb,
                spr_jam_cap_bb=a.spr_jam_cap_bb,
                spr_jam_thr=a.spr_jam_thr,
                premium=premium,
            )
            if capped:
                st["train_cap_hit"] += 1
            roll_train[ident].append(raw_mbb(train_d))
            for step in traj:
                bonus = 0.0
                if step.get("checkback_ok"):
                    st["checkback_spots"] += 1
                    if step["a"] == CHECK_CALL and step["to_call"] == 0:
                        st["checkback_checks"] += 1
                        bonus += check_b
                if step.get("calldown_ok"):
                    st["calldown_spots"] += 1
                    if step["a"] == CHECK_CALL:
                        st["calldown_calls"] += 1
                        bonus += call_b
                if step.get("facing_heat") and not step.get("premium") and heat_b > 0:
                    st["heat_spots"] += 1
                if step.get("premium"):
                    st["premium_spots"] += 1
                    if step["a"] == ALLIN:
                        st["premium_allin"] += 1
                    elif step["a"] == RAISE:
                        st["premium_raise"] += 1
                if step.get("post") and step["a"] == RAISE and step.get("pot_frac") is not None:
                    post_fracs.append(float(step["pot_frac"]))
                step["bonus"] = bonus
            episode = learnable_returns(
                traj, d, a.reward_scale, a.gamma, a.gae_lambda,
                train_delta=train_d, min_post_potfrac=a.min_post_potfrac,
                fold_penalty=a.fold_penalty,
                free_check_fold_penalty=a.free_check_fold_penalty,
                check_bonus=a.check_bonus,
            )
            if episode:
                buf[ident].append(episode)
    st["hands"] += k_tables
    st["it"] += 1
    if st["it"] % a.accum == 0:
        lr, ent_c, _infos = update(buf)
        buf = [[] for _ in range(6)]
    boundary = (st["hands"] // a.eval_every) != ((st["hands"] - k_tables) // a.eval_every) or st["hands"] >= target
    if boundary:
        rm = [(sum(r) / len(r) if r else 0.0) for r in roll]
        rmt = [(sum(r) / len(r) if r else 0.0) for r in roll_train]
        logf.write(
            f"{st['hands']},{st['hands'] // 2},"
            + ",".join(f"{x:.1f}" for x in rm)
            + ","
            + ",".join(f"{x:.1f}" for x in rmt)
            + f",{lr:.2e},{temp:.3f},{eps:.3f},{ent_c:.4f},{a.clip_eps:.3f},{a.gae_lambda:.3f},{a.gamma:.3f}\n"
        )
        logf.flush()
        if st["hands"] % 1000 < k_tables or st["hands"] >= target:
            tot_n = sum(win_counts)
            tot = tot_n or 1
            dist_vals = [n / tot for n in win_counts]
            dist = " ".join(f"{x:.2f}" for x in dist_vals)
            streak = st.get("fold_dist_streak", 0)
            if tot_n > 0:
                streak, decision = observe_fold_window(st["hands"], dist_vals, streak)
                st["fold_dist_streak"] = streak
                if decision is not None:
                    _fail_closed_fold_abort(decision)
            mf = (sum(win_fracs) / len(win_fracs)) if win_fracs else float("nan")
            wsum = sum(weights) or 1.0
            pf = " ".join(f"{fid}:{w / wsum:.2f}" for fid, w in zip(ids, weights))
            p50 = _median(post_fracs)
            p50s = "n/a" if p50 != p50 else f"{p50:.2f}"
            print(
                f"h={st['hands']} table={st['hands']} seat/bot={st['hands'] // 2} {time.time() - t0:.0f}s "
                f"roll_mbb=[" + " ".join(f"{x:+.0f}" for x in rm) + "] "
                f"roll_mbb_train=[" + " ".join(f"{x:+.0f}" for x in rmt) + "] "
                f"lr={lr:.1e} T={temp:.2f} eps={eps:.3f} ent_c={ent_c:.4f} "
                f"clip={a.clip_eps:.2f} lam={a.gae_lambda:.2f} g={a.gamma:.2f} "
                f"dist[f,c,r,a]={dist} fold_streak={streak} raise_potx={mf:.2f} illegal={st['illegal']} pfsp=[{pf}]",
                flush=True,
            )
            print(
                f"  cuts train_cap_hit={st['train_cap_hit']} heat_spots={st['heat_spots']} "
                f"post_potfrac_p50={p50s} "
                f"checkback_rate={_fmt_rate(_rate(st['checkback_checks'], st['checkback_spots']))} "
                f"call_facing_bet_rate={_fmt_rate(_rate(st['calldown_calls'], st['calldown_spots']))} "
                f"premium_allin_rate={_fmt_rate(_rate(st['premium_allin'], st['premium_spots']))} "
                f"premium_raise_rate={_fmt_rate(_rate(st['premium_raise'], st['premium_spots']))} "
                f"decisions_per_net_update={_fmt_rate(_rate(st.get('update_steps', 0), st.get('update_nets', 0)))} "
                f"feat_bump=0",
                flush=True,
            )
            win_counts, win_fracs, post_fracs = [0, 0, 0, 0], [], []
    if st["hands"] - last_panel >= a.panel_every and st["hands"] < target:
        last_panel = st["hands"]
        panel_eval(final=False)
    if st["hands"] - last_ckpt >= a.ckpt_every or st["hands"] >= target:
        last_ckpt = st["hands"]
        save_latest()

if any(buf):
    update(buf)
    buf = [[] for _ in range(6)]
panel_eval(final=True)
save_latest()

save_torch(
    a.out + "/export_net0.pt",
    pack_net(nets[0], st["hands"], None, False, {"note": "end-of-run net0 for export --check; not a pick gate winner"}),
)
if st["illegal"] != 0:
    raise SystemExit(f"illegal actions: {st['illegal']}")
done = counter_semantics(st["hands"])
print(
    "done", st, f"{time.time() - t0:.0f}s",
    f"table_hands={done['table_hands']} seat_hands_per_bot={done['seat_hands_per_bot']} "
    f"learnable_seat_hands={done['learnable_seat_hands']} illegal=0 "
    f"train_cap_hit={st['train_cap_hit']} heat_spots={st['heat_spots']} "
    f"checkback_rate={_fmt_rate(_rate(st['checkback_checks'], st['checkback_spots']))} "
    f"call_facing_bet_rate={_fmt_rate(_rate(st['calldown_calls'], st['calldown_spots']))} "
    f"premium_allin_rate={_fmt_rate(_rate(st['premium_allin'], st['premium_spots']))} "
    f"premium_raise_rate={_fmt_rate(_rate(st['premium_raise'], st['premium_spots']))} "
    f"feat_bump=0",
    flush=True,
)
