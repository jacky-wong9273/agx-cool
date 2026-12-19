# Local archive 2026-12-19 (HKT)

Missing AGX Cool and tool-compression content that was on the cloud PC but not reachable from GitHub remote branches. Packed after Jacky asked to save then remove local copies.

## Contents
See exclude-report.json for counts. AGX Cool is ~34.8 GB raw across 24 parts; tool-compression is ~1.6 GB raw across 2 parts. Compressed total about 1.8 GB.

Deduped by sha256; aliases recorded in manifest.jsonl.
Excluded: .git, venvs/flight-env, node_modules, caches, __pycache__, secrets.
One excluded example env file left local only: tool-compression-flash bfcl_eval/.env.example

## Verify
Download all parts plus SHA256SUMS and manifest.jsonl, then run sha256sum -c SHA256SUMS.
Extract and compare file sha256 values from manifest.jsonl rows with pack true.

## Not in these tarballs
- Content already on origin remote-tracking branches
- Identical duplicates (alias_of in manifest)
- Regenerable envs and caches
