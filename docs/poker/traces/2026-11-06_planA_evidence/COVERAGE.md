# Poker Plan A evidence coverage

## Provenance
- Collector: Grok 4.7 xhigh cloud agent `bc-21f5e051-51b9-5bbd-9dbe-4f865735e783`
- Mounted store: `/cursor/stores/bc-21f5e051-51b9-5bbd-9dbe-4f865735e783`
- On the collector VM, artifacts lived under `/opt/cursor/artifacts/`. On this box they are the same trees under the store `artifacts/` mount. Manifest `original_source_path` uses the VM `/opt/...` path for provenance continuity.

## Included
- `trace-review-20261106` and `trace-review-20261106-1600` **main/poker** and **test/poker** training JSONLs, job indices, per_job
- Job lists (poker only), versions.json (deployed-version/source identity receipts), me_competitions snapshots, summaries, corrected_findings from both windows
- Supplement recoveries for poker (test_poker_*.jsonl + metas) and both replay cross-checks (`12a4ac10`, `cb15c2bc`)
- Findings reports (historical initial + 16:11 corrected). Later report corrects MAIN premium denominator 62→120. Packaged both; **not reanalysed**.

## Transforms
- Decision/training rows: bit-identical copies (unmodified)
- Only transform: the two replay JSON files (>25MB) stored as `.json.gz` (gzip -9 of exact original bytes; original sha256 in MANIFEST)

## Excluded
- All tank training/job/supplement files (see MANIFEST excluded_tank_files)
- No .env, keys, auth headers, or credential files were present in the store mount

## Gaps
See MANIFEST.json → coverage.gaps
