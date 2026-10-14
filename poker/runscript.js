/* METHOD
Category: Temporary blindfold all-in test (not H1).
Approach: Shove all-in whenever allin is legal. Otherwise safeLegal: a clamped
max bet/raise when canRaise, else call only if already committed or pot odds
are trivial, else fold. Raise targets are total chips this street.
Data & training: Public observation only; no card reads, training, or hidden data.
Changes: Stateless. Measures deterministic opponents. Not probabilistic TAG.
END */

function clampTo(view, desired) {
  const legal = Array.isArray(view.legal) ? view.legal : [];
  const kind = legal.includes('raise') ? 'raise' : legal.includes('bet') ? 'bet' : null;
  if (!view.canRaise || !kind) return null;
  const minimum = Math.ceil(Number(view.minRaiseTo));
  const maximum = Math.floor(Number(view.maxRaiseTo));
  if (!Number.isFinite(minimum) || !Number.isFinite(maximum) || minimum > maximum) return null;
  const matched = (view.me && view.me.bet || 0) + (view.toCall || 0);
  if (maximum <= matched) return null;
  const target = Number.isFinite(desired) ? Math.floor(desired) : maximum;
  return {type: kind, to: Math.max(minimum, Math.min(maximum, target))};
}

function safeLegal(view) {
  const shove = clampTo(view, view.maxRaiseTo);
  if (shove) return shove;
  const legal = Array.isArray(view.legal) ? view.legal : [];
  if ((view.toCall || 0) === 0 && legal.includes('check')) return {type: 'check'};
  const pot = Math.max(1, (view.pot || 0) + (view.toCall || 0));
  const odds = (view.toCall || 0) / pot;
  const me = view.me || {};
  const committed = (me.bet || 0) > 0 || (me.invested || 0) > 0;
  const bb = (view.level && view.level.bb) || 100;
  const trivial = odds <= 0.15 || (view.toCall || 0) <= bb;
  if (legal.includes('call') && (committed || trivial)) return {type: 'call'};
  if (legal.includes('fold')) return {type: 'fold'};
  if (legal.includes('call')) return {type: 'call'};
  if (legal.includes('check')) return {type: 'check'};
  if (legal.includes('allin')) return {type: 'allin'};
  return {type: 'fold'};
}

function act(view) {
  if (view.legal && view.legal.includes('allin')) return {type: 'allin'};
  return safeLegal(view);
}
