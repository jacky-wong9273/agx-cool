# cash24_best_fast.js — faster-decoder re-export of s011 / best.pt

Written 2026-12-02 18:48–18:50 HKT (Asia/Hong_Kong) on the box.
No tip, merge, push, agx.cool post, or write to poker/runscript.js.

## Path used

Official checkpoint re-export, not a runtime splice.

- Exporter: exact SHA `1bfb3de1d4db994dff1c3479e172bc5d74d8e4e7` (PR https://github.com/jacky-wong9273/agx-cool/pull/247).
  `poker/train/export_js.py` git blob `1172ea6b9b5f531faa83cf989292c48584278237`
  `poker/train/export_runtime.js` git blob `a795f4f1cf2e38232f29863eb784a193aabd206c`
  Sparse source tree: `/workspace/poker-cash24-export-inspect/exporter-1bfb3de1` (poker/train, poker/sim, poker/__init__.py, and read-only `tank/scripted/engine/constants.py`). Every file's `git hash-object` matched the 1bfb3de1 tree. `poker/runscript.js` was not downloaded and was not written.
- Checkpoint: `best.pt` copied once from IT-191 (`307ba2e4-2fcc-4bbd-bd5a-b73ce7a19957`)
  `C:\Users\jackywong\Projects\~\poker-caiduo-v2\runs\cash24\best.pt`
  (config.json from the same folder was also copied). File size 10,218,900 bytes.
  After load: updates 1097, version 1097, hands 18,635,077, decisions 145,647,981,
  elapsed 11.0006 h, best_eval name s011, score 4989.3027055281655,
  weights sha256 `729309bd0fb4c2feea8a4e005199b148b65cf128c583610045b8f463d07c0a0f`,
  2,548,186 parameters, preset full24h. Matches the stated s011 provenance.
  (The .pt file sha256 is `c0fe3f0faeae86f282f8a5a7c9519592128b00475171b7df0186dbe35b40e460`; that is the whole checkpoint file, not the weights digest the exporter reports.)
- Command (exit 0), 18:48:06–18:48:20 HKT Asia/Hong_Kong, from the 1bfb3de1 tree root, Python 3.13.5 + torch 2.15.0+cpu, Node v24.22.1:

  `python -m poker.train.export_js --ckpt /workspace/poker-cash24-export-inspect/best.pt --out /workspace/poker-cash24-export-inspect/cash24_best_fast.js --report /workspace/poker-cash24-export-inspect/cash24_best_fast_report.json`

  No `--force`. `--out` was not named runscript.js.

## New JS file

- Path: `/workspace/poker-cash24-export-inspect/cash24_best_fast.js`
- SHA256: `c25b7c72f733932db5779bf19898e954b338ebe7bf1e0563f8e0589c89e1c8da`
- Bytes: 3,635,222 (3550.0 KiB of the 4096 KiB AGX source cap)
- Weights: int8; policy: sample
- Contains the 1bfb3de1 loader (`CN_B64P` pair decoder and 256-value int8 LUT). Does not contain the old `const CN_B64 =` table.
- This SHA256 is not the rejected file `730b85861181ceed6ea05fc2d33e1f6fbc133e0c73c956ac8a7bfbb2e7e83750` (3,633,257 bytes), which remains unchanged at `cash24_best.js` (mtime still 17:40:13 HKT).

## Numeric check

PASS (1000 poker.sim views, 12 with > 32 actions). failures: [].

- float16 inputs: 0 mismatches
- vs PyTorch float64: legal-logit max rel 1.70e-14, prob max abs 4.11e-15 (tol 1e-09)
- vs PyTorch float32: legal-logit max abs 6.44e-06 (rel 3.39e-06, tol 0.0001), prob max abs 1.24e-06 (tol 0.0001)
- greedy mismatches 0 (near ties 0), sampled mismatches 0 (near boundary 0), decode mismatches 0, illegal 0
- Node JS act mean 3.76 ms, worst 14.69 ms, load 56 ms (Node is not admission)
- int8 drift vs float32 checkpoint: logit max abs 0.229, prob max abs 0.0431, TV mean 0.00178 max 0.0431, greedy agreement 1.0000

Full report: `cash24_best_fast_report.json`. Exporter stdout: `cash24_best_fast_stdout.log`.

## QuickJS timing (required; new file)

Interpreter: pip `quickjs==1.19.4` (the package build sets `CONFIG_VERSION="2021-03-27"`). This is the local stand-in used in `poker.train.test_export.QuickJSInitTest`, not rsi-quickjs-2 itself. No standalone `qjs` binary was used.

Method: `time.process_time()` around `ctx.eval(full script)` (same as `_eval` in test_export.py), memory limit 128 MiB, then one `act(view)` on a 6-max opening view (blinds posted, no actions yet, actor UTG, hole As Kd, legal fold/call/raise/allin). Factor `PLATFORM_QUICKJS_FACTOR = 3.2` from `tank/scripted/engine/constants.py` at 1bfb3de1 (read-only). Caps: 2 s init, 0.2 s per action.

Primary measurements on this box (Intel Xeon, 8 cores), recorded in `cash24_best_fast_timing.log`:

| run | init process | init × 3.2 | vs 2 s cap | act process | act × 3.2 | vs 0.2 s cap | action |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 0.738661 s (738.66 ms) | 2.363716 s | OVER | 0.163251 s (163.25 ms) | 0.522403 s (522.40 ms) | OVER | call |
| 2 | 0.711112 s (711.11 ms) | 2.275559 s | OVER | 0.164221 s (164.22 ms) | 0.525507 s (525.51 ms) | OVER | call |
| 3 | 0.722015 s (722.02 ms) | 2.310448 s | OVER | 0.163974 s (163.97 ms) | 0.524717 s (524.72 ms) | OVER | raise to 725 |

`typeof act` was `function`, `CN_W` was non-null, `CN_ERR` was null, and `act` did not throw, on every run. Policy is sample, so the third-run raise is not a contradiction.

Export was not blocked on act time. The 3.2× projection of init on this box is also over the 2 s cap.

Caveat (same-box comparison only, not a substitute for the numbers above): on this same interpreter the rejected file initialized in 1.218–1.281 s (×3.2 = 3.90–4.10 s) and one act took 0.161–0.163 s. The new file’s init is faster than that rejected file here; act is unchanged. This box is slower than the host that previously reported ~0.63 s (old) / ~0.41 s (faster loader) init and ~75 ms act — old init here is about 2× those figures, and act similarly. Applying 3.2× to this box’s raw times therefore overstates platform time relative to that earlier calibration host. No rescaled admission number is claimed. These times were not measured on agx.cool.

## runscript.js

Not touched. No `runscript.js` was written or overwritten on the box or on IT-191. IT-191 was used only to copy `best.pt` and `config.json` onto the box.

## Not done

No tip, no merge of PR #247, no push, no agx.cool post. The file is left here for Expert to hand to PA if a retip is still wanted after the timing above.
