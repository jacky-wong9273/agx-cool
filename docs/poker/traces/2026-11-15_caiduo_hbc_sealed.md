# Why the 財多身子弱 training files are in git

**No fit was started. No GPU job was started. Nothing was tipped.** This note vendors the sealed public projections for paradigm `caiduo-hbc-line-v1`. The protocol is still `2026-11-14_caiduo_hbc_line.json`. The trainer is still the one on PR [#219](https://github.com/jacky-wong9273/agx-cool/pull/219) at `552cde29c63af3dba95a82d36ad171cddba4be6a`. The split, labels, gates, seed, optimizer, and fit hyperparameters are unchanged.

## Why

Jacky asked for the traces the first fit needs to live in git, on their own branch, so a Slurm job does not fetch them with `agx_cool_api_key`.

`poker/caiduo_hbc/train.sbatch` on that trainer exits when `agx_cool_api_key` is unset. It then downloads the 54 account-key `training.jsonl` files and refuses to continue when a sha256 does not match the sealed manifest. An unauthenticated GET of `training.jsonl` is HTTP 404. Checked on this machine: job `0dd86d72-7d61-4793-b4af-89f0db93b561` seat 2 returned 404 with no account key. A missing key is an environment problem, not a training error. The sha256 values were already sealed on 2026-11-14. The bytes that match those hashes are the corpus. A file that does not match is a different corpus and is not stored here.

The original four are not a second download. They are the four holdout jobs flagged `in_original_holdout4` in the same 54. G3 scores them from those files.

## What

The files are `poker/caiduo_hbc/data/{job_id}_seat{seat}.jsonl`. The machine-readable list, with sha256 and byte size, is `2026-11-15_caiduo_hbc_sealed.json`.

| Split | Jobs | Decisions |
| --- | ---: | ---: |
| Train | 29 | 13658 |
| Inner | 8 | 3877 |
| Holdout | 17 | 7838 |
| Original four, inside that holdout | 4 | 1813 |

54 files, 44490632 bytes. Each sha256 equals the `sha256` on that job in the protocol. The protocol file's own sha256 is `1c22184fadb49eedf06930a9300d7e2a03d026ea49da6e80cac4260094eb8f70`.

| Original four job | Seat | Decisions |
| --- | ---: | ---: |
| `030bee54-25ce-4eaa-82e6-2d1215bccef6` | 4 | 452 |
| `437cfc0a-a1df-48f6-9cac-da5224ce5c9e` | 4 | 478 |
| `63b30272-66da-46fd-986d-25d28f335a97` | 5 | 433 |
| `8008d0e0-739a-4ccd-8225-674d768bdad5` | 0 | 450 |

Those four row counts are the protocol's `rows` fields. 452 + 478 + 433 + 450 = 1813.

G0 on this checkout, with the account key unset and the data directory outside the git tree, passed before any gradient:

- 54 files, rows 13658 / 3877 / 7838, original four 1813
- holdout decisions parsed: 0
- `label_illegal`: 0
- `recent_flag`: false
- train and inner `recent`: 17100 dropped for keys outside the action-token set, 435 dropped at a rotation boundary. 17100 + 435 = 17535, so every discovery decision dropped `recent`
- the only `recent` key set was `board`, `hand`, `shown`, `winners`
- observation `rules` was `rsi-poker-4.0` on all 17535 discovery decisions
- `me.seat == me.player` on 2936 of those decisions

That is the same G0 the trainer note recorded when the files were kept outside git. This run read the copies in the tree.

`fetch` copies a sealed file into `$CAIDUO_DATA`, default `$HOME/caiduo-hbc/data`, when the sha256 and the byte size match. A data-directory file that already matches is kept. A data-directory file that does not match is replaced from the sealed tree. The copy stays outside the checkout because the job writes `fetch_log.json` and `replays/` beside it. A missing sealed file, or a sealed file whose sha256 does not match the manifest, exits with that path, the actual sha256 when the file exists, and the sealed sha256. The locked sbatch does not pass `--refresh`, so it does not contact the API and it does not read `agx_cool_api_key`. The value is not printed.

`fetch --refresh` is the only download. The operator passes the flag, and the key has to be set. A file that already matches is not downloaded. The download writes into the data directory. It does not rewrite the git tree. G0 still requires the sealed tree to match, so a bad hash in git still fails the job.

`train.sbatch` keeps the locked header: `#SBATCH -p batch --nodes=1 --gres=gpu:1 --cpus-per-task=4 --time=02:00:00 --mail-type=ALL`, then `. $HOME/anaconda3/etc/profile.d/conda.sh` and `conda activate base`. It sources `deps.sh` (numpy and a cu124 torch when the active interpreter needs them, then a re-check), copies the sealed files, runs G0, and fits. The fit still exits, without killing anything, if `nvidia-smi` shows `tank.v10`, `poker/v10/train`, or `poker.v10`. It still caps the process at 0.25 of the card. The gradient ceiling is still 30 minutes. Checkpoints stay at `$HOME/caiduo-hbc/runs/first-fit`.

Public `replay.json` for job `0dd86d72-7d61-4793-b4af-89f0db93b561` returned HTTP 200 with no account key. Replays are not part of this corpus. The fit still requests train and inner replays before the first gradient. If that public GET fails and the key is unset, the error is the public failure. Holdout replays stay unread until G3.

The job should still not share the 4080 with tank. Submit when the card is not already running tank:

```bash
cd ~/poker && git fetch origin cursor/caiduo-hbc-sealed-data-c8ad && git checkout cursor/caiduo-hbc-sealed-data-c8ad
cd ~/poker && mkdir -p runs/slurm && sbatch poker/caiduo_hbc/train.sbatch
```

No GPU job was started from this checkout. Nothing was tipped. This PR stays unmerged.
