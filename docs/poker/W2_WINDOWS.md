# W2 on Windows

W2 (`poker/v11a/w2_ablate.py`) still needs Jacky's yes (`--approved-w2`). This note is the manual run command. It is not a tip. `poker/runscript.js` is not part of the run.

From the repo root, in Anaconda Prompt (cmd):

```
python poker\v11a\w2_ablate.py run --approved-w2 --deals 3000 --dev-seed 7700 --fresh-seed 15000 --workers 1 --out %USERPROFILE%\v11a_out\w2_manual
```

PowerShell, same arguments, with the out path expanded by the shell:

```
python poker\v11a\w2_ablate.py run --approved-w2 --deals 3000 --dev-seed 7700 --fresh-seed 15000 --workers 1 --out "$env:USERPROFILE\v11a_out\w2_manual"
```

Needs Python 3 with numpy, and node 18 or newer. v8, v9, and v10 opponents are exact JS bytes. The run writes `w2_log.json` and `w2_kept.json` under `--out`. It refuses an `--out` inside `poker/v11a/weights/`.

`--workers`: on Windows the pool is in-process (`_Serial.map`). Pass `--workers 1`. A larger value is recorded and does not start processes. `ProcessPoolExecutor` still spawns a child at `--workers 1`, which is the crash this avoids. On Linux `fork` and `forkserver`, `--workers N` still uses `ProcessPoolExecutor` (the sbatch file passes 4).

Development seed 7700 uses seeds 7700..14699 (7 panels × 1000). Fresh seed 15000 starts just after that span.

The stderr line `W2 pool: serial ...` is the Windows path. `W2 pool: process ...` is the Linux process pool.
