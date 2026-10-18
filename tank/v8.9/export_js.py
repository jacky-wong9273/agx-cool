"""Write an AGX drop-in act(o) with inline weights."""

from __future__ import annotations

import json
import math
import struct
from pathlib import Path

from tank.v8.model import DecisionNet, export_state

ROOT = Path(__file__).resolve().parent
RUNTIME = ROOT / "js_policy.js"


def to_float32(x: float) -> float:
    """Round a double to the nearest float32, ties to even, as Math.fround does."""
    return struct.unpack("<f", struct.pack("<f", x))[0]


def float32_decimal(v: float) -> str:
    """Shortest ``%g`` decimal whose double rounds back to the float32 ``v``.

    That is the JS read: parse to a double, then Math.fround. ``repr`` of
    the float32 as a double is exact and is the fallback. A non-finite
    value is written as JSON writes it (NaN, Infinity), which the runtime
    rejects at load.
    """
    if not math.isfinite(v):
        return json.dumps(v)
    for digits in range(1, 10):
        text = "%.*g" % (digits, v)
        if to_float32(float(text)) == v:
            return text
    return repr(v)


def float32_text(values) -> str:
    out = []
    for v in values:
        v = float(v)
        out.append(float32_decimal(to_float32(v) if math.isfinite(v) else v))
    return ",".join(out)


def weights_literal(weights: dict, compact: bool) -> str:
    if not compact:
        return json.dumps(weights)
    items = []
    for key, value in weights.items():
        if key.endswith("_shape") or not isinstance(value, list):
            body = json.dumps(value)
        else:
            body = "[" + float32_text(value) + "]"
        items.append(json.dumps(key) + ": " + body)
    return "{" + ", ".join(items) + "}"


def render_module(
    net: DecisionNet, loadout: str, fire_guard: bool = False, compact: bool = True, engine: str = "platform"
) -> str:
    """``engine`` is the simulator the net trained on; ``v8.2`` keeps the v8.3 encoding and move mask."""
    blobs = export_state(net)
    weights = {k: v for k, v in blobs.items() if k not in ("in_dim", "hidden")}
    loadout = (loadout or "shield")[:16]
    header = (
        "// tank v8 decision net — inline weights, no runtime fetch.\n"
        "// Non-finite hidden or logit, a broken layer shape, or a throw → {commands:[{type:'wait'}]}.\n"
        "// No rule-policy fallback. FIRE_GUARD masks fire that is a steel dud or can bounce back.\n"
        f"const LOADOUT = {json.dumps(loadout)};\n"
        f"const FIRE_GUARD = {'true' if fire_guard else 'false'};\n"
        f"const ENGINE = {json.dumps(engine)};\n"
        f"const WEIGHTS = {weights_literal(weights, compact)};\n"
    )
    return header + "\n" + RUNTIME.read_text()


def write_module(
    path: Path, net: DecisionNet, loadout: str, fire_guard: bool = False, compact: bool = True, engine: str = "platform"
) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(render_module(net, loadout, fire_guard=fire_guard, compact=compact, engine=engine))
