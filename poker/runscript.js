/* METHOD
H1 Probabilistic TAG — preflop only (dev experiment).
v1: deterministic TAG shell (mix next after metrics); rare flats deferred (fold);
3bet size = minRaiseTo floor; postflop check/fold/call only.
Suited connectors gate: rHi-rLo===1 && rLo>=2 (54s+).
Locks: always {type}, `to` only, `allin`, O(1), no cross-rotation memory.
Trace fields for clamp rate: street, pos, legal, canRaise, minRaiseTo, maxRaiseTo, ret.
Update docs/poker/MODEL.md + docs/poker/REPORT.md when this ships or when traces land.
END */

function rank(c){ return '23456789TJQKA'.indexOf(c[0]); }
function suited(a,b){ return a[1]===b[1]; }
function isPair(a,b){ return a[0]===b[0]; }

function handParts(cards){
  const [a,b] = cards.slice().sort((x,y)=> rank(y)-rank(x) || x[1].localeCompare(y[1]));
  return { a, b, pair: isPair(a,b), suited: suited(a,b) };
}

/** tight: 77+, ATs+, KQs, AQ+ */
function tightHit(h){
  if(h.pair) return rank(h.a) >= 5;
  const hi=h.a[0], lo=h.b[0];
  if(h.suited){
    if(hi==='A' && rank(h.b)>=8) return true;
    if(hi==='K' && lo==='Q') return true;
  } else {
    if(hi==='A' && (lo==='Q'||lo==='K')) return true;
  }
  return false;
}

/** wide: 22+, Axs, suited broadways, suited connectors 54+, AJ+/KQ */
function wideHit(h){
  if(h.pair) return true;
  const hi=h.a[0], lo=h.b[0], rHi=rank(h.a), rLo=rank(h.b);
  if(h.suited){
    if(hi==='A') return true;
    if(rHi>=8 && rLo>=8) return true;
    if(rHi-rLo===1 && rLo>=2) return true;
  } else {
    if(hi==='A' && (lo==='J'||lo==='Q'||lo==='K')) return true;
    if(hi==='K' && lo==='Q') return true;
  }
  return false;
}

function safeLegal(view){
  const L = view.legal || [];
  for(const t of ['check','fold','call','allin']) if(L.includes(t)) return { type: t };
  return { type: 'check' };
}

function canType(view, t){ return (view.legal||[]).includes(t); }

function clampTo(view, desired){
  const lo = view.minRaiseTo, hi = view.maxRaiseTo;
  if(lo==null || hi==null) return null;
  return Math.max(lo, Math.min(hi, desired|0));
}

function openTo(view){
  return clampTo(view, 300);
}

function isPremium(h){
  if(h.pair && rank(h.a)>=10) return true;
  return (!h.pair && h.a[0]==='A' && h.b[0]==='K');
}

function facingRaise(view){
  return (view.actions||[]).some(a => a.type==='raise' || a.type==='bet' || a.type==='allin');
}

function act(view){
  if(!(view.legal||[]).length) return safeLegal(view);

  if(view.street !== 'preflop'){
    if((view.toCall||0) > 0){
      if(canType(view,'fold')) return { type: 'fold' };
      if(canType(view,'call')) return { type: 'call' };
      return safeLegal(view);
    }
    if(canType(view,'check')) return { type: 'check' };
    return safeLegal(view);
  }

  const h = handParts(view.me.cards);
  const pos = view.me.position;
  const facing = facingRaise(view);
  const useWide = (pos==='CO' || pos==='BTN' || pos==='SB');

  if(facing){
    if(isPremium(h) && view.canRaise && (canType(view,'raise')||canType(view,'bet'))){
      const to = clampTo(view, view.minRaiseTo);
      if(to!=null) return { type: canType(view,'raise') ? 'raise' : 'bet', to };
    }
    if(isPremium(h) && canType(view,'call')) return { type: 'call' };
    if(canType(view,'fold')) return { type: 'fold' };
    return safeLegal(view);
  }

  if((view.toCall||0)===0 && canType(view,'check')) return { type: 'check' };

  const hit = useWide ? wideHit(h) : tightHit(h);
  if(hit && view.canRaise && canType(view,'raise')){
    const to = openTo(view);
    if(to!=null) return { type: 'raise', to };
  }
  if((view.toCall||0)>0 && canType(view,'fold')) return { type: 'fold' };
  if(canType(view,'check')) return { type: 'check' };
  return safeLegal(view);
}
