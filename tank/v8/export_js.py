"""Write an AGX drop-in act(o) with inline weights."""

from __future__ import annotations

import json
from pathlib import Path

from tank.v8.model import DecisionNet, export_state

ROOT = Path(__file__).resolve().parent
RUNTIME = ROOT / "js_policy.js"


def render_module(net: DecisionNet, loadout: str) -> str:
    blobs = export_state(net)
    weights = {k: v for k, v in blobs.items() if k not in ("in_dim", "hidden")}
    loadout = (loadout or "shield")[:16]
    header = (
        "// tank v8 decision net — inline weights, no runtime fetch.\n"
        "// NaN or throw → {commands:[{type:'wait'}]}. No rule-policy fallback.\n"
        f"const LOADOUT = {json.dumps(loadout)};\n"
        f"const WEIGHTS = {json.dumps(weights)};\n"
    )
    return header + "\n" + RUNTIME.read_text()


def write_module(path: Path, net: DecisionNet, loadout: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(render_module(net, loadout))
