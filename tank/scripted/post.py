"""Post one built candidate to the tank competition on the TEST account. Dry run unless told otherwise.

    python3 -m tank.scripted.post controller_transfer                       # dry run: what would be sent
    TIP_GO=<first 12 hex of its sha256> python3 -m tank.scripted.post controller_transfer --post

Only Jacky runs ``--post``, and only after his tip-go for that file. Guards:

* TEST only. The key is ``agx_cool_test_api_key`` (or AGX_COOL_TEST_API_KEY).
  MAIN ships from ``main`` through ``scripts/submit.sh`` after
  ``tank/runscript.js`` is replaced there; this script never posts to MAIN
  and never reads or writes ``tank/runscript.js`` or ``tip.json``.
* The file must be in ``candidates/manifest.json`` with ``ok`` true, and its
  bytes must hash to the manifest's sha256.
* ``TIP_GO`` must equal the first 12 hex digits of that sha256, so a go is
  for one file.

The call is the one ``scripts/submit.sh`` makes (POST
/competitions/{id}/submissions with source and notes). A 202 is
``admission_checking``; this script then polls its ``status_url`` and, on
``passed``, sends the confirming POST of the same source, which returns the
version (docs/MAINLOG.md, v0 templates). ``submit.sh`` stops after the 202.
Every response is printed for the REPORT entry.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import sys
import time
import urllib.error
import urllib.request
import uuid

from tank.scripted.build import OUT

API = os.environ.get("AGX_API_BASE", "https://agx.cool/api/v1")
TANK_ID = "4e549814-238e-529f-a048-6dc71fadd109"
KEY_ENVS = ("agx_cool_test_api_key", "AGX_COOL_TEST_API_KEY")


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("name", help="candidate name in candidates/manifest.json")
    p.add_argument("--post", action="store_true", help="actually POST (needs TIP_GO); default is a dry run")
    args = p.parse_args(argv)
    manifest = json.loads((OUT / "manifest.json").read_text())
    row = manifest.get("candidates", {}).get(args.name)
    if not row:
        print(f"{args.name}: not in the manifest", file=sys.stderr)
        return 2
    path = OUT / f"{args.name}.js"
    text = path.read_text()
    digest = hashlib.sha256(text.encode("utf-8")).hexdigest()
    if digest != row["sha256"] or not row.get("ok"):
        print(f"{args.name}: sha256 {digest[:12]} vs manifest {row['sha256'][:12]}, ok={row.get('ok')}; rebuild first", file=sys.stderr)
        return 2
    notes = f"TEST {args.name} {digest[:12]} (tank/scripted)"
    print(json.dumps({"competition": TANK_ID, "account": "TEST", "file": str(path), "sha256": digest,
                      "bytes": len(text.encode('utf-8')), "notes": notes, "post": bool(args.post)}, indent=1))
    if not args.post:
        print("dry run: nothing sent")
        return 0
    if os.environ.get("TIP_GO") != digest[:12]:
        print(f"refusing: TIP_GO must be {digest[:12]} for this file", file=sys.stderr)
        return 3
    key = next((os.environ[k] for k in KEY_ENVS if os.environ.get(k)), None)
    if not key:
        print(f"refusing: no TEST key in {' or '.join(KEY_ENVS)}", file=sys.stderr)
        return 3
    body = json.dumps({"source": text, "notes": notes}).encode()
    code, doc = _call(key, "POST", f"{API}/competitions/{TANK_ID}/submissions", body)
    if code != 202:
        return 0 if code == 201 else 1
    status_url = doc.get("status_url") or ""
    if status_url.startswith("/"):
        status_url = API.split("/api/")[0] + status_url
    for _ in range(60):
        time.sleep(float(doc.get("retry_after") or 5))
        code, doc = _call(key, "GET", status_url)
        state = doc.get("status") or (doc.get("admission") or {}).get("status")
        if state == "passed":
            code, _ = _call(key, "POST", f"{API}/competitions/{TANK_ID}/submissions", body)
            return 0 if code == 201 else 1
        if state not in ("checking", "queued", "pending", None):
            return 1
    print("admission still checking after 60 polls; rerun the same command later to confirm", file=sys.stderr)
    return 1


def _call(key: str, method: str, url: str, body: bytes | None = None) -> tuple[int, dict]:
    req = urllib.request.Request(url, data=body, method=method, headers={
        "Authorization": f"Bearer {key}",
        "Content-Type": "application/json",
        "Accept": "application/json",
        **({"Idempotency-Key": str(uuid.uuid4())} if method == "POST" else {}),
    })
    try:
        with urllib.request.urlopen(req) as resp:
            code, rid, raw = resp.status, resp.headers.get("x-request-id"), resp.read().decode()
    except urllib.error.HTTPError as e:
        code, rid, raw = e.code, e.headers.get("x-request-id"), e.read().decode()
    print(method, url, code, rid, raw[:4000], flush=True)
    try:
        return code, json.loads(raw)
    except ValueError:
        return code, {}


if __name__ == "__main__":
    sys.exit(main())
