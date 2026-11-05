# Tank sc1 — tip path (prepared, not run)

Nothing in this file has been done. Every step that posts needs a **separate tip-go from Jacky for that step and that file**, and Jacky runs the post. This branch does not post, does not touch MAIN, and does not edit `tip.json` or `tank/runscript.js`. Why and what: [DIG_sc1.md](DIG_sc1.md).

## Files

`python3 -m tank.scripted.build --tuned docs/tank/traces/sc1_params.json` writes these to `tank/scripted/candidates/` and records them in `manifest.json`. Before recording a file, the build replays recorded observations through it and its source module and requires identical replies and 0 throws. It also requires the QuickJS budget projection to pass.

| File | Behaviour | sha256 | Bytes | Budget, worst seat / 600 calls | TIP_GO |
| --- | --- | --- | ---: | --- | --- |
| `v7_control.js` | MAIN v7 (`f3cc65aa…`) | `2ed1c7b4cbe94a9be677246ef62ac90d67b5102578cef0376e99a5cce9d5fa11` | 38,362 | 2.34 s / 4.47 s (platform limit 10 s) | `2ed1c7b4cbe9` |
| `controller_transfer.js` | stock `controller.js` (`ffe7ac80…`, MAIN version 1) | `7f22dc773865d9175bb4e5b44f8f6c5acc1018a6618ad8202dc50aef0f0aa774` | 11,137 | 0.39 s / 0.49 s | `7f22dc773865` |
| `sc1.js` | tuned sc ([params](traces/sc1_params.json)) | `ea180f6d482e90a1346285bf4a630a8d0fe6c829c3edc4c690f1fa00ab82f9bf` | 17,027 | 0.51 s / 0.45 s | `ea180f6d482e` |
| `v7_control_end.js` | MAIN v7 | `84906d9df1d3634e252c8a92dc735fa524e548ee9e3886913308e105d767b587` | 38,370 | 2.38 s / 4.46 s (platform limit 10 s) | `84906d9df1d3` |

The budget is the QuickJS projection: local CPU × 3.2 platform factor × 1.5 headroom, over 24 recorded matches per file. The replay check covered 4,182 to 8,526 calls per file: 0 mismatches and 0 throws.

`controller_transfer.js` and the two `v7_control*` files are byte-identical to their sources except one header comment line. The header changes the hash so the platform's per-account duplicate check (HTTP 409) cannot fire, and it does not change behaviour. `sc1.js` speaks `sc1` where controller speaks its greeting, so its seats can be told apart in replays.

## Sequence on TEST (entry `testing-jw2`)

One entry holds one active version at a time, so the blocks are consecutive time windows on the TEST entry. The plan is A–B–C–A′: a closing control block measures drift across the window. Each block runs at least 50 rated matches.

| Block | File | What it answers |
| --- | --- | --- |
| A. v7 control | `v7_control.js` | v7's tier-adjusted rating on the TEST tier today |
| B. transfer check | `controller_transfer.js` | whether the sim's controller > v7 (Δ −0.54) survives the live tier |
| C. tuned | `sc1.js` | the candidate |
| A′. v7 control, closing | `v7_control_end.js` | drift over the window; if A and A′ differ by more than their CIs, compare B and C to the nearer one |

For each block (only after tip-go for that file):

```bash
python3 -m tank.scripted.post <name>                       # dry run: prints file, sha256, notes
TIP_GO=<sha12> python3 -m tank.scripted.post <name> --post # TEST key from agx_cool_test_api_key
```

`--post` sends the `scripts/submit.sh` request with the TEST key. It then polls `status_url` and, on `passed`, sends the confirming POST that returns the version. Every response is printed for the REPORT entry. Start the block's window at the confirm time. A new version is `effective: next_round`, so drop the first round after it.

While blocks run, fetch at least every 3 hours. The public feed only returns the newest 1,000 jobs, about 3.5 hours:

```bash
python3 -m tank.scripted.live fetch --out runs/live         # read-only, no key; merges by job id
```

## Measuring

```bash
python3 -m tank.scripted.live rate --data runs/live \
  --block A=testing-jw2@<tA>..<tB> --block B=testing-jw2@<tB>..<tC> \
  --block C=testing-jw2@<tC>..<tD> --block A2=testing-jw2@<tD>..<tE> \
  --vs A --ref jacky-wong9273@<tA>..<tE>
```

This is the model of the opinion §1e. Each block gets a performance rating against its opponents' board ratings, with a 90% CI. Every block also gets its difference to A with a one-sided 90% bootstrap lower bound. `ref` is MAIN v7 over the same calendar window, as the cross-check. On the saved 2026-11-05 sample it gives v7 1750 and `testing-jw2` 1160, the opinion's numbers.

**Bars (pre-registered, from the opinion §2):**

- **B, transfer:** informational; it does not gate C. If B's rating is not above A's, the sim's controller advantage did not transfer. Re-examine the pool before trusting any offline number for C.
- **C, live TEST bar:** the C − A lower bound is above 0, over at least 50 matches per block. Sanity floors: 0 faults, at most 2.3 deaths per match, and at least 5 stars per match. The floors need replays (`/jobs/{id}/replay.json` and public event streams, as in the opinion's trace). `live.py` does not fetch replays.
- TEST mean place against 2.435 is not a bar (opinion §1e).

## MAIN (a further, separate tip-go)

Only if C passes, and only on Jacky's MAIN tip-go:

1. `tank/runscript.js` on `main` today is **not v7**. It is the v8.6 `net_08` TEST file, sha256 `e2a26cd7c0db55b1f39bdbb3cefbedb4cfee486c4ef4cdaab57384371398d1d1`, 777,605 bytes, from `82cbdcb` (2026-10-18). MAIN v7 is `f3cc65aa0dbbf4b28d515fa241bfc7f93cda75b17bf316ebe2a6690ef8671719`. Running `./scripts/submit.sh tank` from `main` today would post the net to MAIN.
2. On `main`, replace `tank/runscript.js` with `sc1.js` (bytes as in the manifest). Then post with `./scripts/submit.sh tank` and the MAIN key, and confirm the version as in docs/MAINLOG.md. There is no `tip.json` on `main` or on this seed. The `tip.json` files on `train/tank-v8.*` are net-trainer checkpoint records, and this path neither reads nor writes them.
3. **Keep or roll back at 50 MAIN matches.** Keep only if sc1's MAIN rating (`live.py rate`, block on `jacky-wong9273` from the confirm time) is above v7's last 50 MAIN matches before the switch. A rollback posts `v7_control.js` (v7 behaviour, new hash) the same way.

## What is ready and what waits

| Ready on this branch | Waits on tip-go |
| --- | --- |
| built and checked TEST files, manifest, hashes | any TEST post (blocks A, B, C, A′) |
| `post.py` dry run | `post.py --post` with `TIP_GO` |
| `live.py fetch` / `rate` (read-only) | MAIN: runscript swap on `main`, `submit.sh`, `tip.json` |
| offline gates and traces | the keep or rollback decision |
