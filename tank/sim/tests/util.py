"""Helpers shared by the simulator tests."""

from __future__ import annotations

import json
import os
import re

from tank.sim.arena import Arena

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
DOC = os.path.join(ROOT, "docs", "tank", "official", "tank.en.md")


def doc_text() -> str:
    with open(DOC, encoding="utf-8") as f:
        return f.read()


def doc_json_blocks() -> list:
    return [json.loads(b) for b in re.findall(r"```json\n(.*?)```", doc_text(), flags=re.S)]


def blank(n: int = 17, border: str = "s") -> list[list[str]]:
    g = [["."] * n for _ in range(n)]
    for i in range(n):
        g[0][i] = g[n - 1][i] = g[i][0] = g[i][n - 1] = border
    return g


def rows(g: list[list[str]]) -> list[str]:
    return ["".join(r) for r in g]


class NoSupply:
    def star(self, arena, eligible):
        return None

    def crates(self, arena, kind):
        return None


def arena(g=None, *, n: int = 17, seed: int = 0, supply=None, forced: bool = True, **kw) -> Arena:
    """An arena on a hand-made field. With ``forced`` every seat is driven by ``tick(...)``."""
    a = Arena(seed, n, kw.pop("max_ticks", 1200), kw.pop("lives", 3), rows=rows(g if g is not None else blank(n)),
              supply=supply if supply is not None else NoSupply(), **kw)  # fmt: skip
    if forced:
        a.external = {0, 1, 2, 3}
        for t in a.tanks:
            t.skill = "shield"
    return a


def put(a: Arena, seat: int, x: int, y: int, hull: int | None = None, turret: int | None = None):
    t = a.tanks[seat]
    t.cx = t.tx = x
    t.cy = t.ty = y
    t.moving = False
    t.progress = 0
    if hull is not None:
        t.hull = hull
    if turret is not None:
        t.turret = turret
    return t


def park(a: Arena, *keep: int) -> None:
    """Move every seat not in ``keep`` into a far corner pocket, out of the way."""
    n = a.n
    pockets = [(1, 1), (n - 2, 1), (n - 2, n - 2), (1, n - 2)]
    for t in a.tanks:
        if t.seat not in keep:
            put(a, t.seat, *pockets[t.seat])


def tick(a: Arena, cmds: dict | None = None, n: int = 1) -> None:
    """Run ``n`` ticks; ``cmds`` (seat -> list of commands) is executed on the first of them."""
    for i in range(n):
        a.begin()
        a.finish({}, {s: (cmds or {}).get(s, []) if i == 0 else [] for s in a.external})


def C(type_: str, **kw) -> dict:
    return {"type": type_, **kw}


GO, FIRE, SKILL, BOMB, WAIT = C("go"), C("fire"), C("skill"), C("bomb"), C("wait")
LEFT, RIGHT = C("turn", side="left"), C("turn", side="right")


def aim(d: int) -> dict:
    return C("aim", dir=d)


def drive(a: Arena, script: dict, ticks: int) -> dict[int, list[int]]:
    """Play ``ticks`` ticks through the real queue. ``script[tick][seat]`` is the packet returned at
    that tick; a due seat without an entry returns ``{}``. Returns the ticks at which each seat was called."""
    calls: dict[int, list[int]] = {s: [] for s in range(4)}
    for _ in range(ticks):
        due = a.begin()
        packets = {}
        for s in due:
            calls[s].append(a.tick)
            packets[s] = script.get(a.tick, {}).get(s, {})
        missing = set(script.get(a.tick, {})) - set(due)
        if missing:
            raise AssertionError(f"tick {a.tick}: scripted seats {sorted(missing)} were not due")
        a.finish(packets)
    return calls


def events(a: Arena, type_: str | None = None, tick_: int | None = None) -> list[dict]:
    return [e for t, e in a.log if (type_ is None or e["type"] == type_) and (tick_ is None or t == tick_)]


def validate(schema: dict, value, root: dict | None = None, path: str = "$") -> list[str]:
    """The subset of JSON Schema 2020-12 that the two official schemas use."""
    root = root or schema
    if "$ref" in schema:
        node = root
        for part in schema["$ref"].lstrip("#/").split("/"):
            node = node[part]
        return validate(node, value, root, path)
    errs: list[str] = []
    if "oneOf" in schema:
        ok = sum(1 for s in schema["oneOf"] if not validate(s, value, root, path))
        if ok != 1:
            errs.append(f"{path}: matches {ok} of oneOf")
    ty = schema.get("type")
    if ty is not None:
        names = ty if isinstance(ty, list) else [ty]

        def is_type(name):
            if name == "object":
                return isinstance(value, dict)
            if name == "array":
                return isinstance(value, list)
            if name == "string":
                return isinstance(value, str)
            if name == "boolean":
                return isinstance(value, bool)
            if name == "null":
                return value is None
            if name == "integer":
                return isinstance(value, int) and not isinstance(value, bool)
            if name == "number":
                return isinstance(value, (int, float)) and not isinstance(value, bool)
            raise ValueError(name)

        if not any(is_type(nm) for nm in names):
            return errs + [f"{path}: {value!r} is not {ty}"]
    if "const" in schema and value != schema["const"]:
        errs.append(f"{path}: {value!r} != const {schema['const']!r}")
    if "enum" in schema and value not in schema["enum"]:
        errs.append(f"{path}: {value!r} not in enum")
    if isinstance(value, (int, float)) and not isinstance(value, bool):
        if "minimum" in schema and value < schema["minimum"]:
            errs.append(f"{path}: {value} < {schema['minimum']}")
        if "maximum" in schema and value > schema["maximum"]:
            errs.append(f"{path}: {value} > {schema['maximum']}")
    if isinstance(value, str) and "pattern" in schema and not re.search(schema["pattern"], value):
        errs.append(f"{path}: {value!r} does not match {schema['pattern']}")
    if isinstance(value, list):
        if "minItems" in schema and len(value) < schema["minItems"]:
            errs.append(f"{path}: fewer than {schema['minItems']} items")
        if "maxItems" in schema and len(value) > schema["maxItems"]:
            errs.append(f"{path}: more than {schema['maxItems']} items")
        prefix = schema.get("prefixItems", [])
        for i, v in enumerate(value):
            if i < len(prefix):
                errs += validate(prefix[i], v, root, f"{path}[{i}]")
            elif isinstance(schema.get("items"), dict):
                errs += validate(schema["items"], v, root, f"{path}[{i}]")
            elif schema.get("items") is False:
                errs.append(f"{path}[{i}]: extra item")
    if isinstance(value, dict):
        props = schema.get("properties", {})
        for k in schema.get("required", []):
            if k not in value:
                errs.append(f"{path}: missing {k}")
        for k, v in value.items():
            if k in props:
                errs += validate(props[k], v, root, f"{path}.{k}")
            elif schema.get("additionalProperties") is False:
                errs.append(f"{path}: unexpected {k}")
            elif isinstance(schema.get("additionalProperties"), dict):
                errs += validate(schema["additionalProperties"], v, root, f"{path}.{k}")
    return errs
