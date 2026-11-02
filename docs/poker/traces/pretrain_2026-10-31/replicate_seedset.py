"""Independent-seed replicate of the 2026-10-31 offline duplicate re-score.

Same 25 candidates and the same panels (h1v7x5, mixed5) as
../review_2026-10-31/offline_rescore.py, but every deal seed is shifted, so
the decks, buttons and mixed5 opponent draws are new. Used to measure how
stable a panel ranking is before using it as the v11 selection metric.

    POKER_V10=/tmp/pv10/poker/v10 python3 replicate_seedset.py PART NPARTS DEALS SHIFT OUTDIR
    (run PART=0..NPARTS-1 in parallel; this trace used NPARTS=4 DEALS=3000 SHIFT=7777)
"""
import json
import sys
import time
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "review_2026-10-31"))
import offline_rescore as R  # noqa: E402
from actors import FrozenContinuousActor  # noqa: E402

part, nparts, n_deals, shift = (int(x) for x in sys.argv[1:5])
outdir = Path(sys.argv[5])
outdir.mkdir(parents=True, exist_ok=True)
out = outdir / f"rep_{part}.json"
pop = R.build_pop()
panels = {p: R.make_deals(p, n_deals, seed + shift) for p, seed in (("h1v7x5", 91020001), ("mixed5", 91020002))}
res = {}
for i, (name, spec) in enumerate(R.candidates()):
    if i % nparts != part:
        continue
    pop.put("frozen", "CAND", FrozenContinuousActor(R.load_cand(spec), name))
    row = {"deals": n_deals, "seed_shift": shift}
    t0 = time.time()
    for panel, deals in panels.items():
        ph, pd = R.run_panel(pop, deals)
        row[panel] = R.summarize(ph, pd)
        np.save(outdir / f"hands_{name}_{panel}.npy", ph)
    row["sec"] = time.time() - t0
    res[name] = row
    out.write_text(json.dumps(res, indent=1))
    print(name, round(row["h1v7x5"]["mbb"]), round(row["mixed5"]["mbb"]), f"{row['sec']:.0f}s", flush=True)
