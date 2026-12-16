"""Packet validation (official text section 7).

``parse_packet`` returns ``(commands, speech, loadout)`` or raises ``PacketFault``.
A fault discards the whole packet: the queue is empty, speech and the requested
loadout are dropped, and the seat's fault count rises. It is not a forfeit.
"""

from __future__ import annotations

from .rules import MAX_COMMANDS, SPEECH_CHARS

SIMPLE = ("go", "wait", "fire", "skill", "bomb")
ALLOWED_KEYS = ("commands", "speech", "loadout")


class PacketFault(ValueError):
    pass


def _is_int(v) -> bool:
    # The runtime wants an integer JSON token: 2, not 2.0, and not true.
    return isinstance(v, int) and not isinstance(v, bool)


def parse_command(c) -> dict:
    if not isinstance(c, dict):
        raise PacketFault("Invalid command")
    t = c.get("type")
    if t in SIMPLE:
        if len(c) != 1:
            raise PacketFault(f"Invalid {t}")
        return {"type": t}
    if t == "turn":
        if len(c) != 2 or c.get("side") not in ("left", "right"):
            raise PacketFault("Invalid turn")
        return {"type": "turn", "side": c["side"]}
    if t == "aim":
        d = c.get("dir")
        if len(c) != 2 or not _is_int(d) or not 0 <= d <= 7:
            raise PacketFault("Invalid aim")
        return {"type": "aim", "dir": d}
    raise PacketFault("Unknown command")


def parse_packet(packet, first: bool) -> tuple[list[dict], list[str], str | None]:
    if not isinstance(packet, dict):
        raise PacketFault("Packet is not an object")
    for k in packet:
        if k not in ALLOWED_KEYS:
            raise PacketFault(f"Unexpected key {k}")
    commands = packet.get("commands", [])
    if not isinstance(commands, list):
        raise PacketFault("commands is not an array")
    if len(commands) > MAX_COMMANDS:
        raise PacketFault("Too many commands")
    parsed = [parse_command(c) for c in commands]
    speech = packet.get("speech", [])
    if not isinstance(speech, list) or len(speech) > 1 or any(not isinstance(s, str) for s in speech):
        raise PacketFault("Invalid speech")
    speech = [s.strip()[:SPEECH_CHARS] for s in speech]
    loadout = None
    if "loadout" in packet:
        if not first:
            raise PacketFault("loadout after the first call")
        loadout = packet["loadout"]
        if loadout is not None and not isinstance(loadout, str):
            raise PacketFault("Invalid loadout")
        if isinstance(loadout, str):
            loadout = loadout[:16]
    return parsed, speech, loadout
