"""PyTorch float64 forward vs the JS runtime, and feature-encoder parity."""

from __future__ import annotations

import json
import subprocess
from pathlib import Path

import torch

from tank.v8.export_js import ROOT, render_module
from tank.v8.features import encode_obs, feature_dim
from tank.v8.model import DecisionNet, ParallelNet, SplitNet

_NODE = r"""
const fs = require("fs");
const vm = require("vm");
const src = fs.readFileSync(process.argv[1], "utf8");
const payload = JSON.parse(fs.readFileSync(process.argv[2], "utf8"));
const sandbox = { Math, Number, isFinite, console };
vm.createContext(sandbox);
vm.runInContext(src, sandbox);
const out = [];
for (const row of payload.rows) {
  if (row.kind === "feat") out.push(sandbox.encodeObs(row.obs));
  else if (row.kind === "forward") out.push(sandbox.forwardNet(row.x));
  else if (row.kind === "act") out.push(sandbox.act(row.obs));
  else if (row.kind === "commands") out.push(sandbox.commandsFromHeads(row.obs, row.move, row.aim, row.fire, row.util));
  else if (row.kind === "guard") out.push(sandbox.guardedFire(row.obs, row.move, row.aim, sandbox.legalMasks(row.obs).fire));
  else if (row.kind === "masks") out.push(sandbox.legalMasks(row.obs));
  else if (row.kind === "step") out.push(sandbox.shellStep(row.rows, row.x, row.y, row.d, row.b));
}
process.stdout.write(JSON.stringify(out));
"""


def run_js(module_src: str, rows: list, tmp: Path) -> list:
    tmp.mkdir(parents=True, exist_ok=True)
    mod = tmp / "mod.js"
    req = tmp / "req.json"
    mod.write_text(module_src)
    req.write_text(json.dumps({"rows": rows}))
    proc = subprocess.run(
        ["node", "-e", _NODE, str(mod), str(req)],
        check=False,
        capture_output=True,
        text=True,
    )
    if proc.returncode != 0:
        raise RuntimeError(proc.stderr[-2000:] or proc.stdout[-2000:])
    return json.loads(proc.stdout)


def torch_forward(net: DecisionNet | SplitNet | ParallelNet, x: list[float]) -> dict[str, list[float]]:
    """Float64 module forward. Same weights as the JS file (promoted exactly).

    A v8.9 net is probed with the skill ready, which is what ``forwardNet``
    does when the caller passes only the 348-vector. A v8.11 net is probed
    the same way: ability trunk runs, ability-on is 0.
    """
    if isinstance(net, ParallelNet):
        net64 = ParallelNet(net.in_dim).double()
        state = {k: v.detach().double() for k, v in net.state_dict().items()}
        net64.load_state_dict(state)
        net64.eval()
        with torch.no_grad():
            out = net64(torch.tensor(x, dtype=torch.float64).unsqueeze(0))
        listed = {k: out[k].squeeze(0).tolist() for k in ("move", "aim", "fire", "bomb", "cast", "loadout")}
        for key in ("value_move", "value_shoot", "value_ability", "ability_on"):
            listed[key] = float(out[key].reshape(-1)[0])
        return listed
    if isinstance(net, SplitNet):
        net64 = SplitNet(net.in_dim).double()
        state = {k: v.detach().double() for k, v in net.state_dict().items()}
        net64.load_state_dict(state)
        net64.eval()
        with torch.no_grad():
            out = net64(torch.tensor(x, dtype=torch.float64).unsqueeze(0))
        listed = {k: out[k].squeeze(0).tolist() for k in ("move", "aim", "fire", "bomb", "cast", "loadout")}
        for key in ("value_move", "value_shoot", "value_ability", "gate", "raw_logit"):
            listed[key] = float(out[key].reshape(-1)[0])
        return listed
    net64 = DecisionNet(net.in_dim, net.hidden).double()
    state = {k: v.detach().double() for k, v in net.state_dict().items()}
    net64.load_state_dict(state)
    net64.eval()
    with torch.no_grad():
        out = net64(torch.tensor(x, dtype=torch.float64).unsqueeze(0))
    return {k: out[k].squeeze(0).tolist() for k in ("move", "aim", "fire", "util", "loadout")} | {
        "value": float(out["value"].reshape(-1)[0])
    }


def max_abs(a, b) -> float:
    if isinstance(a, dict):
        return max(max_abs(a[k], b[k]) for k in a)
    if isinstance(a, (int, float)):
        return abs(float(a) - float(b))
    return max(abs(float(x) - float(y)) for x, y in zip(a, b, strict=True))


def kit_view(obs: dict) -> dict:
    """``obs`` as ``act`` hands it to encodeObs: the cached map in ``map``, no private ``_`` keys."""
    out = {k: v for k, v in obs.items() if not k.startswith("_")}
    rows = obs.get("map") or obs.get("_map")
    if rows:
        out["map"] = rows
    return out


def check_features(obs_list: list[dict], tmp: Path) -> float:
    """JS encodeObs vs features.encode_obs. A tiny WEIGHTS stub is enough.

    Python reads the engine from each observation's ``_engine``, the JS from
    the module's ENGINE, so each engine's observations run in its own module.
    """
    stub = DecisionNet(feature_dim(), 4)
    worst = 0.0
    engines = sorted({obs.get("_engine", "platform") for obs in obs_list})
    for engine in engines:
        group = [obs for obs in obs_list if obs.get("_engine", "platform") == engine]
        src = render_module(stub, "shield", engine=engine)
        got = run_js(src, [{"kind": "feat", "obs": kit_view(obs)} for obs in group], tmp / engine)
        for obs, js in zip(group, got, strict=True):
            py = encode_obs(obs)
            if len(py) != len(js):
                raise AssertionError(f"feature length py {len(py)} js {len(js)}")
            worst = max(worst, max_abs(py, js))
    return worst


def check_forward(net: DecisionNet | SplitNet | ParallelNet, vectors: list[list[float]], tmp: Path, loadout: str = "shield") -> float:
    src = render_module(net, loadout)
    rows = [{"kind": "forward", "x": vec} for vec in vectors]
    got = run_js(src, rows, tmp)
    worst = 0.0
    if isinstance(net, ParallelNet):
        keys = (
            "move",
            "aim",
            "fire",
            "bomb",
            "cast",
            "loadout",
            "value_move",
            "value_shoot",
            "value_ability",
            "ability_on",
        )
    elif isinstance(net, SplitNet):
        keys = (
            "move",
            "aim",
            "fire",
            "bomb",
            "cast",
            "loadout",
            "value_move",
            "value_shoot",
            "value_ability",
            "gate",
            "raw_logit",
        )
    else:
        keys = ("move", "aim", "fire", "util", "loadout", "value")
    for vec, js in zip(vectors, got):
        py = torch_forward(net, vec)
        for k in keys:
            worst = max(worst, max_abs(py[k], js[k]))
    return worst
