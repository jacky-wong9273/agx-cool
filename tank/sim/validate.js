// Response shape check that mirrors the rsi-tank-3.1 "invalid data" rules.
'use strict';
const HULL = new Set(['go', 'turn', 'wait']);
const TURRET = new Set(['aim', 'fire', 'skill', 'bomb']);
const LOADOUTS = new Set(['shield', 'boost', 'cloak', 'repair', 'pierce']);

function validateResponse(out, first) {
  if (!out || typeof out !== 'object' || Array.isArray(out)) return 'not an object';
  for (const k of Object.keys(out)) {
    if (k !== 'commands' && k !== 'speech' && k !== 'loadout') return 'extra field ' + k;
  }
  if (!Array.isArray(out.commands)) return 'commands not array';
  if (out.commands.length > 16) return 'more than 16 commands';
  for (const c of out.commands) {
    if (!c || typeof c !== 'object') return 'command not object';
    if (!HULL.has(c.type) && !TURRET.has(c.type)) return 'unknown command ' + c.type;
    const keys = Object.keys(c).filter(k => k !== 'type');
    if (c.type === 'turn') {
      if (c.side !== 'left' && c.side !== 'right') return 'bad turn side';
      if (keys.length !== 1) return 'turn extra fields';
    } else if (c.type === 'aim') {
      if (!Number.isInteger(c.dir) || c.dir < 0 || c.dir > 7) return 'bad aim dir';
      if (keys.length !== 1) return 'aim extra fields';
    } else if (keys.length) return c.type + ' extra fields';
  }
  if (out.speech !== undefined) {
    if (!Array.isArray(out.speech) || out.speech.length > 1) return 'bad speech';
    if (out.speech.length && (typeof out.speech[0] !== 'string' || out.speech[0].length > 40)) return 'speech too long';
  }
  if (out.loadout !== undefined) {
    if (!first) return 'loadout after first call';
    if (!LOADOUTS.has(out.loadout)) return 'unknown loadout';
  }
  return null;
}

module.exports = {validateResponse, HULL, TURRET};
