"""Frozen-pool composition the v10 learnables actually trained against.

Reads `latest.pt` `pfsp` stats from the 20M-hand run and recomputes the PFSP
seat weights exactly as train.py L733-737 does (pfsp_weights, then
adjust_escalator_weights with the run's args). Reports each frozen id's seat
share and the chance a learnable seat has at least one escalator tablemate.
`learnable_mean_*` is the learnable seats' mean at tables where that id sat
(table-level, not head-to-head).

    POKER_V10=/tmp/pv10/poker/v10 python3 pool_composition.py pool_composition.json
"""
import json
import math
import os
import sys
from pathlib import Path

V10 = Path(os.environ.get("POKER_V10", "/tmp/pv10/poker/v10"))
sys.path.insert(0, str(V10))

import torch  # noqa: E402

import bootstrap  # noqa: F401,E402
from escalators import ESCALATOR_IDS, adjust_escalator_weights  # noqa: E402
from league import N_FROZEN, N_LEARN, SEATS, pfsp_weights  # noqa: E402


def main():
    ck = torch.load(V10 / "runs/full_4080_v10_rnnfold/latest.pt", map_location="cpu", weights_only=False)
    args = ck["args"]
    get = (lambda k: args[k]) if isinstance(args, dict) else (lambda k: getattr(args, k))
    stats = ck["pfsp"]
    base = [k for k in stats if not k.startswith("best:")]
    best = [k for k in stats if k.startswith("best:")]
    # The final best3 are the three best: ids with the most hands (in the pool since they entered).
    final_best = sorted(best, key=lambda k: -stats[k]["hands"])[:3]
    ids = base + final_best
    w = pfsp_weights(stats, ids, get("pfsp_floor"), get("pfsp_power"), get("pfsp_mbb_scale"))
    w = adjust_escalator_weights(ids, w, stats, get("escalator_floor"), get("escalator_cap"))
    tot = sum(w)
    share = {fid: wi / tot for fid, wi in zip(ids, w)}
    esc_share = sum(share[f] for f in ids if f in ESCALATOR_IDS)
    # pair_tables shuffles 6 learnable + 6 frozen slots into two tables, so a
    # learnable seat's 5 tablemates are 5 of the other 11 slots (5 learn, 6 frozen).
    others, frozen_left, mates = N_LEARN + N_FROZEN - 1, N_FROZEN, SEATS - 1
    pk = {k: math.comb(frozen_left, k) * math.comb(others - frozen_left, mates - k) / math.comb(others, mates)
          for k in range(0, mates + 1)}
    p_esc = sum(p * (1 - (1 - esc_share) ** k) for k, p in pk.items())
    e_frozen = sum(k * p for k, p in pk.items())
    out = {
        "source": "train/poker-v10 b8fc33d7 poker/v10/runs/full_4080_v10_rnnfold/latest.pt",
        "args": {k: get(k) for k in ("pfsp_floor", "pfsp_power", "pfsp_mbb_scale", "escalator_floor", "escalator_cap")},
        "seats_per_table": SEATS,
        "tablemates_per_learnable_seat": mates,
        "expected_frozen_tablemates": round(e_frozen, 3),
        "expected_learnable_tablemates_self_play": round(mates - e_frozen, 3),
        "final_pool": {
            fid: {
                "weight": round(wi, 4),
                "frozen_seat_share": round(share[fid], 4),
                "hands_seen": stats[fid]["hands"],
                "learnable_mean_trainer_units": round(stats[fid]["sum_mbb"] / stats[fid]["hands"], 2),
                "learnable_mean_platform_mbb": round(100 * stats[fid]["sum_mbb"] / stats[fid]["hands"], 0),
                "learnable_loss_rate": round(stats[fid]["losses"] / stats[fid]["hands"], 3),
            }
            for fid, wi in zip(ids, w)
        },
        "escalator_frozen_seat_share": round(esc_share, 4),
        "p_learnable_seat_has_escalator_tablemate": round(p_esc, 4),
        "escalator_share_of_tablemates": round(e_frozen * esc_share / mates, 4),
        "self_play_share_of_tablemates": round((mates - e_frozen) / mates, 4),
        "best_ids_ever_entered": len(best),
        "final_best3_hands_each": [stats[k]["hands"] for k in final_best],
    }
    Path(sys.argv[1]).write_text(json.dumps(out, indent=1))
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
