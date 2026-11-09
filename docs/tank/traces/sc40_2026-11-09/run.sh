#!/bin/bash
# Locked runner. Both comparisons always run. Exit code 1 from evaluate is a
# measurement, not a reason to skip the other comparison or to resize it.
set -uo pipefail
cd "$(dirname "$0")/../../../.."
mkdir -p /tmp/sc40-75m
PREREG=docs/tank/traces/sc40_2026-11-09/prereg.json
LOG=/tmp/sc40-75m/run.log
echo "start $(date -u +%Y-%m-%dT%H:%M:%SZ)" >> "$LOG"

run_one() {
  local ref="$1" name="$2" sha="$3"
  echo "begin ${name} $(date -u +%Y-%m-%dT%H:%M:%SZ)" >> "$LOG"
  python3 -m tank.scripted.evaluate paired \
    --cand tank/scripted/candidates/sc40.js \
    --ref "$ref" \
    --seeds 5400 --min-seeds 5400 \
    --seed-base 75000000 --workers 4 \
    --prereg "$PREREG" \
    --out "/tmp/sc40-75m/paired_${name}.full.json" \
    > "/tmp/sc40-75m/paired_${name}.stdout.json"
  local code=$?
  echo "$code" > "/tmp/sc40-75m/${name}.exit"
  echo "evaluate ${name} exit ${code} $(date -u +%Y-%m-%dT%H:%M:%SZ)" >> "$LOG"
  python3 -m tank.scripted.sc40_score archive \
    --full "/tmp/sc40-75m/paired_${name}.full.json" \
    --dest "docs/tank/traces/sc40_2026-11-09/paired/${name}" \
    --prereg "$PREREG" \
    --ref-sha "$sha"
  local arch=$?
  echo "archive ${name} exit ${arch} $(date -u +%Y-%m-%dT%H:%M:%SZ)" >> "$LOG"
  return "$arch"
}

run_one tank/scripted/candidates/sc1.js sc1 ea180f6d482e90a1346285bf4a630a8d0fe6c829c3edc4c690f1fa00ab82f9bf || echo "sc1_step_failed $?" >> "$LOG"
run_one tank/scripted/candidates/sc35.js sc35 1388f59bc67d266aab8b29d2035a4d1fb99443a371609e688efc6dfa829bdad5 || echo "sc35_step_failed $?" >> "$LOG"

python3 -m tank.scripted.sc40_score ready \
  --primary docs/tank/traces/sc40_2026-11-09/paired/sc1 \
  --secondary docs/tank/traces/sc40_2026-11-09/paired/sc35 \
  --prereg "$PREREG" \
  --primary-sha ea180f6d482e90a1346285bf4a630a8d0fe6c829c3edc4c690f1fa00ab82f9bf \
  --secondary-sha 1388f59bc67d266aab8b29d2035a4d1fb99443a371609e688efc6dfa829bdad5 \
  --budget docs/tank/traces/sc40_2026-11-09/budget.json \
  --out docs/tank/traces/sc40_2026-11-09/verdict.json
echo "ready exit $? $(date -u +%Y-%m-%dT%H:%M:%SZ)" >> "$LOG"
