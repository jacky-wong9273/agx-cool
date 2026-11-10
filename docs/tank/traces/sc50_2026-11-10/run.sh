#!/bin/bash
# Locked runner. One comparison. Exit code 1 from evaluate is a measurement
# when the place upper bound is not below 0. It is not a reason to resize.
set -uo pipefail
cd "$(dirname "$0")/../../../.."
mkdir -p /tmp/sc50-85m
PREREG=docs/tank/traces/sc50_2026-11-10/prereg.json
LOG=/tmp/sc50-85m/run.log
export PYTHONUNBUFFERED=1
echo "start $(date -u +%Y-%m-%dT%H:%M:%SZ)" >> "$LOG"
echo "begin sc1 $(date -u +%Y-%m-%dT%H:%M:%SZ)" >> "$LOG"
python3 -m tank.scripted.evaluate paired \
  --cand tank/scripted/candidates/sc50.js \
  --ref tank/scripted/candidates/sc1.js \
  --seeds 5400 --min-seeds 5400 \
  --seed-base 85000000 --workers 4 \
  --prereg "$PREREG" \
  --out /tmp/sc50-85m/paired_sc1.full.json \
  > /tmp/sc50-85m/paired_sc1.stdout.json
code=$?
echo "$code" > /tmp/sc50-85m/sc1.exit
echo "evaluate sc1 exit ${code} $(date -u +%Y-%m-%dT%H:%M:%SZ)" >> "$LOG"
python3 -m tank.scripted.sc50_score archive \
  --full /tmp/sc50-85m/paired_sc1.full.json \
  --dest docs/tank/traces/sc50_2026-11-10/paired/sc1 \
  --prereg "$PREREG" \
  --ref-sha ea180f6d482e90a1346285bf4a630a8d0fe6c829c3edc4c690f1fa00ab82f9bf
arch=$?
echo "archive sc1 exit ${arch} $(date -u +%Y-%m-%dT%H:%M:%SZ)" >> "$LOG"
python3 -m tank.scripted.sc50_score ready \
  --primary docs/tank/traces/sc50_2026-11-10/paired/sc1 \
  --prereg "$PREREG" \
  --primary-sha ea180f6d482e90a1346285bf4a630a8d0fe6c829c3edc4c690f1fa00ab82f9bf \
  --budget docs/tank/traces/sc50_2026-11-10/budget.json \
  --out docs/tank/traces/sc50_2026-11-10/verdict.json
echo "ready exit $? $(date -u +%Y-%m-%dT%H:%M:%SZ)" >> "$LOG"
exit "$arch"
