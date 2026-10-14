#!/usr/bin/env bash
# Post current runscripts to agx.cool for one or both competitions.
# Usage: AGX_COOL_API_KEY=... ./scripts/submit.sh [tank|poker|all]
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
API_BASE="${AGX_API_BASE:-https://agx.cool/api/v1}"
KEY="${AGX_COOL_API_KEY:?Set AGX_COOL_API_KEY}"
TARGET="${1:-all}"

# Header probe order is documented after first successful live auth.
auth_headers=(-H "Authorization: Bearer ${KEY}" -H "Content-Type: application/json" -H "Accept: application/json")

submit_one() {
  local name="$1" cid="$2" file="$3"
  local source notes idem
  source="$(cat "$file")"
  notes="ship $(git -C "$ROOT" rev-parse --short HEAD 2>/dev/null || echo unknown): ${name}"
  idem="$(uuidgen 2>/dev/null || python3 -c 'import uuid; print(uuid.uuid4())')"
  python3 - "$API_BASE" "$cid" "$notes" "$idem" "$file" <<'PY'
import json, os, sys, urllib.request
api, cid, notes, idem, path = sys.argv[1:6]
body = json.dumps({"source": open(path).read(), "notes": notes}).encode()
req = urllib.request.Request(
    f"{api}/competitions/{cid}/submissions",
    data=body,
    method="POST",
    headers={
        "Authorization": f"Bearer {os.environ['AGX_COOL_API_KEY']}",
        "Content-Type": "application/json",
        "Accept": "application/json",
        "Idempotency-Key": idem,
    },
)
try:
    with urllib.request.urlopen(req) as resp:
        print(resp.status, resp.read().decode()[:2000])
except urllib.error.HTTPError as e:
    print(e.code, e.read().decode()[:2000], file=sys.stderr)
    raise
PY
}

TANK_ID="4e549814-238e-529f-a048-6dc71fadd109"
POKER_ID="b70f410e-2e0b-5136-8883-2e81f340cb7e"

case "$TARGET" in
  tank) submit_one tank "$TANK_ID" "$ROOT/tank/runscript.js" ;;
  poker) submit_one poker "$POKER_ID" "$ROOT/poker/runscript.js" ;;
  all)
    submit_one tank "$TANK_ID" "$ROOT/tank/runscript.js"
    submit_one poker "$POKER_ID" "$ROOT/poker/runscript.js"
    ;;
  *) echo "usage: $0 [tank|poker|all]" >&2; exit 2 ;;
esac
