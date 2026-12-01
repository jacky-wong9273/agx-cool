# Why this directory is the train set

The fine-tune reads the live official MAIN version-12 matches from 08:00 HKT 30 Nov 2026 through 08:00 HKT 1 Dec 2026. Version 12 is code hash `0330b22161427ef1d45c969bbbcf5ad5f907e024c00edeaac031acf4eea63cbe`. The version changed inside the window: the last version-11 job is `2026-11-30T11:20:08+08:00`, and the first version-12 job is `2026-11-30T11:25:18+08:00`.

Version 11 is hash `f597fd34ab5c361be54e17ff405deb2eb003d89cc36c535aea1a6f7a5b870c9a`: 41 matches and 19,667 rows. Those files are under `excluded/v11/` and `included_in_corpus` is false. The loader skips that directory.

The 231 version-12 matches, 109,650 rows, places 50 / 64 / 66 / 51, all passed admission: loadout boost, no seat fault, no row fault, steps in order. That is the train set. The 30 Nov one-shot is a subset of these version-12 matches and is not the sbatch default.
