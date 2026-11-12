#!/bin/bash
# Locked runner. One comparison. Exit code 1 from evaluate is a measurement
# when the place upper bound is not below 0. It is not a reason to resize.
set -uo pipefail
cd "$(dirname "$0")/../../../.."
mkdir -p /tmp/sc51-86m
PREREG=docs/tank/traces/sc51_2026-11-12/prereg.json
LOG=/tmp/sc51-86m/run.log
export PYTHONUNBUFFERED=1
echo "start $(date -u +%Y-%m-%dT%H:%M:%SZ)" >> "$LOG"
echo "begin sc45 $(date -u +%Y-%m-%dT%H:%M:%SZ)" >> "$LOG"
python3 -m tank.scripted.evaluate paired \
  --cand tank/scripted/candidates/sc51.js \
  --ref tank/scripted/candidates/sc45.js \
  --seeds 5400 --min-seeds 5400 \
  --seed-base 86000000 --workers 4 \
  --prereg "$PREREG" \
  --out /tmp/sc51-86m/paired_sc45.full.json \
  > /tmp/sc51-86m/paired_sc45.stdout.json
code=$?
echo "$code" > /tmp/sc51-86m/sc45.exit
echo "evaluate sc45 exit ${code} $(date -u +%Y-%m-%dT%H:%M:%SZ)" >> "$LOG"
python3 -m tank.scripted.sc51_score archive \
  --full /tmp/sc51-86m/paired_sc45.full.json \
  --dest docs/tank/traces/sc51_2026-11-12/paired/sc45 \
  --prereg "$PREREG" \
  --ref-sha 15409f8c0d5f07daa2069363491ca83290fe37278a1723b0b83ff5b8586428a9
arch=$?
echo "archive sc45 exit ${arch} $(date -u +%Y-%m-%dT%H:%M:%SZ)" >> "$LOG"
python3 -m tank.scripted.sc51_score ready \
  --primary docs/tank/traces/sc51_2026-11-12/paired/sc45 \
  --prereg "$PREREG" \
  --primary-sha 15409f8c0d5f07daa2069363491ca83290fe37278a1723b0b83ff5b8586428a9 \
  --budget docs/tank/traces/sc51_2026-11-12/budget.json \
  --kitband docs/tank/traces/sc51_2026-11-12/kitband.json \
  --out docs/tank/traces/sc51_2026-11-12/verdict.json
echo "ready exit $? $(date -u +%Y-%m-%dT%H:%M:%SZ)" >> "$LOG"
exit "$arch"
