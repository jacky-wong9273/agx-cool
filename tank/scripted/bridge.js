// Node host for the scripted pool: one JSON request per stdin line, one JSON reply per stdout line.
// Same protocol as tank/v8/frozen/bridge.js (load / reset / act / close), plus:
//   load {slot, file, params?}  params, when given, is visible to the module as globalThis.__SC_PARAMS
//   reset {slot, seed?}         seed, when given, makes the module's Math.random a seeded mulberry32
//   act replies carry err: true when act() threw; the caller substitutes the fallback wait.
// Each reset runs the cached script in a fresh context, so module-level state never crosses matches.
// rusher, sniper and ambusher call Math.random; a seed per (match, seat) makes their matches
// reproducible and gives paired tables common random numbers. Deterministic modules are unaffected.
const fs = require("fs");
const vm = require("vm");
const readline = require("readline");

const scripts = {};
const slots = {};

// Soft measures only. SC_APPROACH_COUNT=0 loads the file bytes unchanged.
// The approach counter runs after goFor has already queued the step, on the same true branch, then returns.
// The bank counter records the seat's cell at onIdle entry. It does not queue a command.
// Stars >= 2 and stars >= 3 are separate tallies. The close counts are Euclidean dist <= 4
// from floor(center). SC_BANK_COUNT=0 keeps the approach counter and skips the bank counter.
// The star-reach counter is also a soft measure. SC_STAR_COUNT=0 keeps the other counters and skips it.
// postDeathIdle increments once at onIdle entry when deaths >= 1.
// longStarTakes increments on the same true branch that steps the star, when deaths >= 1 and
// the route length is in (27, 36]. The increment sits before the same step and the same return.
// The early-window counter is also a soft measure. SC_EARLY_COUNT=0 keeps the other counters and skips it.
// earlyWindowReturns counts shootIfLined truthy returns on an unshielded call whose tick is in (21, 36].
// The increment sits after aim/fire have already been queued, then the same return runs.
// earlyWindowSuppressed counts the same unshielded window when noTrade is true and a dry read of the
// lined-shot predicate would have selected a target. The dry read does not aim and does not fire.
// earlyWindowMismatch counts a disagreement between that dry read and the shootIfLined return.
// The banked-floor counter is also a soft measure. It counts shootIfLined truthy returns where
// the seat has stars >= 2 and hp >= 2, and the taken shot's hit chance passes 0.40 × FIRE_FLOOR[ammo]
// but would fail 0.581 × FIRE_FLOOR[ammo]. Ammo is snapshotted before the call. The increment sits
// after aim and fire are already queued, then the same return runs.
// bankedShootReturns counts every shootIfLined truthy return on a call with stars >= 2 and hp >= 2.
// The increment sits in that same block, after aim and fire are already queued, then the same return runs.
// The low-retreat counter is also a soft measure. SC_RETREAT_COUNT=0 keeps the other counters and skips it.
// lowRetreatEntries increments when the existing lowRetreatHp gate is true, before any command in that block.
// lowRetreatKit increments after takeKit has queued its step and before the same return.
// lowRetreatAim increments after aimOrWait has queued aim or wait and before the same return.
// lowRetreatFlee increments after goFor has queued the step to a safe cell and before the same return.
// lowRetreatFall increments when the gate is true and none of those three returns run. It queues nothing.
// The shielded-line counter is also a soft measure. SC_SHIELD_COUNT=0 keeps the other counters and skips it.
// It is a dry read. It does not aim and it does not fire.
// shieldLinedSkipped counts shielded rivals inside fireRange with a clear shot that passes the hit floor,
// on a call that could shoot, when P.skipShielded excludes them from targets.
// shieldLinedBest counts those same calls whose nearest legal lined rival, ignoring skipShielded, is shielded.
// shieldLinedFired counts shootIfLined returns whose chosen rival is shielded. The increment sits after
// aim and fire are already queued, then the same return runs.
// The cover counter is also a soft measure. SC_COVER_COUNT=0 keeps the other counters and skips it.
// coverSeekAttempts increments when the existing in-disk lined cover branch calls goFor, before that call.
// coverSeekSteps increments when that same goFor returns true, after the step is queued, then the same return runs.
// linedInHoldDecisions increments at onIdle entry when Euclidean dist to floor(center) is <= holdR and lined() is true.
// linedInHoldMoveDecisions and linedInHoldGoTicks read the command list after onIdle returns. A go command is one
// queued movement tick. The read does not change the list. The entry cell is the lined-in-hold check, not a resample.
// The skillHp counter is also a soft measure. SC_SKILL_COUNT=0 keeps the other counters and skips it.
// skillHp2Gates increments when the existing skillHp gate is true and me.hp === 2, before castSkill().
// skillHp2Casts increments on that same gate when useSkill() will run: !(oneCast && cast) is the castSkill predicate,
// read before castSkill mutates cast. sc1 has skillHp 1, so both stay 0. The replacement calls the same castSkill().
// The rival-band counter is also a soft measure. It sits in that same replacement, so SC_SKILL_COUNT=0 skips it too.
// The band is nearest-rival Euclidean t.d in (5, 9.421]: above sc24's skillRivalD and at or under sc1's.
// skillRivalMidRefused increments when the skillHp prefix is true and t.d is in that band and t.d > P.skillRivalD,
// so the existing gate does not call castSkill. The increment does not cast.
// skillRivalMidFired increments when the existing gate is true, t.d is in that band, and useSkill() will run.
// skillRivalMidSwallowed increments when that gate is true and t.d is in the band, but oneCast already consumed the cast.
// The replacement then calls the same castSkill(). sc1 has skillRivalD 9.421, so a band distance is inside the gate and refused stays 0.
// sc24 has skillRivalD 5, so a band distance is outside the gate and fired and swallowed stay 0.
// The lined-cast counter is also a soft measure. SC_LINECAST_COUNT=0 keeps the other counters and skips it.
// It runs only after the existing skillLineR gate is already true, then calls the same castSkill().
// The nearest liner is the minimum Chebyshev distance among rivals with shotDir from the rival cell to our cell >= 0,
// the same pair lined() uses. skillLineMidGates increments when that distance is in (2, 4].
// skillLineMidCasts increments on that same gate when useSkill() will run: !(oneCast && cast), read before castSkill.
// sc1 has skillLineR 2, so a true gate has a liner at Chebyshev <= 2 and both counts stay 0.
// The stride counter is also a soft measure. SC_STRIDE_COUNT=0 keeps the other counters and skips it.
// __strideGoes is the number of go(1) calls the existing step() branch will issue, and it does not issue them.
// stride > 1 is r.dirs.slice(0, P.stride).slice(0, 5).length, the same slices follow() applies to the dirs step() passes.
// stride 1 is 1, which is drive(me, r.dir)'s single go. stepIssues counts every step() call, including the star take.
// goForIssues counts a successful goFor before that same step() call. The go lines inside step() are unchanged.
// The fire-band counter is also a soft measure. SC_FIREBAND_COUNT=0 keeps the other counters and skips it.
// It is a dry read of the nearest rival within Euclidean 8.353 that passes the targets skip flags and the
// shootIfLined tests (clear shotDir from our cell, hit floor on Chebyshev). It does not aim and it does not fire.
// fireBandGates increments when that nearest rival's distance is in (6, 8.353].
// fireBandRefused increments when that distance is also above P.fireRange, so the existing filter leaves it out.
// fireBandFired increments from the shootIfLined return when that return's range is in (6, 8.353].
// The return is the same object the existing call already produced. fireBandExpect is the dry read's prediction
// that this call's return is in the band. fireBandMismatch increments when that prediction disagrees with the return.
// On sc1, fireRange is 8.353, so a band gate is inside the filter and refused stays 0.
// On sc22, fireRange is 6, so a band gate is outside the filter and fired stays 0.
// The threat-look counter is also a soft measure. SC_THREATLOOK_COUNT=0 keeps the other counters and skips it.
// __threatFirstK scans the same half-step predicate as incoming, from k = 0 through k = 22, and returns the
// first k that crosses the seat cell. It does not change incoming and it does not queue a command.
// threatLookSeen increments when the shell incoming already returned has that first k in (14, 22].
// threatLookCasts increments on the existing skillOnThreat line when that same k is in (14, 22], then calls castSkill().
// threatLookDodges increments when the existing dodge call returns true and that same k is in (14, 22], then returns.
// sc1 has threatLook 14, so incoming cannot return a shell whose first crossing is past 14, and all three stay 0.
// On sc23, threatLook is 22, so a shell that first crosses at k in (14, 22] can be returned.
// The threat-cast counter is also a soft measure. It sits in that same replacement, so SC_THREATLOOK_COUNT=0 skips it too.
// skillThreatFired increments when the existing skillOnThreat gate is true and useSkill() will run:
// !(oneCast && cast), read before castSkill mutates cast. skillThreatSwallowed increments on that same gate
// when oneCast already consumed the cast. The replacement then calls the same castSkill().
// skillThreatRefused increments when threat is set and skillCd === 0 and skillOnThreat is 0, and does not call castSkill().
// sc1 has skillOnThreat 1, so a true threat with skillCd 0 is inside the gate and refused stays 0.
// sc25 has skillOnThreat 0, so that same prefix is outside the gate and fired and swallowed stay 0.
// The threat-radius counter sits in that same replacement, so SC_THREATLOOK_COUNT=0 skips it too.
// __threatMissOf walks the same half-steps as incoming and returns the Chebyshev miss at the first k
// where both axes are inside P.threatR. __threatWide does that walk with the sc1 radius 0.449 fixed,
// and it does not change incoming. A miss is in the band when it is in (0.30, 0.449].
// threatRWide increments when the wide scan's miss is in the band.
// threatRSeen increments when the shell incoming already returned has its miss in the band.
// threatRCasts increments on the existing skillOnThreat line when that miss is in the band and useSkill()
// will run, then calls castSkill(). threatRDodges increments when the existing dodge call returns true
// and that same miss is in the band, then returns.
// threatRRefused increments when the wide miss is in the band, the returned miss is not, and the wide
// miss is not inside P.threatR, so this file's bound leaves that crossing out.
// threatRMismatch increments when the wide scan and the returned shell disagree inside P.threatR.
// sc1 has threatR 0.449, so a band crossing is inside the bound: refused stays 0 and seen equals wide.
// sc27 has threatR 0.30, so a band crossing is outside the bound: seen, casts, and dodges stay 0.
// The shielded-dodge counter sits in that same replacement, so SC_THREATLOOK_COUNT=0 skips it too.
// __dodgeWould copies dodge() without drive(): the first perpendicular passable cell that avoid does not hold.
// It does not queue a command. dodgeShieldWould increments when shieldUp is set and that dry read is true.
// dodgeShieldReturns increments when the existing dodge gate returns true and shieldUp is set.
// dodgeReturns increments on every true dodge() return, shielded or not.
// dodgeShieldRefused increments when the dry read is true, shieldUp is set, and the gate does not call dodge().
// dodgeShieldMismatch increments when the dry read and the dodge() return disagree.
// sc1 has dodgeShielded 1, so a shielded dry hit is inside the gate: refused stays 0 and returns equals would.
// sc28 has dodgeShielded 0, so a shielded dry hit is outside the gate: returns stays 0 and refused equals would.
// The dodge-off counter sits in that same replacement, so SC_THREATLOOK_COUNT=0 skips it too.
// incomingCalls increments when the existing incoming() return is a shell. It does not queue a command.
// dodgeWould increments when the dry read is true, shielded or not. dodgeRefused increments when that
// read is true and the dodge gate does not call dodge(). dodgeNakedWould and dodgeNakedRefused are those
// counts while the shield is down. dodgeMismatch increments when the dry read and dodge() disagree.
// sc1 has dodge 1 and dodgeShielded 1, so a dry hit is inside the gate: refused stays 0 and returns equals would.
// sc45 has dodge 0, so a dry hit is outside the gate: returns stays 0 and refused equals would.
// The spawn-guard counter is also a soft measure. SC_GUARD_COUNT=0 keeps the other counters and skips it.
// It is a dry read of the nearest rival inside fireRange that passes skipShielded, shotDir, and the hit floor.
// That read ignores skipGuarded. It does not aim and it does not fire.
// guardLinedSkipped counts spawn-guarded rivals in that set when skipGuarded excludes them.
// guardLinedBest counts calls whose nearest rival in that set is spawn_guarded.
// guardLinedRefused counts those calls when skipGuarded is on, so the existing filter leaves that nearest rival out.
// guardLinedBlank counts the refused calls whose shootIfLined return is false. guardLinedRedirect counts the
// refused calls whose return fires at a rival that is not spawn_guarded. Both increments sit after the return.
// guardLinedFired counts shootIfLined returns whose chosen rival is spawn_guarded. The increment sits after
// aim and fire are already queued, then the same return runs.
// guardLinedMismatch counts a disagreement between the dry read and that return.
// sc1 has skipGuarded 0, so a guarded nearest rival is inside the filter: refused, blank, and redirect stay 0,
// and fired equals best. sc26 has skipGuarded 1, so that rival is outside the filter: fired stays 0.
// The fire-cadence counter is also a soft measure. SC_FIRECD_COUNT=0 keeps the other counters and skips it.
// It wraps the existing shootIfLined cooldown gate. It does not aim and it does not fire.
// __fireCd2WouldShoot copies the lined-target loop and does not queue a command.
// fireCd2Early increments when ammo is enough, fireCd is 2, and fireCd > fireCdMax, then the same return false runs.
// fireCd2Would increments on that same return when the dry loop finds a shot. fireCd2Blank increments when it does not.
// fireCd2Fired increments when shootIfLined already queued aim and fire and fireCd is 2, then the same return runs.
// fireCd2Mismatch increments when that queued fire has fireCd > fireCdMax.
// sc1 has fireCdMax 2, so fireCd 2 is inside the gate: early, would, and blank stay 0, and fired counts the return.
// sc29 has fireCdMax 1, so fireCd 2 is outside the gate: fired stays 0, and early counts the return.
// The ammo-reserve counter is also a soft measure. SC_AMMO1_COUNT=0 keeps the other counters and skips it.
// It wraps the same shootIfLined gate. It does not aim and it does not fire.
// ammo1Early increments when ammo is 1, fireCd is at most fireCdMax, and ammo < fireAmmoMin, then the same return false runs.
// ammo1Would increments on that same return when the dry loop finds a shot. ammo1Blank increments when it does not.
// ammo1Fired increments when shootIfLined already queued aim and fire and ammo is 1, then the same return runs.
// ammo1Mismatch increments when that queued fire has ammo < fireAmmoMin.
// sc1 has fireAmmoMin 1, so ammo 1 is inside the gate: early, would, and blank stay 0, and fired counts the return.
// sc30 has fireAmmoMin 2, so ammo 1 is outside the gate: fired stays 0, and early counts the return.
// The pre-star kit counter is also a soft measure. SC_PRESTAR_COUNT=0 keeps the other counters and skips it.
// preStarKit increments when the existing repairFirstHp gate's takeKit has already queued its step, then the same return runs.
// The gate stays repairFirstHp > 0 && hp <= repairFirstHp && takeKit. The counter does not call takeKit again and does not queue a command.
// sc1 has repairFirstHp 1, so a kit taken at hp <= 1 before the star increments the counter.
// sc32 has repairFirstHp 0, so that comparison is false and the counter stays 0.
// The ammo-chase counter is also a soft measure. SC_AMMO_CHASE_COUNT=0 keeps the other counters and skips it.
// ammoChase1 increments when the existing ammo gate's goFor has already queued its step and ammo is 1, then the same return runs.
// ammoLongTake increments on that same return when the route goFor already computed is longer than 16 steps.
// ammoLongRefuse increments when that same goFor returns false and the route is longer than 16 steps.
// The gate stays ammo <= ammoAt, then goFor the ammo box within ammoSteps. The counter does not call goFor again and does not queue a command.
// __goDist is the dist from that one route. It is not a second search.
// sc1 has ammoAt 1 and ammoSteps 999, so a chase taken at ammo 1 increments ammoChase1, and a taken route longer than 16 increments ammoLongTake.
// sc33 has ammoAt 0, so ammo 1 never enters that gate and the counter stays 0.
// sc35 has ammoSteps 16, so a route longer than 16 makes goFor return false: ammoLongTake stays 0 and ammoLongRefuse counts that return.
// The post-star kit counter is also a soft measure. SC_POSTSTAR_COUNT=0 keeps the other counters and skips it.
// postStarKitHp2 increments when the existing repairHp gate's takeKit has already queued its step and hp is 2, then the same return runs.
// The gate stays hp <= repairHp && takeKit. The counter does not call takeKit again and does not queue a command.
// sc1 has repairHp 2, so a kit taken at hp 2 after the star block increments the counter.
// sc34 has repairHp 1, so hp 2 never enters that gate and the counter stays 0.
// The kit-band counter is also a soft measure. SC_KIT_COUNT=0 keeps the other counters and skips it.
// It wraps the existing takeKit. It calls goFor once with P.repairSteps and reads __goDist from that route.
// The boolean it returns is goFor's boolean. It does not queue a command.
// A path with dist in (8, 16] is the long band: a true return is kitLongTake and a false return is kitLongRefuse.
// A true return with dist in [1, 8] is kitShortTake. A path longer than 16 is outside the band.
// kitBandMismatch increments when a positive dist disagrees with (dist <= repairSteps) versus that boolean.
// sc1 has repairSteps 16, so a long-band path is inside the cap: refuse stays 0 and take counts the return.
// sc43 has repairSteps 8, so a long-band path is outside the cap: take stays 0 and refuse counts the return.
// When the stride counter is off, the same route line in goFor records __goDist before the existing return.
// The route-planner counter is also a soft measure. SC_ROUTE_COUNT=0 keeps the other counters and skips it.
// It wraps the existing route. It calls the planner P.turnAware selects, then the other planner, and returns the selected route.
// The second call does not queue a command. bfs is step-shortest. dijkstra is turn-cost (3 per cell, 1 per 90-degree turn) and still reports step distance.
// routeBfs counts a bfs selection. routeDijkstra counts a dijkstra selection.
// routeSplit counts a disagreement on existence, first direction, or step distance. routeDirSplit counts a first-direction disagreement. A missing route is direction -1.
// sc1 has turnAware 1, so routeBfs stays 0 and routeDijkstra counts the call.
// sc44 has turnAware 0, so routeDijkstra stays 0 and routeBfs counts the call.
// The multi-gate skill counter is also a soft measure. SC_ONECAST_COUNT=0 keeps the other counters and skips it.
// It wraps the existing castSkill. The predicate stays !(P.oneCast && cast), read before cast becomes true.
// skillGates counts reached castSkill calls. skillQueued counts useSkill calls. skillSwallowed counts reached
// gates where oneCast already consumed the cast. skillMulti counts onIdle calls that reach a second gate.
// skillMultiQueued counts useSkill on that second-or-later gate. skillMultiSwallowed counts swallowed gates there.
// skillCastMismatch counts a disagreement between the predicate and the queue. The wrap does not add a command.
// sc1 has oneCast 1, so a second gate is swallowed: skillMultiQueued stays 0 and skillMultiSwallowed counts it.
// sc46 has oneCast 0, so a second gate is queued: skillSwallowed stays 0 and skillMultiQueued counts it.
// This family is not the route planner and it is not the dodge ablation.
// The early-hold counter is also a soft measure. SC_EARLY_HOLD_COUNT=0 keeps the other counters and skips it.
// It wraps the sc48 earlyCdHold return. The predicate stays earlyCdHold && !shieldUp && skillCd > 0 && tick < 400 && cheb(cell, floor(center)) <= 4.
// earlyHoldTake counts that return. The dry read uses the same tail order as sc1 and does not step, drive, or goFor.
// earlyHoldStarSkip, earlyHoldKitSkip, earlyHoldLineSkip, and earlyHoldCoverSkip count the tail action that return suppressed.
// earlyHoldLeave counts a goFor whose cell is cheb > 4 while that gate is live. The hold itself does not goFor.
// sc1 has no earlyCdHold gate, so every early-hold count stays 0. These counts queue nothing.
// None of these counters queue a command or change one. Decision ticks are onIdle entries.
const APPROACH_RETURN =
  "  if (t && t.d <= P.approachR && me.hp >= P.approachHpMin && goFor(me, game, avoid, (x, y) => shotDir(game, [x, y], t.c) >= 0 && dist([x, y], game.center.map(Math.floor)) <= P.approachCenterR, 300)) return;";
const APPROACH_COUNTED =
  "  if (t && t.d <= P.approachR && me.hp >= P.approachHpMin && goFor(me, game, avoid, (x, y) => shotDir(game, [x, y], t.c) >= 0 && dist([x, y], game.center.map(Math.floor)) <= P.approachCenterR, 300)) { globalThis.__approachFires = (globalThis.__approachFires || 0) + 1; return; }";
const IDLE_HEAD = "function onIdle(me, rivals, game) {\n";
const BANK_PROBE =
  "  globalThis.__bankDecisions = (globalThis.__bankDecisions || 0) + 1;\n" +
  "  if (me.stars >= 2) {\n" +
  "    globalThis.__bankStar2 = (globalThis.__bankStar2 || 0) + 1;\n" +
  "    if (dist(me.cell, [Math.floor(game.center[0]), Math.floor(game.center[1])]) <= 4) globalThis.__bankClose = (globalThis.__bankClose || 0) + 1;\n" +
  "  }\n" +
  "  if (me.stars >= 3) {\n" +
  "    globalThis.__bankStar3 = (globalThis.__bankStar3 || 0) + 1;\n" +
  "    if (dist(me.cell, [Math.floor(game.center[0]), Math.floor(game.center[1])]) <= 4) globalThis.__bankClose3 = (globalThis.__bankClose3 || 0) + 1;\n" +
  "  }\n";
const POST_DEATH_PROBE =
  "  if (me.deaths >= 1) globalThis.__postDeathIdle = (globalThis.__postDeathIdle || 0) + 1;\n";
const PRESTAR_KIT =
  "  if (P.repairFirstHp > 0 && me.hp <= P.repairFirstHp && takeKit(me, game, avoid)) return;";
const PRESTAR_KIT_COUNTED =
  "  if (P.repairFirstHp > 0 && me.hp <= P.repairFirstHp && takeKit(me, game, avoid)) { globalThis.__preStarKit = (globalThis.__preStarKit || 0) + 1; return; }";
const AMMO_CHASE =
  "  if (me.ammo <= P.ammoAt) {\n" +
  "    const box = nearest(me, pickup(game, 'ammo').map(p => ({cell: cellOf(p)})));\n" +
  "    if (box && goFor(me, game, avoid, atCell(box.c), undefined, P.ammoSteps)) return;\n" +
  "  }\n";
const AMMO_CHASE_COUNTED =
  "  if (me.ammo <= P.ammoAt) {\n" +
  "    const box = nearest(me, pickup(game, 'ammo').map(p => ({cell: cellOf(p)})));\n" +
  "    if (box) {\n" +
  "      const __ok = goFor(me, game, avoid, atCell(box.c), undefined, P.ammoSteps);\n" +
  "      if ((globalThis.__goDist || 0) > 16) {\n" +
  "        if (__ok) globalThis.__ammoLongTake = (globalThis.__ammoLongTake || 0) + 1;\n" +
  "        else globalThis.__ammoLongRefuse = (globalThis.__ammoLongRefuse || 0) + 1;\n" +
  "      }\n" +
  "      if (__ok) { if (me.ammo === 1) globalThis.__ammoChase1 = (globalThis.__ammoChase1 || 0) + 1; return; }\n" +
  "    }\n" +
  "  }\n";
const POSTSTAR_KIT =
  "  if (me.hp <= P.repairHp && takeKit(me, game, avoid)) return;";
const POSTSTAR_KIT_COUNTED =
  "  if (me.hp <= P.repairHp && takeKit(me, game, avoid)) { if (me.hp === 2) globalThis.__postStarKitHp2 = (globalThis.__postStarKitHp2 || 0) + 1; return; }";
const TAKE_KIT =
  "function takeKit(me, game, avoid) {\n" +
  "  const kit = nearest(me, pickup(game, 'repair').map(p => ({cell: cellOf(p)})));\n" +
  "  return !!kit && goFor(me, game, avoid, atCell(kit.c), undefined, P.repairSteps);\n" +
  "}\n";
const TAKE_KIT_COUNTED =
  "function takeKit(me, game, avoid) {\n" +
  "  const kit = nearest(me, pickup(game, 'repair').map(p => ({cell: cellOf(p)})));\n" +
  "  if (!kit) return false;\n" +
  "  const __ok = goFor(me, game, avoid, atCell(kit.c), undefined, P.repairSteps);\n" +
  "  const __d = globalThis.__goDist;\n" +
  "  if (typeof __d === \"number\" && __d > 0) {\n" +
  "    if (__ok !== (__d <= P.repairSteps)) globalThis.__kitBandMismatch = (globalThis.__kitBandMismatch || 0) + 1;\n" +
  "    if (__d > 8 && __d <= 16) {\n" +
  "      if (__ok) globalThis.__kitLongTake = (globalThis.__kitLongTake || 0) + 1;\n" +
  "      else globalThis.__kitLongRefuse = (globalThis.__kitLongRefuse || 0) + 1;\n" +
  "    } else if (__ok && __d <= 8) globalThis.__kitShortTake = (globalThis.__kitShortTake || 0) + 1;\n" +
  "  }\n" +
  "  return __ok;\n" +
  "}\n";
const GOFOR_ROUTE = "  const r = route(me, game, me.cell, isGoal, avoid, limit);\n";
const GOFOR_ROUTE_DIST = GOFOR_ROUTE + "  globalThis.__goDist = r ? r.dist : -1;\n";
const STAR_TAKE = "    if (ok) { step(me, r); return; }";
const STAR_COUNTED =
  "    if (ok) { if (me.deaths >= 1 && r.dist > 27 && r.dist <= 36) globalThis.__longStarTakes = (globalThis.__longStarTakes || 0) + 1; step(me, r); return; }";
const RETREAT_BLOCK =
  "  if (P.lowRetreatHp > 0 && me.hp <= P.lowRetreatHp && !shieldUp && me.skillCd > 0 && t && t.d <= P.retreatR) {\n" +
  "    if (takeKit(me, game, avoid)) return;\n" +
  "    const c = [Math.floor(game.center[0]), Math.floor(game.center[1])];\n" +
  "    const safe = (x, y) => cheb([x, y], c) > 3 && !lined(game, rivals, x, y, 8);\n" +
  "    if (safe(me.cell[0], me.cell[1])) { aimOrWait(me, game, t); return; }\n" +
  "    if (goFor(me, game, avoid, safe, 300)) return;\n" +
  "  }\n";
const RETREAT_COUNTED =
  "  if (P.lowRetreatHp > 0 && me.hp <= P.lowRetreatHp && !shieldUp && me.skillCd > 0 && t && t.d <= P.retreatR) {\n" +
  "    globalThis.__lowRetreatEntries = (globalThis.__lowRetreatEntries || 0) + 1;\n" +
  "    if (takeKit(me, game, avoid)) { globalThis.__lowRetreatKit = (globalThis.__lowRetreatKit || 0) + 1; return; }\n" +
  "    const c = [Math.floor(game.center[0]), Math.floor(game.center[1])];\n" +
  "    const safe = (x, y) => cheb([x, y], c) > 3 && !lined(game, rivals, x, y, 8);\n" +
  "    if (safe(me.cell[0], me.cell[1])) { aimOrWait(me, game, t); globalThis.__lowRetreatAim = (globalThis.__lowRetreatAim || 0) + 1; return; }\n" +
  "    if (goFor(me, game, avoid, safe, 300)) { globalThis.__lowRetreatFlee = (globalThis.__lowRetreatFlee || 0) + 1; return; }\n" +
  "    globalThis.__lowRetreatFall = (globalThis.__lowRetreatFall || 0) + 1;\n" +
  "  }\n";
const RETREAT_BLOCK_REUSED =
  "  if (P.lowRetreatHp > 0 && me.hp <= P.lowRetreatHp && !shieldUp && me.skillCd > 0 && t && t.d <= P.retreatR) {\n" +
  "    if (takeKit(me, game, avoid)) return;\n" +
  "    const safe = (x, y) => cheb([x, y], c) > 3 && !lined(game, rivals, x, y, 8);\n" +
  "    if (safe(me.cell[0], me.cell[1])) { aimOrWait(me, game, t); return; }\n" +
  "    if (goFor(me, game, avoid, safe, 300)) return;\n" +
  "  }\n";
const RETREAT_COUNTED_REUSED =
  "  if (P.lowRetreatHp > 0 && me.hp <= P.lowRetreatHp && !shieldUp && me.skillCd > 0 && t && t.d <= P.retreatR) {\n" +
  "    globalThis.__lowRetreatEntries = (globalThis.__lowRetreatEntries || 0) + 1;\n" +
  "    if (takeKit(me, game, avoid)) { globalThis.__lowRetreatKit = (globalThis.__lowRetreatKit || 0) + 1; return; }\n" +
  "    const safe = (x, y) => cheb([x, y], c) > 3 && !lined(game, rivals, x, y, 8);\n" +
  "    if (safe(me.cell[0], me.cell[1])) { aimOrWait(me, game, t); globalThis.__lowRetreatAim = (globalThis.__lowRetreatAim || 0) + 1; return; }\n" +
  "    if (goFor(me, game, avoid, safe, 300)) { globalThis.__lowRetreatFlee = (globalThis.__lowRetreatFlee || 0) + 1; return; }\n" +
  "    globalThis.__lowRetreatFall = (globalThis.__lowRetreatFall || 0) + 1;\n" +
  "  }\n";
const FIRE_RETURN = "  if (!noTrade && shootIfLined(me, game, targets)) return;";
const EARLY_HELPER =
  "function __earlyWindowWouldShoot(me, game, rivals) {\n" +
  "  if (me.ammo < P.fireAmmoMin || me.fireCd > P.fireCdMax) return false;\n" +
  "  const floor = P.hitFloor > 0 ? P.hitFloor * FIRE_FLOOR[Math.max(0, Math.min(4, me.ammo | 0))] : 0;\n" +
  "  let best = null;\n" +
  "  for (const r of rivals) {\n" +
  "    const d = shotDir(game, me.cell, r.cell);\n" +
  "    if (d < 0) continue;\n" +
  "    if (floor > 0 && hitChance(r, d, cheb(me.cell, r.cell)) < floor) continue;\n" +
  "    if (!best || dist(me.cell, r.cell) < best.range) best = {range: dist(me.cell, r.cell)};\n" +
  "  }\n" +
  "  return !!best;\n" +
  "}\n";
const FIRE_COUNTED =
  "  {\n" +
  "    const __ew = !shieldUp && game.tick > 21 && game.tick <= 36;\n" +
  "    const __would = __ew && __earlyWindowWouldShoot(me, game, targets);\n" +
  "    if (__would && noTrade) globalThis.__earlyWindowSuppressed = (globalThis.__earlyWindowSuppressed || 0) + 1;\n" +
  "    const __ammo = Math.max(0, Math.min(4, me.ammo | 0));\n" +
  "    const __shot = !noTrade && shootIfLined(me, game, targets);\n" +
  "    if (__shot) {\n" +
  "      if (__ew) {\n" +
  "        if (__would) globalThis.__earlyWindowReturns = (globalThis.__earlyWindowReturns || 0) + 1;\n" +
  "        else globalThis.__earlyWindowMismatch = (globalThis.__earlyWindowMismatch || 0) + 1;\n" +
  "      }\n" +
  "      if (me.stars >= 2 && me.hp >= 2) {\n" +
  "        const __hc = hitChance(__shot.r, __shot.dir, cheb(me.cell, __shot.r.cell));\n" +
  "        const __loose = 0.40 * FIRE_FLOOR[__ammo];\n" +
  "        const __tight = 0.581 * FIRE_FLOOR[__ammo];\n" +
  "        const __passLoose = !(__loose > 0 && __hc < __loose);\n" +
  "        const __failTight = __tight > 0 && __hc < __tight;\n" +
  "        if (__passLoose && __failTight) globalThis.__bankedFloorLoosen = (globalThis.__bankedFloorLoosen || 0) + 1;\n" +
  "      }\n" +
  "      if (me.stars >= 2 && me.hp >= 2) globalThis.__bankedShootReturns = (globalThis.__bankedShootReturns || 0) + 1;\n" +
  "      return;\n" +
  "    }\n" +
  "    if (__would && !noTrade) globalThis.__earlyWindowMismatch = (globalThis.__earlyWindowMismatch || 0) + 1;\n" +
  "  }";
const SHIELD_HELPER =
  "function __shieldLineTally(me, game, rivals, shieldUp) {\n" +
  "  const noTrade = game.tick <= P.earlyNoTrade && !shieldUp;\n" +
  "  if (noTrade) return;\n" +
  "  if (me.ammo < P.fireAmmoMin || me.fireCd > P.fireCdMax) return;\n" +
  "  const floor = P.hitFloor > 0 ? P.hitFloor * FIRE_FLOOR[Math.max(0, Math.min(4, me.ammo | 0))] : 0;\n" +
  "  let best = null;\n" +
  "  for (const r of rivals) {\n" +
  "    if (dist(me.cell, r.cell) > P.fireRange) continue;\n" +
  "    if (P.skipGuarded && guarded(r)) continue;\n" +
  "    const d = shotDir(game, me.cell, r.cell);\n" +
  "    if (d < 0) continue;\n" +
  "    if (floor > 0 && hitChance(r, d, cheb(me.cell, r.cell)) < floor) continue;\n" +
  "    const range = dist(me.cell, r.cell);\n" +
  "    if (!best || range < best.range) best = {range: range, r: r};\n" +
  "    if (shielded(r) && P.skipShielded) globalThis.__shieldLinedSkipped = (globalThis.__shieldLinedSkipped || 0) + 1;\n" +
  "  }\n" +
  "  if (best && shielded(best.r)) globalThis.__shieldLinedBest = (globalThis.__shieldLinedBest || 0) + 1;\n" +
  "}\n";
const FIRE_SHIELD_MARK =
  "    if (__shot && shielded(__shot.r)) globalThis.__shieldLinedFired = (globalThis.__shieldLinedFired || 0) + 1;\n";
const FIRE_COUNTED_SHIELD = FIRE_COUNTED.replace(
  "  {\n",
  "  {\n    __shieldLineTally(me, game, rivals, shieldUp);\n",
).replace(
  "    const __shot = !noTrade && shootIfLined(me, game, targets);\n",
  "    const __shot = !noTrade && shootIfLined(me, game, targets);\n" + FIRE_SHIELD_MARK,
);
const FIRE_SHIELD_ONLY =
  "  {\n" +
  "    __shieldLineTally(me, game, rivals, shieldUp);\n" +
  "    const __shot = !noTrade && shootIfLined(me, game, targets);\n" +
  FIRE_SHIELD_MARK +
  "    if (__shot) return;\n" +
  "  }";
const COVER_PROBE =
  "  globalThis.__linedInHoldCall = 0;\n" +
  "  {\n" +
  "    const __hc = [Math.floor(game.center[0]), Math.floor(game.center[1])];\n" +
  "    if (dist(me.cell, __hc) <= P.holdR && lined(game, rivals, me.cell[0], me.cell[1])) {\n" +
  "      globalThis.__linedInHoldCall = 1;\n" +
  "      globalThis.__linedInHoldDecisions = (globalThis.__linedInHoldDecisions || 0) + 1;\n" +
  "    }\n" +
  "  }\n";
const COVER_BLOCK =
  "  else if (P.coverWait && t && lined(game, rivals, me.cell[0], me.cell[1])) {\n" +
  "    if (goFor(me, game, avoid, (x, y) => dist([x, y], c) <= P.holdR && !lined(game, rivals, x, y), 200)) return;\n" +
  "  }\n";
const COVER_COUNTED =
  "  else if (P.coverWait && t && lined(game, rivals, me.cell[0], me.cell[1])) {\n" +
  "    globalThis.__coverSeekAttempts = (globalThis.__coverSeekAttempts || 0) + 1;\n" +
  "    if (goFor(me, game, avoid, (x, y) => dist([x, y], c) <= P.holdR && !lined(game, rivals, x, y), 200)) { globalThis.__coverSeekSteps = (globalThis.__coverSeekSteps || 0) + 1; return; }\n" +
  "  }\n";
const SKILL_HP_LINE =
  "  if (P.skillHp > 0 && rivals.length && me.hp <= P.skillHp && me.skillCd === 0 && t.d <= P.skillRivalD) castSkill();";
const SKILL_HP_COUNTED =
  "  if (P.skillHp > 0 && rivals.length && me.hp <= P.skillHp && me.skillCd === 0 && t.d > 5 && t.d <= 9.421) {\n" +
  "    if (t.d <= P.skillRivalD) {\n" +
  "      if (!(P.oneCast && cast)) globalThis.__skillRivalMidFired = (globalThis.__skillRivalMidFired || 0) + 1;\n" +
  "      else globalThis.__skillRivalMidSwallowed = (globalThis.__skillRivalMidSwallowed || 0) + 1;\n" +
  "    } else globalThis.__skillRivalMidRefused = (globalThis.__skillRivalMidRefused || 0) + 1;\n" +
  "  }\n" +
  "  if (P.skillHp > 0 && rivals.length && me.hp <= P.skillHp && me.skillCd === 0 && t.d <= P.skillRivalD) {\n" +
  "    if (me.hp === 2) {\n" +
  "      globalThis.__skillHp2Gates = (globalThis.__skillHp2Gates || 0) + 1;\n" +
  "      if (!(P.oneCast && cast)) globalThis.__skillHp2Casts = (globalThis.__skillHp2Casts || 0) + 1;\n" +
  "    }\n" +
  "    castSkill();\n" +
  "  }";
const SKILL_LINE_LINE =
  "  if (P.skillLineR > 0 && me.skillCd === 0 && !shieldUp && lined(game, rivals, me.cell[0], me.cell[1], P.skillLineR)) castSkill();";
const SKILL_LINE_COUNTED =
  "  if (P.skillLineR > 0 && me.skillCd === 0 && !shieldUp && lined(game, rivals, me.cell[0], me.cell[1], P.skillLineR)) {\n" +
  "    let __near = Infinity;\n" +
  "    for (const __r of rivals) {\n" +
  "      if (shotDir(game, __r.cell, me.cell) < 0) continue;\n" +
  "      const __d = cheb(__r.cell, me.cell);\n" +
  "      if (__d < __near) __near = __d;\n" +
  "    }\n" +
  "    if (__near > 2 && __near <= 4) {\n" +
  "      globalThis.__skillLineMidGates = (globalThis.__skillLineMidGates || 0) + 1;\n" +
  "      if (!(P.oneCast && cast)) globalThis.__skillLineMidCasts = (globalThis.__skillLineMidCasts || 0) + 1;\n" +
  "    }\n" +
  "    castSkill();\n" +
  "  }";
const STEP_BLOCK =
  "function step(me, r) {\n" +
  "  if (P.stride > 1) follow(me, r.dirs.slice(0, P.stride)); else drive(me, r.dir);\n" +
  "}\n" +
  "function goFor(me, game, avoid, isGoal, limit, maxDist) {\n" +
  "  const r = route(me, game, me.cell, isGoal, avoid, limit);\n" +
  "  if (!r || (maxDist !== undefined && r.dist > maxDist)) return false;\n" +
  "  step(me, r);\n" +
  "  return true;\n" +
  "}";
const STEP_COUNTED =
  "function __strideGoes(r) {\n" +
  "  if (!(P.stride > 1)) return 1;\n" +
  "  return r.dirs.slice(0, P.stride).slice(0, 5).length;\n" +
  "}\n" +
  "function step(me, r) {\n" +
  "  const __n = __strideGoes(r);\n" +
  "  globalThis.__stepIssues = (globalThis.__stepIssues || 0) + 1;\n" +
  "  globalThis.__stepSteps = (globalThis.__stepSteps || 0) + __n;\n" +
  "  if (__n === 2) globalThis.__stepDouble = (globalThis.__stepDouble || 0) + 1;\n" +
  "  if (P.stride > 1) follow(me, r.dirs.slice(0, P.stride)); else drive(me, r.dir);\n" +
  "}\n" +
  "function goFor(me, game, avoid, isGoal, limit, maxDist) {\n" +
  "  const r = route(me, game, me.cell, isGoal, avoid, limit);\n" +
  "  globalThis.__goDist = r ? r.dist : -1;\n" +
  "  if (!r || (maxDist !== undefined && r.dist > maxDist)) return false;\n" +
  "  const __n = __strideGoes(r);\n" +
  "  globalThis.__goForIssues = (globalThis.__goForIssues || 0) + 1;\n" +
  "  globalThis.__goForSteps = (globalThis.__goForSteps || 0) + __n;\n" +
  "  if (__n === 2) globalThis.__goForDouble = (globalThis.__goForDouble || 0) + 1;\n" +
  "  step(me, r);\n" +
  "  return true;\n" +
  "}";
const FIREBAND_HELPER =
  "function __fireBandTally(me, game, rivals, noTrade) {\n" +
  "  globalThis.__fireBandExpect = 0;\n" +
  "  if (noTrade) return;\n" +
  "  if (me.ammo < P.fireAmmoMin || me.fireCd > P.fireCdMax) return;\n" +
  "  const floor = P.hitFloor > 0 ? P.hitFloor * FIRE_FLOOR[Math.max(0, Math.min(4, me.ammo | 0))] : 0;\n" +
  "  let best = null;\n" +
  "  for (const r of rivals) {\n" +
  "    const range = dist(me.cell, r.cell);\n" +
  "    if (range > 8.353) continue;\n" +
  "    if (P.skipGuarded && guarded(r)) continue;\n" +
  "    if (P.skipShielded && shielded(r)) continue;\n" +
  "    const d = shotDir(game, me.cell, r.cell);\n" +
  "    if (d < 0) continue;\n" +
  "    if (floor > 0 && hitChance(r, d, cheb(me.cell, r.cell)) < floor) continue;\n" +
  "    if (!best || range < best.range) best = {range: range};\n" +
  "  }\n" +
  "  if (!best || !(best.range > 6 && best.range <= 8.353)) return;\n" +
  "  globalThis.__fireBandGates = (globalThis.__fireBandGates || 0) + 1;\n" +
  "  if (best.range <= P.fireRange) globalThis.__fireBandExpect = 1;\n" +
  "  else globalThis.__fireBandRefused = (globalThis.__fireBandRefused || 0) + 1;\n" +
  "}\n";
const SHOT_LINE = "    const __shot = !noTrade && shootIfLined(me, game, targets);\n";
const SHOT_COUNTED =
  "    __fireBandTally(me, game, rivals, noTrade);\n" +
  SHOT_LINE +
  "    if (__shot && __shot.range > 6 && __shot.range <= 8.353) globalThis.__fireBandFired = (globalThis.__fireBandFired || 0) + 1;\n" +
  "    if ((globalThis.__fireBandExpect || 0) !== ((__shot && __shot.range > 6 && __shot.range <= 8.353) ? 1 : 0)) globalThis.__fireBandMismatch = (globalThis.__fireBandMismatch || 0) + 1;\n";
const FIREBAND_BLOCK =
  "  {\n" +
  "    __fireBandTally(me, game, rivals, noTrade);\n" +
  "    const __shot = !noTrade && shootIfLined(me, game, targets);\n" +
  "    if (__shot && __shot.range > 6 && __shot.range <= 8.353) globalThis.__fireBandFired = (globalThis.__fireBandFired || 0) + 1;\n" +
  "    if ((globalThis.__fireBandExpect || 0) !== ((__shot && __shot.range > 6 && __shot.range <= 8.353) ? 1 : 0)) globalThis.__fireBandMismatch = (globalThis.__fireBandMismatch || 0) + 1;\n" +
  "    if (__shot) return;\n" +
  "  }";
const THREATLOOK_HELPER =
  "function __threatFirstK(me, game, shell) {\n" +
  "  const d = DIRS8[shell.dir];\n" +
  "  for (let k = 0; k <= 22; k++) {\n" +
  "    const x = shell.x + d[0] * k * 0.5, y = shell.y + d[1] * k * 0.5;\n" +
  "    if (Math.abs(x - (me.cell[0] + 0.5)) < P.threatR && Math.abs(y - (me.cell[1] + 0.5)) < P.threatR) return k;\n" +
  "  }\n" +
  "  return -1;\n" +
  "}\n" +
  "function __threatMissAt(me, shell, radius, look) {\n" +
  "  const d = DIRS8[shell.dir];\n" +
  "  for (let k = 0; k <= look; k++) {\n" +
  "    const x = shell.x + d[0] * k * 0.5, y = shell.y + d[1] * k * 0.5;\n" +
  "    const ax = Math.abs(x - (me.cell[0] + 0.5)), ay = Math.abs(y - (me.cell[1] + 0.5));\n" +
  "    if (ax < radius && ay < radius) return Math.max(ax, ay);\n" +
  "  }\n" +
  "  return -1;\n" +
  "}\n" +
  "function __threatMissOf(me, game, shell) {\n" +
  "  return __threatMissAt(me, shell, P.threatR, P.threatLook);\n" +
  "}\n" +
  "function __threatWide(me, game) {\n" +
  "  for (const s of game.shells) {\n" +
  "    if (s.owner === me.seat) continue;\n" +
  "    const miss = __threatMissAt(me, s, 0.449, P.threatLook);\n" +
  "    if (miss >= 0) return miss;\n" +
  "  }\n" +
  "  return -1;\n" +
  "}\n" +
  "function __dodgeWould(me, game, avoid) {\n" +
  "  const s = incoming(me, game);\n" +
  "  if (!s) return false;\n" +
  "  const d = DIRS8[s.dir];\n" +
  "  for (const k of [0, 1, 2, 3]) {\n" +
  "    if (DIRS4[k][0] * d[0] + DIRS4[k][1] * d[1] !== 0) continue;\n" +
  "    const nx = me.cell[0] + DIRS4[k][0], ny = me.cell[1] + DIRS4[k][1];\n" +
  "    if (game.passable(nx, ny) && !avoid.has(key(nx, ny))) return true;\n" +
  "  }\n" +
  "  return false;\n" +
  "}\n";
const THREAT_BLOCK =
  "  const threat = incoming(me, game);\n" +
  "  if (P.skillOnThreat && threat && me.skillCd === 0) castSkill();\n";
const THREAT_COUNTED =
  "  const threat = incoming(me, game);\n" +
  "  if (threat) globalThis.__incomingCalls = (globalThis.__incomingCalls || 0) + 1;\n" +
  "  let __threatK = threat ? __threatFirstK(me, game, threat) : -1;\n" +
  "  let __threatMissV = threat ? __threatMissOf(me, game, threat) : -1;\n" +
  "  let __threatWideV = __threatWide(me, game);\n" +
  "  const __threatBand = (m) => m > 0.30 && m <= 0.449;\n" +
  "  if (__threatK > 14 && __threatK <= 22) globalThis.__threatLookSeen = (globalThis.__threatLookSeen || 0) + 1;\n" +
  "  if (__threatBand(__threatWideV)) globalThis.__threatRWide = (globalThis.__threatRWide || 0) + 1;\n" +
  "  if (__threatBand(__threatMissV)) globalThis.__threatRSeen = (globalThis.__threatRSeen || 0) + 1;\n" +
  "  if (__threatBand(__threatWideV) && !__threatBand(__threatMissV)) {\n" +
  "    if (__threatWideV < P.threatR) globalThis.__threatRMismatch = (globalThis.__threatRMismatch || 0) + 1;\n" +
  "    else globalThis.__threatRRefused = (globalThis.__threatRRefused || 0) + 1;\n" +
  "  }\n" +
  "  if (__threatBand(__threatMissV) && !__threatBand(__threatWideV)) globalThis.__threatRMismatch = (globalThis.__threatRMismatch || 0) + 1;\n" +
  "  if (threat && me.skillCd === 0) {\n" +
  "    if (P.skillOnThreat) {\n" +
  "      if (__threatK > 14 && __threatK <= 22) globalThis.__threatLookCasts = (globalThis.__threatLookCasts || 0) + 1;\n" +
  "      if (__threatBand(__threatMissV) && !(P.oneCast && cast)) globalThis.__threatRCasts = (globalThis.__threatRCasts || 0) + 1;\n" +
  "      if (!(P.oneCast && cast)) globalThis.__skillThreatFired = (globalThis.__skillThreatFired || 0) + 1;\n" +
  "      else globalThis.__skillThreatSwallowed = (globalThis.__skillThreatSwallowed || 0) + 1;\n" +
  "      castSkill();\n" +
  "    } else globalThis.__skillThreatRefused = (globalThis.__skillThreatRefused || 0) + 1;\n" +
  "  }\n";
const GUARD_HELPER =
  "function __guardLineTally(me, game, rivals, shieldUp) {\n" +
  "  globalThis.__guardFireExpect = 0;\n" +
  "  globalThis.__guardBlankExpect = 0;\n" +
  "  globalThis.__guardRedirectExpect = 0;\n" +
  "  const noTrade = game.tick <= P.earlyNoTrade && !shieldUp;\n" +
  "  if (noTrade) return;\n" +
  "  if (me.ammo < P.fireAmmoMin || me.fireCd > P.fireCdMax) return;\n" +
  "  const floor = P.hitFloor > 0 ? P.hitFloor * FIRE_FLOOR[Math.max(0, Math.min(4, me.ammo | 0))] : 0;\n" +
  "  let best = null;\n" +
  "  let alt = null;\n" +
  "  for (const r of rivals) {\n" +
  "    const range = dist(me.cell, r.cell);\n" +
  "    if (range > P.fireRange) continue;\n" +
  "    if (P.skipShielded && shielded(r)) continue;\n" +
  "    const d = shotDir(game, me.cell, r.cell);\n" +
  "    if (d < 0) continue;\n" +
  "    if (floor > 0 && hitChance(r, d, cheb(me.cell, r.cell)) < floor) continue;\n" +
  "    if (!best || range < best.range) best = {range: range, r: r};\n" +
  "    if (!(P.skipGuarded && guarded(r))) {\n" +
  "      if (!alt || range < alt.range) alt = {range: range, r: r};\n" +
  "    }\n" +
  "    if (guarded(r) && P.skipGuarded) globalThis.__guardLinedSkipped = (globalThis.__guardLinedSkipped || 0) + 1;\n" +
  "  }\n" +
  "  if (!(best && guarded(best.r))) return;\n" +
  "  globalThis.__guardLinedBest = (globalThis.__guardLinedBest || 0) + 1;\n" +
  "  if (!P.skipGuarded) { globalThis.__guardFireExpect = 1; return; }\n" +
  "  globalThis.__guardLinedRefused = (globalThis.__guardLinedRefused || 0) + 1;\n" +
  "  if (alt) globalThis.__guardRedirectExpect = 1;\n" +
  "  else globalThis.__guardBlankExpect = 1;\n" +
  "}\n";
const GUARD_CALL = "    __guardLineTally(me, game, rivals, shieldUp);\n";
const GUARD_MARK =
  "    if (__shot && guarded(__shot.r)) globalThis.__guardLinedFired = (globalThis.__guardLinedFired || 0) + 1;\n" +
  "    if ((globalThis.__guardFireExpect || 0) !== ((__shot && guarded(__shot.r)) ? 1 : 0)) globalThis.__guardLinedMismatch = (globalThis.__guardLinedMismatch || 0) + 1;\n" +
  "    if (globalThis.__guardBlankExpect) {\n" +
  "      if (__shot) globalThis.__guardLinedMismatch = (globalThis.__guardLinedMismatch || 0) + 1;\n" +
  "      else globalThis.__guardLinedBlank = (globalThis.__guardLinedBlank || 0) + 1;\n" +
  "    }\n" +
  "    if (globalThis.__guardRedirectExpect) {\n" +
  "      if (__shot && !guarded(__shot.r)) globalThis.__guardLinedRedirect = (globalThis.__guardLinedRedirect || 0) + 1;\n" +
  "      else globalThis.__guardLinedMismatch = (globalThis.__guardLinedMismatch || 0) + 1;\n" +
  "    }\n";
const DODGE_LINE =
  "  if (P.dodge && (P.dodgeShielded || !shieldUp) && dodge(me, game, avoid)) return;\n";
const DODGE_COUNTED =
  "  const __dodgeWouldV = !!__dodgeWould(me, game, avoid);\n" +
  "  const __dodgeShieldWould = !!(shieldUp && __dodgeWouldV);\n" +
  "  const __dodgeGate = !!(P.dodge && (P.dodgeShielded || !shieldUp));\n" +
  "  if (__dodgeWouldV) globalThis.__dodgeOffWould = (globalThis.__dodgeOffWould || 0) + 1;\n" +
  "  if (__dodgeWouldV && !shieldUp) globalThis.__dodgeNakedWould = (globalThis.__dodgeNakedWould || 0) + 1;\n" +
  "  if (__dodgeShieldWould) globalThis.__dodgeShieldWould = (globalThis.__dodgeShieldWould || 0) + 1;\n" +
  "  if (__dodgeGate && dodge(me, game, avoid)) {\n" +
  "    globalThis.__dodgeReturns = (globalThis.__dodgeReturns || 0) + 1;\n" +
  "    if (!__dodgeWouldV) globalThis.__dodgeMismatch = (globalThis.__dodgeMismatch || 0) + 1;\n" +
  "    if (shieldUp) {\n" +
  "      globalThis.__dodgeShieldReturns = (globalThis.__dodgeShieldReturns || 0) + 1;\n" +
  "      if (!__dodgeShieldWould) globalThis.__dodgeShieldMismatch = (globalThis.__dodgeShieldMismatch || 0) + 1;\n" +
  "    }\n" +
  "    if (__threatK > 14 && __threatK <= 22) globalThis.__threatLookDodges = (globalThis.__threatLookDodges || 0) + 1;\n" +
  "    if (__threatMissV > 0.30 && __threatMissV <= 0.449) globalThis.__threatRDodges = (globalThis.__threatRDodges || 0) + 1;\n" +
  "    return;\n" +
  "  }\n" +
  "  if (__dodgeWouldV && !__dodgeGate) {\n" +
  "    globalThis.__dodgeRefused = (globalThis.__dodgeRefused || 0) + 1;\n" +
  "    if (!shieldUp) globalThis.__dodgeNakedRefused = (globalThis.__dodgeNakedRefused || 0) + 1;\n" +
  "  } else if (__dodgeWouldV) globalThis.__dodgeMismatch = (globalThis.__dodgeMismatch || 0) + 1;\n" +
  "  if (__dodgeShieldWould) {\n" +
  "    if (!__dodgeGate) globalThis.__dodgeShieldRefused = (globalThis.__dodgeShieldRefused || 0) + 1;\n" +
  "    else globalThis.__dodgeShieldMismatch = (globalThis.__dodgeShieldMismatch || 0) + 1;\n" +
  "  }\n";
const KIT_IDLE = "    onIdle(me, rivals, game);\n";
const KIT_IDLE_COUNTED =
  "    onIdle(me, rivals, game);\n" +
  "    if (globalThis.__linedInHoldCall) {\n" +
  "      let __gos = 0;\n" +
  "      for (let __i = 0; __i < commands.length; __i++) if (commands[__i].type === \"go\") __gos++;\n" +
  "      if (__gos) {\n" +
  "        globalThis.__linedInHoldMoveDecisions = (globalThis.__linedInHoldMoveDecisions || 0) + 1;\n" +
  "        globalThis.__linedInHoldGoTicks = (globalThis.__linedInHoldGoTicks || 0) + __gos;\n" +
  "      }\n" +
  "    }\n";

const FIRECD_GATE =
  "function shootIfLined(me, game, rivals) {\n" +
  "  if (me.ammo < P.fireAmmoMin || me.fireCd > P.fireCdMax) return false;\n";
const FIRECD_GATE_COUNTED =
  "function __fireCd2WouldShoot(me, game, rivals) {\n" +
  "  const floor = P.hitFloor > 0 ? P.hitFloor * FIRE_FLOOR[Math.max(0, Math.min(4, me.ammo | 0))] : 0;\n" +
  "  let best = null;\n" +
  "  for (const r of rivals) {\n" +
  "    const d = shotDir(game, me.cell, r.cell);\n" +
  "    if (d < 0) continue;\n" +
  "    if (floor > 0 && hitChance(r, d, cheb(me.cell, r.cell)) < floor) continue;\n" +
  "    const range = dist(me.cell, r.cell);\n" +
  "    if (!best || range < best) best = range;\n" +
  "  }\n" +
  "  return best !== null;\n" +
  "}\n" +
  "function shootIfLined(me, game, rivals) {\n" +
  "  if (me.ammo < P.fireAmmoMin || me.fireCd > P.fireCdMax) {\n" +
  "    if (me.ammo >= P.fireAmmoMin && me.fireCd === 2) {\n" +
  "      globalThis.__fireCd2Early = (globalThis.__fireCd2Early || 0) + 1;\n" +
  "      if (__fireCd2WouldShoot(me, game, rivals)) globalThis.__fireCd2Would = (globalThis.__fireCd2Would || 0) + 1;\n" +
  "      else globalThis.__fireCd2Blank = (globalThis.__fireCd2Blank || 0) + 1;\n" +
  "    }\n" +
  "    return false;\n" +
  "  }\n";
const FIRECD_FIRE =
  "  me.fire();\n" +
  "  return best;\n";
const FIRECD_FIRE_COUNTED =
  "  me.fire();\n" +
  "  if (me.fireCd === 2) {\n" +
  "    globalThis.__fireCd2Fired = (globalThis.__fireCd2Fired || 0) + 1;\n" +
  "    if (me.fireCd > P.fireCdMax) globalThis.__fireCd2Mismatch = (globalThis.__fireCd2Mismatch || 0) + 1;\n" +
  "  }\n" +
  "  return best;\n";
const AMMO_EARLY =
  "    if (me.ammo === 1 && me.fireCd <= P.fireCdMax) {\n" +
  "      globalThis.__ammo1Early = (globalThis.__ammo1Early || 0) + 1;\n" +
  "      if (__fireCd2WouldShoot(me, game, rivals)) globalThis.__ammo1Would = (globalThis.__ammo1Would || 0) + 1;\n" +
  "      else globalThis.__ammo1Blank = (globalThis.__ammo1Blank || 0) + 1;\n" +
  "    }\n";
const AMMO_FIRE =
  "  if (me.ammo === 1) {\n" +
  "    globalThis.__ammo1Fired = (globalThis.__ammo1Fired || 0) + 1;\n" +
  "    if (me.ammo < P.fireAmmoMin) globalThis.__ammo1Mismatch = (globalThis.__ammo1Mismatch || 0) + 1;\n" +
  "  }\n";
const AMMO_WOULD =
  "function __ammo1WouldShoot(me, game, rivals) {\n" +
  "  const floor = P.hitFloor > 0 ? P.hitFloor * FIRE_FLOOR[Math.max(0, Math.min(4, me.ammo | 0))] : 0;\n" +
  "  let best = null;\n" +
  "  for (const r of rivals) {\n" +
  "    const d = shotDir(game, me.cell, r.cell);\n" +
  "    if (d < 0) continue;\n" +
  "    if (floor > 0 && hitChance(r, d, cheb(me.cell, r.cell)) < floor) continue;\n" +
  "    const range = dist(me.cell, r.cell);\n" +
  "    if (!best || range < best) best = range;\n" +
  "  }\n" +
  "  return best !== null;\n" +
  "}\n" +
  "function shootIfLined(me, game, rivals) {\n" +
  "  if (me.ammo < P.fireAmmoMin || me.fireCd > P.fireCdMax) {\n" +
  AMMO_EARLY.replace("__fireCd2WouldShoot", "__ammo1WouldShoot") +
  "    return false;\n" +
  "  }\n";
const AMMO_FIRE_ONLY =
  "  me.fire();\n" +
  AMMO_FIRE +
  "  return best;\n";
const ROUTE_FN =
  "function route(me, game, start, isGoal, avoid, limit) {\n" +
  "  return P.turnAware ? dijkstra(game, start, isGoal, avoid, me.hull) : bfs(game, start, isGoal, avoid, limit);\n" +
  "}";
const ROUTE_COUNTED =
  "function route(me, game, start, isGoal, avoid, limit) {\n" +
  "  const __useDijkstra = !!P.turnAware;\n" +
  "  const __picked = __useDijkstra ? dijkstra(game, start, isGoal, avoid, me.hull) : bfs(game, start, isGoal, avoid, limit);\n" +
  "  const __other = __useDijkstra ? bfs(game, start, isGoal, avoid, limit) : dijkstra(game, start, isGoal, avoid, me.hull);\n" +
  "  const __pd = __picked ? __picked.dir : -1;\n" +
  "  const __od = __other ? __other.dir : -1;\n" +
  "  const __pdist = __picked ? __picked.dist : -1;\n" +
  "  const __odist = __other ? __other.dist : -1;\n" +
  "  globalThis.__routeCalls = (globalThis.__routeCalls || 0) + 1;\n" +
  "  if (__useDijkstra) globalThis.__routeDijkstra = (globalThis.__routeDijkstra || 0) + 1;\n" +
  "  else globalThis.__routeBfs = (globalThis.__routeBfs || 0) + 1;\n" +
  "  if (__pd !== __od || __pdist !== __odist) globalThis.__routeSplit = (globalThis.__routeSplit || 0) + 1;\n" +
  "  if (__pd !== __od) globalThis.__routeDirSplit = (globalThis.__routeDirSplit || 0) + 1;\n" +
  "  return __picked;\n" +
  "}";
const CAST_LINE =
  "  let cast = false;\n" +
  "  const castSkill = () => { if (!(P.oneCast && cast)) me.useSkill(); cast = true; };\n";
const CAST_COUNTED =
  "  let cast = false;\n" +
  "  let __skillGatesNow = 0;\n" +
  "  const castSkill = () => {\n" +
  "    const __will = !(P.oneCast && cast);\n" +
  "    __skillGatesNow += 1;\n" +
  "    globalThis.__skillGates = (globalThis.__skillGates || 0) + 1;\n" +
  "    if (__will) {\n" +
  "      me.useSkill();\n" +
  "      globalThis.__skillQueued = (globalThis.__skillQueued || 0) + 1;\n" +
  "    } else globalThis.__skillSwallowed = (globalThis.__skillSwallowed || 0) + 1;\n" +
  "    if (__skillGatesNow === 2) globalThis.__skillMulti = (globalThis.__skillMulti || 0) + 1;\n" +
  "    if (__skillGatesNow >= 2 && __will) globalThis.__skillMultiQueued = (globalThis.__skillMultiQueued || 0) + 1;\n" +
  "    if (__skillGatesNow >= 2 && !__will) globalThis.__skillMultiSwallowed = (globalThis.__skillMultiSwallowed || 0) + 1;\n" +
  "    if ((!P.oneCast && !__will) || (P.oneCast && __will && cast) || (P.oneCast && !__will && !cast)) {\n" +
  "      globalThis.__skillCastMismatch = (globalThis.__skillCastMismatch || 0) + 1;\n" +
  "    }\n" +
  "    cast = true;\n" +
  "  };\n";
const HOLD_BLOCK =
  "  if (P.earlyCdHold && !shieldUp && me.skillCd > 0 && game.tick < 400 && cheb(me.cell, c) <= 4) {\n" +
  "    aimOrWait(me, game, t);\n" +
  "    return;\n" +
  "  }\n";
const HOLD_COUNTED =
  "  if (P.earlyCdHold && !shieldUp && me.skillCd > 0 && game.tick < 400 && cheb(me.cell, c) <= 4) {\n" +
  "    __countEarlyHold(me, game, rivals, avoid, t, c, shieldUp);\n" +
  "    return;\n" +
  "  }\n";
const HOLD_HELPER =
  "function __holdRoute(me, game, isGoal, avoid, limit) {\n" +
  "  return P.turnAware ? dijkstra(game, me.cell, isGoal, avoid, me.hull) : bfs(game, me.cell, isGoal, avoid, limit);\n" +
  "}\n" +
  "function __holdWouldKit(me, game, avoid) {\n" +
  "  const kit = nearest(me, pickup(game, 'repair').map(p => ({cell: cellOf(p)})));\n" +
  "  if (!kit) return false;\n" +
  "  const r = __holdRoute(me, game, (x, y) => x === kit.c[0] && y === kit.c[1], avoid);\n" +
  "  return !!r && r.dist <= P.repairSteps;\n" +
  "}\n" +
  "function __earlyHoldKind(me, game, rivals, avoid, t, c, shieldUp) {\n" +
  "  if (P.lowRetreatHp > 0 && me.hp <= P.lowRetreatHp && !shieldUp && me.skillCd > 0 && t && t.d <= P.retreatR) {\n" +
  "    if (__holdWouldKit(me, game, avoid)) return 'kit';\n" +
  "    const safe = (x, y) => cheb([x, y], c) > 3 && !lined(game, rivals, x, y, 8);\n" +
  "    if (safe(me.cell[0], me.cell[1])) return 'other';\n" +
  "    if (__holdRoute(me, game, safe, avoid, 300)) return 'other';\n" +
  "  }\n" +
  "  if (P.repairFirstHp > 0 && me.hp <= P.repairFirstHp && __holdWouldKit(me, game, avoid)) return 'kit';\n" +
  "  const star = pickup(game, 'star')[0];\n" +
  "  if (star) {\n" +
  "    const sc = cellOf(star);\n" +
  "    const r = __holdRoute(me, game, (x, y) => x === sc[0] && y === sc[1], avoid);\n" +
  "    let ok = !!r && r.dist <= P.starSteps;\n" +
  "    if (ok && P.starRace) ok = !rivals.some(rv => cheb(rv.cell, sc) + P.starRaceMargin < r.dist);\n" +
  "    if (ok) return 'star';\n" +
  "  }\n" +
  "  if (P.lineStep > 0 && !shieldUp) {\n" +
  "    const liners = rivals.filter(rv => cheb(rv.cell, me.cell) <= P.lineStep && shotDir(game, rv.cell, me.cell) >= 0);\n" +
  "    if (liners.length) {\n" +
  "      for (const k of [me.hull, (me.hull + 1) & 3, (me.hull + 3) & 3]) {\n" +
  "        const nx = me.cell[0] + DIRS4[k][0], ny = me.cell[1] + DIRS4[k][1];\n" +
  "        if (!game.passable(nx, ny) || avoid.has(key(nx, ny)) || liners.some(rv => shotDir(game, rv.cell, [nx, ny]) >= 0)) continue;\n" +
  "        return 'line';\n" +
  "      }\n" +
  "    }\n" +
  "  }\n" +
  "  if (me.hp <= P.repairHp && __holdWouldKit(me, game, avoid)) return 'kit';\n" +
  "  if (me.ammo <= P.ammoAt) {\n" +
  "    const box = nearest(me, pickup(game, 'ammo').map(p => ({cell: cellOf(p)})));\n" +
  "    if (box) {\n" +
  "      const r = __holdRoute(me, game, (x, y) => x === box.c[0] && y === box.c[1], avoid);\n" +
  "      if (r && r.dist <= P.ammoSteps) return 'other';\n" +
  "    }\n" +
  "  }\n" +
  "  if (t && t.d <= P.approachR && me.hp >= P.approachHpMin) {\n" +
  "    const goal = (x, y) => shotDir(game, [x, y], t.c) >= 0 && dist([x, y], game.center.map(Math.floor)) <= P.approachCenterR;\n" +
  "    if (__holdRoute(me, game, goal, avoid, 300)) return 'other';\n" +
  "  }\n" +
  "  if (dist(me.cell, c) > P.holdR) {\n" +
  "    if (__holdRoute(me, game, (x, y) => dist([x, y], c) <= P.holdR, avoid)) return 'other';\n" +
  "  } else if (P.coverWait && t && lined(game, rivals, me.cell[0], me.cell[1])) {\n" +
  "    const goal = (x, y) => dist([x, y], c) <= P.holdR && !lined(game, rivals, x, y);\n" +
  "    if (__holdRoute(me, game, goal, avoid, 200)) return 'cover';\n" +
  "  }\n" +
  "  return 'other';\n" +
  "}\n" +
  "function __countEarlyHold(me, game, rivals, avoid, t, c, shieldUp) {\n" +
  "  globalThis.__earlyHoldLive = 1;\n" +
  "  globalThis.__earlyHoldCenter = c;\n" +
  "  const __kind = __earlyHoldKind(me, game, rivals, avoid, t, c, shieldUp);\n" +
  "  if (__kind === 'star') globalThis.__earlyHoldStarSkip = (globalThis.__earlyHoldStarSkip || 0) + 1;\n" +
  "  else if (__kind === 'kit') globalThis.__earlyHoldKitSkip = (globalThis.__earlyHoldKitSkip || 0) + 1;\n" +
  "  else if (__kind === 'line') globalThis.__earlyHoldLineSkip = (globalThis.__earlyHoldLineSkip || 0) + 1;\n" +
  "  else if (__kind === 'cover') globalThis.__earlyHoldCoverSkip = (globalThis.__earlyHoldCoverSkip || 0) + 1;\n" +
  "  globalThis.__earlyHoldTake = (globalThis.__earlyHoldTake || 0) + 1;\n" +
  "  aimOrWait(me, game, t);\n" +
  "  globalThis.__earlyHoldLive = 0;\n" +
  "}\n";

function instrument(code, file) {
  if (process.env.SC_APPROACH_COUNT === "0") return code;
  const n = code.split(APPROACH_RETURN).length - 1;
  if (n === 0) return code;
  const nIdle = code.split(IDLE_HEAD).length - 1;
  if (n !== 1 || nIdle !== 1) {
    throw new Error("approach counter anchor mismatch in " + file + " approach=" + n + " idle=" + nIdle);
  }
  const bank = process.env.SC_BANK_COUNT === "0" ? "" : BANK_PROBE;
  const star = process.env.SC_STAR_COUNT === "0" ? "" : POST_DEATH_PROBE;
  const early = process.env.SC_EARLY_COUNT === "0" ? "" : EARLY_HELPER;
  const shield = process.env.SC_SHIELD_COUNT === "0" ? "" : SHIELD_HELPER;
  const cover = process.env.SC_COVER_COUNT === "0" ? "" : COVER_PROBE;
  let out = code.replace(
    IDLE_HEAD,
    shield + early + IDLE_HEAD + "  globalThis.__earlyHoldLive = 0;\n" + "  globalThis.__approachDecisions = (globalThis.__approachDecisions || 0) + 1;\n" + bank + star + cover,
  ).replace(APPROACH_RETURN, APPROACH_COUNTED);
  if (process.env.SC_STAR_COUNT !== "0") {
    const nStar = out.split(STAR_TAKE).length - 1;
    if (nStar !== 1) {
      throw new Error("star-reach counter anchor mismatch in " + file + " star=" + nStar);
    }
    out = out.replace(STAR_TAKE, STAR_COUNTED);
  }
  if (process.env.SC_RETREAT_COUNT !== "0") {
    const nRetreat = out.split(RETREAT_BLOCK).length - 1;
    const nReused = out.split(RETREAT_BLOCK_REUSED).length - 1;
    if (nRetreat === 1 && nReused === 0) out = out.replace(RETREAT_BLOCK, RETREAT_COUNTED);
    else if (nRetreat === 0 && nReused === 1) out = out.replace(RETREAT_BLOCK_REUSED, RETREAT_COUNTED_REUSED);
    else {
      throw new Error("low-retreat counter anchor mismatch in " + file + " retreat=" + nRetreat + " reused=" + nReused);
    }
  }
  if (process.env.SC_PRESTAR_COUNT !== "0") {
    const nPre = out.split(PRESTAR_KIT).length - 1;
    if (nPre !== 1) {
      throw new Error("pre-star kit counter anchor mismatch in " + file + " prestar=" + nPre);
    }
    out = out.replace(PRESTAR_KIT, PRESTAR_KIT_COUNTED);
  }
  if (process.env.SC_POSTSTAR_COUNT !== "0") {
    const nPost = out.split(POSTSTAR_KIT).length - 1;
    if (nPost !== 1) {
      throw new Error("post-star kit counter anchor mismatch in " + file + " poststar=" + nPost);
    }
    out = out.replace(POSTSTAR_KIT, POSTSTAR_KIT_COUNTED);
  }
  if (process.env.SC_COVER_COUNT !== "0") {
    const nCover = out.split(COVER_BLOCK).length - 1;
    if (nCover !== 1) {
      throw new Error("cover counter anchor mismatch in " + file + " cover=" + nCover);
    }
    out = out.replace(COVER_BLOCK, COVER_COUNTED);
    const nKit = out.split(KIT_IDLE).length - 1;
    if (nKit !== 1) {
      throw new Error("cover move counter anchor mismatch in " + file + " kit=" + nKit);
    }
    out = out.replace(KIT_IDLE, KIT_IDLE_COUNTED);
  }
  if (process.env.SC_SKILL_COUNT !== "0") {
    const nSkill = out.split(SKILL_HP_LINE).length - 1;
    if (nSkill !== 1) {
      throw new Error("skillHp counter anchor mismatch in " + file + " skill=" + nSkill);
    }
    out = out.replace(SKILL_HP_LINE, SKILL_HP_COUNTED);
  }
  if (process.env.SC_LINECAST_COUNT !== "0") {
    const nLine = out.split(SKILL_LINE_LINE).length - 1;
    if (nLine !== 1) {
      throw new Error("skillLine counter anchor mismatch in " + file + " line=" + nLine);
    }
    out = out.replace(SKILL_LINE_LINE, SKILL_LINE_COUNTED);
  }
  if (process.env.SC_STRIDE_COUNT !== "0") {
    const nStep = out.split(STEP_BLOCK).length - 1;
    if (nStep !== 1) {
      throw new Error("stride counter anchor mismatch in " + file + " step=" + nStep);
    }
    out = out.replace(STEP_BLOCK, STEP_COUNTED);
  }
  if (process.env.SC_KIT_COUNT !== "0") {
    if (process.env.SC_STRIDE_COUNT === "0") {
      const nRoute = out.split(GOFOR_ROUTE).length - 1;
      if (nRoute !== 1) {
        throw new Error("kit counter anchor mismatch in " + file + " route=" + nRoute);
      }
      out = out.replace(GOFOR_ROUTE, GOFOR_ROUTE_DIST);
    }
    const nKit = out.split(TAKE_KIT).length - 1;
    if (nKit !== 1) {
      throw new Error("kit counter anchor mismatch in " + file + " kit=" + nKit);
    }
    out = out.replace(TAKE_KIT, TAKE_KIT_COUNTED);
  }
  const earlyOn = process.env.SC_EARLY_COUNT !== "0";
  const shieldOn = process.env.SC_SHIELD_COUNT !== "0";
  if (earlyOn || shieldOn) {
    const nFire = out.split(FIRE_RETURN).length - 1;
    if (nFire !== 1) {
      throw new Error("fire counter anchor mismatch in " + file + " fire=" + nFire);
    }
    const replacement = earlyOn ? (shieldOn ? FIRE_COUNTED_SHIELD : FIRE_COUNTED) : FIRE_SHIELD_ONLY;
    out = out.replace(FIRE_RETURN, replacement);
  }
  if (process.env.SC_FIREBAND_COUNT !== "0") {
    const nIdle = out.split(IDLE_HEAD).length - 1;
    if (nIdle !== 1) {
      throw new Error("fire-band counter anchor mismatch in " + file + " idle=" + nIdle);
    }
    out = out.replace(IDLE_HEAD, FIREBAND_HELPER + IDLE_HEAD);
    const nShot = out.split(SHOT_LINE).length - 1;
    if (nShot === 1) {
      out = out.replace(SHOT_LINE, SHOT_COUNTED);
    } else if (nShot === 0) {
      const nFire = out.split(FIRE_RETURN).length - 1;
      if (nFire !== 1) {
        throw new Error("fire-band counter anchor mismatch in " + file + " fire=" + nFire + " shot=" + nShot);
      }
      out = out.replace(FIRE_RETURN, FIREBAND_BLOCK);
    } else {
      throw new Error("fire-band counter anchor mismatch in " + file + " shot=" + nShot);
    }
  }
  if (process.env.SC_THREATLOOK_COUNT !== "0") {
    const nIdleThreat = out.split(IDLE_HEAD).length - 1;
    if (nIdleThreat !== 1) {
      throw new Error("threat-look counter anchor mismatch in " + file + " idle=" + nIdleThreat);
    }
    out = out.replace(IDLE_HEAD, THREATLOOK_HELPER + IDLE_HEAD);
    const nThreat = out.split(THREAT_BLOCK).length - 1;
    if (nThreat !== 1) {
      throw new Error("threat-look counter anchor mismatch in " + file + " threat=" + nThreat);
    }
    out = out.replace(THREAT_BLOCK, THREAT_COUNTED);
    const nDodge = out.split(DODGE_LINE).length - 1;
    if (nDodge !== 1) {
      throw new Error("threat-look counter anchor mismatch in " + file + " dodge=" + nDodge);
    }
    out = out.replace(DODGE_LINE, DODGE_COUNTED);
  }
  if (process.env.SC_GUARD_COUNT !== "0") {
    const nIdleGuard = out.split(IDLE_HEAD).length - 1;
    if (nIdleGuard !== 1) {
      throw new Error("guard counter anchor mismatch in " + file + " idle=" + nIdleGuard);
    }
    out = out.replace(IDLE_HEAD, GUARD_HELPER + IDLE_HEAD);
    const shieldCall = "    __shieldLineTally(me, game, rivals, shieldUp);\n";
    const nShield = out.split(shieldCall).length - 1;
    const nShot = out.split(SHOT_LINE).length - 1;
    const nFire = out.split(FIRE_RETURN).length - 1;
    if (nShield === 1) {
      out = out.replace(shieldCall, shieldCall + GUARD_CALL);
    } else if (nShot === 1) {
      out = out.replace(SHOT_LINE, GUARD_CALL + SHOT_LINE);
    } else if (nFire === 1 && nShot === 0) {
      out = out.replace(
        FIRE_RETURN,
        "  {\n" + GUARD_CALL + SHOT_LINE + GUARD_MARK + "    if (__shot) return;\n" + "  }",
      );
    } else {
      throw new Error("guard counter anchor mismatch in " + file + " shield=" + nShield + " shot=" + nShot + " fire=" + nFire);
    }
    if (!(nFire === 1 && nShot === 0)) {
      const nShot2 = out.split(SHOT_LINE).length - 1;
      if (nShot2 !== 1) {
        throw new Error("guard counter anchor mismatch in " + file + " shot2=" + nShot2);
      }
      out = out.replace(SHOT_LINE, SHOT_LINE + GUARD_MARK);
    }
    const nCall = out.split(GUARD_CALL).length - 1;
    const nMark = out.split(GUARD_MARK).length - 1;
    if (nCall !== 1 || nMark !== 1) {
      throw new Error("guard counter anchor mismatch in " + file + " call=" + nCall + " mark=" + nMark);
    }
  }
  const fireCdOn = process.env.SC_FIRECD_COUNT !== "0";
  const ammo1On = process.env.SC_AMMO1_COUNT !== "0";
  if (fireCdOn || ammo1On) {
    const nGate = out.split(FIRECD_GATE).length - 1;
    if (nGate > 1) {
      throw new Error("fire-gate counter anchor mismatch in " + file + " gate=" + nGate);
    }
    if (nGate === 1) {
      const nFire = out.split(FIRECD_FIRE).length - 1;
      if (nFire !== 1) {
        throw new Error("fire-gate counter anchor mismatch in " + file + " fire=" + nFire);
      }
      let gate = FIRECD_GATE_COUNTED;
      let fire = FIRECD_FIRE_COUNTED;
      if (ammo1On && fireCdOn) {
        const needle = "    return false;\n";
        const at = gate.lastIndexOf(needle);
        if (at < 0) throw new Error("ammo counter insert mismatch in " + file);
        gate = gate.slice(0, at) + AMMO_EARLY + gate.slice(at);
        const fireNeedle = "  return best;\n";
        const fat = fire.lastIndexOf(fireNeedle);
        if (fat < 0) throw new Error("ammo counter insert mismatch in " + file);
        fire = fire.slice(0, fat) + AMMO_FIRE + fire.slice(fat);
      } else if (ammo1On) {
        gate = AMMO_WOULD;
        fire = AMMO_FIRE_ONLY;
      }
      out = out.replace(FIRECD_GATE, gate).replace(FIRECD_FIRE, fire);
    }
  }
  if (process.env.SC_AMMO_CHASE_COUNT !== "0") {
    const nAmmo = out.split(AMMO_CHASE).length - 1;
    if (nAmmo !== 1) {
      throw new Error("ammo-chase counter anchor mismatch in " + file + " ammo=" + nAmmo);
    }
    out = out.replace(AMMO_CHASE, AMMO_CHASE_COUNTED);
  }
  if (process.env.SC_ROUTE_COUNT !== "0") {
    const nRoute = out.split(ROUTE_FN).length - 1;
    if (nRoute > 1) {
      throw new Error("route counter anchor mismatch in " + file + " route=" + nRoute);
    }
    if (nRoute === 1) out = out.replace(ROUTE_FN, ROUTE_COUNTED);
  }
  if (process.env.SC_ONECAST_COUNT !== "0") {
    const nCast = out.split(CAST_LINE).length - 1;
    if (nCast > 1) {
      throw new Error("oneCast counter anchor mismatch in " + file + " cast=" + nCast);
    }
    if (nCast === 1) out = out.replace(CAST_LINE, CAST_COUNTED);
  }
  if (process.env.SC_EARLY_HOLD_COUNT !== "0") {
    const leaveNeedle = "  step(me, r);\n  return true;\n";
    const nLeave = out.split(leaveNeedle).length - 1;
    if (nLeave !== 1) {
      throw new Error("early-hold leave anchor mismatch in " + file + " goFor=" + nLeave);
    }
    out = out.replace(
      leaveNeedle,
      "  if (globalThis.__earlyHoldLive && r && globalThis.__earlyHoldCenter && cheb(r.cell, globalThis.__earlyHoldCenter) > 4) globalThis.__earlyHoldLeave = (globalThis.__earlyHoldLeave || 0) + 1;\n" + leaveNeedle,
    );
    const nHold = out.split(HOLD_BLOCK).length - 1;
    if (nHold > 1) {
      throw new Error("early-hold counter anchor mismatch in " + file + " hold=" + nHold);
    }
    if (nHold === 1) {
      out = out.replace(IDLE_HEAD, HOLD_HELPER + IDLE_HEAD).replace(HOLD_BLOCK, HOLD_COUNTED);
    }
  }
  return out;
}

function compiled(file) {
  if (!scripts[file]) {
    const code = instrument(fs.readFileSync(file, "utf8"), file);
    const wrapped = code + "\n;this.__act = (typeof act === 'function') ? act : null;\n";
    scripts[file] = new vm.Script(wrapped, { filename: file });
  }
  return scripts[file];
}

function seededMath(seed) {
  let a = seed >>> 0;
  const m = Object.create(Math);
  m.random = () => {
    a = (a + 0x6d2b79f5) >>> 0;
    let t = a;
    t = Math.imul(t ^ (t >>> 15), t | 1);
    t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
  return m;
}

function load(slot, file, params, seed) {
  const sandbox = {
    console: { log() {}, error() {}, warn() {}, info() {} },
    Math: seed === undefined || seed === null ? Math : seededMath(seed),
    Object, Array, Set, Map, Error, Number, String, JSON, parseInt,
    isFinite, isNaN, Date, RegExp,
  };
  sandbox.globalThis = sandbox;
  if (params) sandbox.__SC_PARAMS = params;
  sandbox.__approachFires = 0;
  sandbox.__approachDecisions = 0;
  sandbox.__bankDecisions = 0;
  sandbox.__bankStar2 = 0;
  sandbox.__bankClose = 0;
  sandbox.__bankStar3 = 0;
  sandbox.__bankClose3 = 0;
  sandbox.__postDeathIdle = 0;
  sandbox.__longStarTakes = 0;
  sandbox.__earlyWindowReturns = 0;
  sandbox.__earlyWindowSuppressed = 0;
  sandbox.__earlyWindowMismatch = 0;
  sandbox.__bankedFloorLoosen = 0;
  sandbox.__bankedShootReturns = 0;
  sandbox.__lowRetreatEntries = 0;
  sandbox.__lowRetreatKit = 0;
  sandbox.__lowRetreatAim = 0;
  sandbox.__lowRetreatFlee = 0;
  sandbox.__lowRetreatFall = 0;
  sandbox.__shieldLinedSkipped = 0;
  sandbox.__shieldLinedFired = 0;
  sandbox.__shieldLinedBest = 0;
  sandbox.__coverSeekAttempts = 0;
  sandbox.__coverSeekSteps = 0;
  sandbox.__linedInHoldDecisions = 0;
  sandbox.__linedInHoldMoveDecisions = 0;
  sandbox.__linedInHoldGoTicks = 0;
  sandbox.__linedInHoldCall = 0;
  sandbox.__skillHp2Gates = 0;
  sandbox.__skillHp2Casts = 0;
  sandbox.__skillRivalMidFired = 0;
  sandbox.__skillRivalMidRefused = 0;
  sandbox.__skillRivalMidSwallowed = 0;
  sandbox.__skillLineMidGates = 0;
  sandbox.__skillLineMidCasts = 0;
  sandbox.__goForIssues = 0;
  sandbox.__goForSteps = 0;
  sandbox.__goForDouble = 0;
  sandbox.__stepIssues = 0;
  sandbox.__stepSteps = 0;
  sandbox.__stepDouble = 0;
  sandbox.__fireBandGates = 0;
  sandbox.__fireBandFired = 0;
  sandbox.__fireBandRefused = 0;
  sandbox.__fireBandMismatch = 0;
  sandbox.__fireBandExpect = 0;
  sandbox.__threatLookSeen = 0;
  sandbox.__threatLookCasts = 0;
  sandbox.__threatLookDodges = 0;
  sandbox.__threatRWide = 0;
  sandbox.__threatRSeen = 0;
  sandbox.__threatRCasts = 0;
  sandbox.__threatRDodges = 0;
  sandbox.__threatRRefused = 0;
  sandbox.__threatRMismatch = 0;
  sandbox.__dodgeShieldWould = 0;
  sandbox.__dodgeShieldReturns = 0;
  sandbox.__dodgeShieldRefused = 0;
  sandbox.__dodgeShieldMismatch = 0;
  sandbox.__dodgeReturns = 0;
  sandbox.__incomingCalls = 0;
  sandbox.__dodgeOffWould = 0;
  sandbox.__dodgeRefused = 0;
  sandbox.__dodgeNakedWould = 0;
  sandbox.__dodgeNakedRefused = 0;
  sandbox.__dodgeMismatch = 0;
  sandbox.__skillThreatFired = 0;
  sandbox.__skillThreatRefused = 0;
  sandbox.__skillThreatSwallowed = 0;
  sandbox.__guardLinedSkipped = 0;
  sandbox.__guardLinedBest = 0;
  sandbox.__guardLinedRefused = 0;
  sandbox.__guardLinedFired = 0;
  sandbox.__guardLinedBlank = 0;
  sandbox.__guardLinedRedirect = 0;
  sandbox.__guardLinedMismatch = 0;
  sandbox.__fireCd2Early = 0;
  sandbox.__fireCd2Would = 0;
  sandbox.__fireCd2Blank = 0;
  sandbox.__fireCd2Fired = 0;
  sandbox.__fireCd2Mismatch = 0;
  sandbox.__ammo1Early = 0;
  sandbox.__ammo1Would = 0;
  sandbox.__ammo1Blank = 0;
  sandbox.__ammo1Fired = 0;
  sandbox.__ammo1Mismatch = 0;
  sandbox.__preStarKit = 0;
  sandbox.__ammoChase1 = 0;
  sandbox.__ammoLongTake = 0;
  sandbox.__ammoLongRefuse = 0;
  sandbox.__goDist = -1;
  sandbox.__postStarKitHp2 = 0;
  sandbox.__kitLongTake = 0;
  sandbox.__kitLongRefuse = 0;
  sandbox.__kitShortTake = 0;
  sandbox.__kitBandMismatch = 0;
  sandbox.__sc41Exit = 0;
  sandbox.__sc41StarHold = 0;
  sandbox.__sc42Exit = 0;
  sandbox.__sc42BankedSuppress = 0;
  sandbox.__sc42StarHold = 0;
  sandbox.__sc47Predicate = 0;
  sandbox.__sc47StarSkip = 0;
  sandbox.__sc47HoldSkip = 0;
  sandbox.__sc47CoverSkip = 0;
  sandbox.__sc47LeaveTake = 0;
  sandbox.__sc49Predicate = 0;
  sandbox.__sc49FireTail = 0;
  sandbox.__sc49LeaveTake = 0;
  sandbox.__sc49HoldTake = 0;
  sandbox.__sc50Predicate = 0;
  sandbox.__sc50Reroute = 0;
  sandbox.__sc50DeadEnd = 0;
  sandbox.__sc50Leave = 0;
  sandbox.__sc50Hold = 0;
  sandbox.__sc50FireSkip = 0;
  sandbox.__sc50Live = 0;
  sandbox.__sc50InGate = 0;
  sandbox.__sc50Moved = 0;
  sandbox.__sc50Counted = 0;
  sandbox.__sc50Wrapped = 0;
  sandbox.__sc50FromStep = 0;
  sandbox.__routeCalls = 0;
  sandbox.__routeBfs = 0;
  sandbox.__routeDijkstra = 0;
  sandbox.__routeSplit = 0;
  sandbox.__routeDirSplit = 0;
  sandbox.__skillGates = 0;
  sandbox.__skillQueued = 0;
  sandbox.__skillSwallowed = 0;
  sandbox.__skillMulti = 0;
  sandbox.__skillMultiQueued = 0;
  sandbox.__skillMultiSwallowed = 0;
  sandbox.__skillCastMismatch = 0;
  sandbox.__earlyHoldTake = 0;
  sandbox.__earlyHoldStarSkip = 0;
  sandbox.__earlyHoldKitSkip = 0;
  sandbox.__earlyHoldLineSkip = 0;
  sandbox.__earlyHoldCoverSkip = 0;
  sandbox.__earlyHoldLeave = 0;
  sandbox.__earlyHoldLive = 0;
  sandbox.__earlyHoldCenter = null;
  sandbox.__guardFireExpect = 0;
  sandbox.__guardBlankExpect = 0;
  sandbox.__guardRedirectExpect = 0;
  vm.createContext(sandbox);
  compiled(file).runInContext(sandbox);
  if (typeof sandbox.__act !== "function") throw new Error("no act() in " + file);
  slots[slot] = { act: sandbox.__act, file, params, sandbox };
}

function reply(obj) {
  process.stdout.write(JSON.stringify(obj) + "\n");
}

const rl = readline.createInterface({ input: process.stdin });
rl.on("line", (line) => {
  if (!line.trim()) return;
  let msg;
  try {
    msg = JSON.parse(line);
  } catch (e) {
    reply({ ok: false, error: "bad json" });
    return;
  }
  try {
    if (msg.op === "load") {
      load(String(msg.slot), msg.file, msg.params || null);
      reply({ ok: true });
    } else if (msg.op === "reset") {
      const s = slots[String(msg.slot)];
      load(String(msg.slot), s.file, s.params, msg.seed);
      reply({ ok: true });
    } else if (msg.op === "act") {
      const s = slots[String(msg.slot)];
      const out = s.act(msg.obs);
      reply({
        ok: true,
        out,
        approachFires: s.sandbox.__approachFires || 0,
        approachDecisions: s.sandbox.__approachDecisions || 0,
        bankDecisions: s.sandbox.__bankDecisions || 0,
        bankStar2: s.sandbox.__bankStar2 || 0,
        bankClose: s.sandbox.__bankClose || 0,
        bankStar3: s.sandbox.__bankStar3 || 0,
        bankClose3: s.sandbox.__bankClose3 || 0,
        postDeathIdle: s.sandbox.__postDeathIdle || 0,
        longStarTakes: s.sandbox.__longStarTakes || 0,
        earlyWindowReturns: s.sandbox.__earlyWindowReturns || 0,
        earlyWindowSuppressed: s.sandbox.__earlyWindowSuppressed || 0,
        earlyWindowMismatch: s.sandbox.__earlyWindowMismatch || 0,
        bankedFloorLoosen: s.sandbox.__bankedFloorLoosen || 0,
        bankedShootReturns: s.sandbox.__bankedShootReturns || 0,
        lowRetreatEntries: s.sandbox.__lowRetreatEntries || 0,
        lowRetreatKit: s.sandbox.__lowRetreatKit || 0,
        lowRetreatAim: s.sandbox.__lowRetreatAim || 0,
        lowRetreatFlee: s.sandbox.__lowRetreatFlee || 0,
        lowRetreatFall: s.sandbox.__lowRetreatFall || 0,
        shieldLinedSkipped: s.sandbox.__shieldLinedSkipped || 0,
        shieldLinedFired: s.sandbox.__shieldLinedFired || 0,
        shieldLinedBest: s.sandbox.__shieldLinedBest || 0,
        coverSeekAttempts: s.sandbox.__coverSeekAttempts || 0,
        coverSeekSteps: s.sandbox.__coverSeekSteps || 0,
        linedInHoldDecisions: s.sandbox.__linedInHoldDecisions || 0,
        linedInHoldMoveDecisions: s.sandbox.__linedInHoldMoveDecisions || 0,
        linedInHoldGoTicks: s.sandbox.__linedInHoldGoTicks || 0,
        skillHp2Gates: s.sandbox.__skillHp2Gates || 0,
        skillHp2Casts: s.sandbox.__skillHp2Casts || 0,
        skillRivalMidFired: s.sandbox.__skillRivalMidFired || 0,
        skillRivalMidRefused: s.sandbox.__skillRivalMidRefused || 0,
        skillRivalMidSwallowed: s.sandbox.__skillRivalMidSwallowed || 0,
        skillLineMidGates: s.sandbox.__skillLineMidGates || 0,
        skillLineMidCasts: s.sandbox.__skillLineMidCasts || 0,
        goForIssues: s.sandbox.__goForIssues || 0,
        goForSteps: s.sandbox.__goForSteps || 0,
        goForDouble: s.sandbox.__goForDouble || 0,
        stepIssues: s.sandbox.__stepIssues || 0,
        stepSteps: s.sandbox.__stepSteps || 0,
        stepDouble: s.sandbox.__stepDouble || 0,
        fireBandGates: s.sandbox.__fireBandGates || 0,
        fireBandFired: s.sandbox.__fireBandFired || 0,
        fireBandRefused: s.sandbox.__fireBandRefused || 0,
        fireBandMismatch: s.sandbox.__fireBandMismatch || 0,
        threatLookSeen: s.sandbox.__threatLookSeen || 0,
        threatLookCasts: s.sandbox.__threatLookCasts || 0,
        threatLookDodges: s.sandbox.__threatLookDodges || 0,
        threatRWide: s.sandbox.__threatRWide || 0,
        threatRSeen: s.sandbox.__threatRSeen || 0,
        threatRCasts: s.sandbox.__threatRCasts || 0,
        threatRDodges: s.sandbox.__threatRDodges || 0,
        threatRRefused: s.sandbox.__threatRRefused || 0,
        threatRMismatch: s.sandbox.__threatRMismatch || 0,
        dodgeShieldWould: s.sandbox.__dodgeShieldWould || 0,
        dodgeShieldReturns: s.sandbox.__dodgeShieldReturns || 0,
        dodgeShieldRefused: s.sandbox.__dodgeShieldRefused || 0,
        dodgeShieldMismatch: s.sandbox.__dodgeShieldMismatch || 0,
        dodgeReturns: s.sandbox.__dodgeReturns || 0,
        incomingCalls: s.sandbox.__incomingCalls || 0,
        dodgeWould: s.sandbox.__dodgeOffWould || 0,
        dodgeRefused: s.sandbox.__dodgeRefused || 0,
        dodgeNakedWould: s.sandbox.__dodgeNakedWould || 0,
        dodgeNakedRefused: s.sandbox.__dodgeNakedRefused || 0,
        dodgeMismatch: s.sandbox.__dodgeMismatch || 0,
        skillThreatFired: s.sandbox.__skillThreatFired || 0,
        skillThreatRefused: s.sandbox.__skillThreatRefused || 0,
        skillThreatSwallowed: s.sandbox.__skillThreatSwallowed || 0,
        guardLinedSkipped: s.sandbox.__guardLinedSkipped || 0,
        guardLinedBest: s.sandbox.__guardLinedBest || 0,
        guardLinedRefused: s.sandbox.__guardLinedRefused || 0,
        guardLinedFired: s.sandbox.__guardLinedFired || 0,
        guardLinedBlank: s.sandbox.__guardLinedBlank || 0,
        guardLinedRedirect: s.sandbox.__guardLinedRedirect || 0,
        guardLinedMismatch: s.sandbox.__guardLinedMismatch || 0,
        fireCd2Early: s.sandbox.__fireCd2Early || 0,
        fireCd2Would: s.sandbox.__fireCd2Would || 0,
        fireCd2Blank: s.sandbox.__fireCd2Blank || 0,
        fireCd2Fired: s.sandbox.__fireCd2Fired || 0,
        fireCd2Mismatch: s.sandbox.__fireCd2Mismatch || 0,
        ammo1Early: s.sandbox.__ammo1Early || 0,
        ammo1Would: s.sandbox.__ammo1Would || 0,
        ammo1Blank: s.sandbox.__ammo1Blank || 0,
        ammo1Fired: s.sandbox.__ammo1Fired || 0,
        ammo1Mismatch: s.sandbox.__ammo1Mismatch || 0,
        preStarKit: s.sandbox.__preStarKit || 0,
        ammoChase1: s.sandbox.__ammoChase1 || 0,
        ammoLongTake: s.sandbox.__ammoLongTake || 0,
        ammoLongRefuse: s.sandbox.__ammoLongRefuse || 0,
        postStarKitHp2: s.sandbox.__postStarKitHp2 || 0,
        kitLongTake: s.sandbox.__kitLongTake || 0,
        kitLongRefuse: s.sandbox.__kitLongRefuse || 0,
        kitShortTake: s.sandbox.__kitShortTake || 0,
        kitBandMismatch: s.sandbox.__kitBandMismatch || 0,
        sc41Exit: s.sandbox.__sc41Exit || 0,
        sc41StarHold: s.sandbox.__sc41StarHold || 0,
        sc42Exit: s.sandbox.__sc42Exit || 0,
        sc42BankedSuppress: s.sandbox.__sc42BankedSuppress || 0,
        sc42StarHold: s.sandbox.__sc42StarHold || 0,
        sc47Predicate: s.sandbox.__sc47Predicate || 0,
        sc47StarSkip: s.sandbox.__sc47StarSkip || 0,
        sc47HoldSkip: s.sandbox.__sc47HoldSkip || 0,
        sc47CoverSkip: s.sandbox.__sc47CoverSkip || 0,
        sc47LeaveTake: s.sandbox.__sc47LeaveTake || 0,
        sc49Predicate: s.sandbox.__sc49Predicate || 0,
        sc49FireTail: s.sandbox.__sc49FireTail || 0,
        sc49LeaveTake: s.sandbox.__sc49LeaveTake || 0,
        sc49HoldTake: s.sandbox.__sc49HoldTake || 0,
        sc50Predicate: s.sandbox.__sc50Predicate || 0,
        sc50Reroute: s.sandbox.__sc50Reroute || 0,
        sc50DeadEnd: s.sandbox.__sc50DeadEnd || 0,
        sc50LeaveTake: s.sandbox.__sc50Leave || 0,
        sc50HoldTake: s.sandbox.__sc50Hold || 0,
        sc50FireSkip: s.sandbox.__sc50FireSkip || 0,
        routeCalls: s.sandbox.__routeCalls || 0,
        routeBfs: s.sandbox.__routeBfs || 0,
        routeDijkstra: s.sandbox.__routeDijkstra || 0,
        routeSplit: s.sandbox.__routeSplit || 0,
        routeDirSplit: s.sandbox.__routeDirSplit || 0,
        skillGates: s.sandbox.__skillGates || 0,
        skillQueued: s.sandbox.__skillQueued || 0,
        skillSwallowed: s.sandbox.__skillSwallowed || 0,
        skillMulti: s.sandbox.__skillMulti || 0,
        skillMultiQueued: s.sandbox.__skillMultiQueued || 0,
        skillMultiSwallowed: s.sandbox.__skillMultiSwallowed || 0,
        skillCastMismatch: s.sandbox.__skillCastMismatch || 0,
        earlyHoldTake: s.sandbox.__earlyHoldTake || 0,
        earlyHoldStarSkip: s.sandbox.__earlyHoldStarSkip || 0,
        earlyHoldKitSkip: s.sandbox.__earlyHoldKitSkip || 0,
        earlyHoldLineSkip: s.sandbox.__earlyHoldLineSkip || 0,
        earlyHoldCoverSkip: s.sandbox.__earlyHoldCoverSkip || 0,
        earlyHoldLeave: s.sandbox.__earlyHoldLeave || 0,
      });
    } else if (msg.op === "close") {
      reply({ ok: true });
      process.exit(0);
    } else {
      reply({ ok: false, error: "unknown op" });
    }
  } catch (e) {
    reply({ ok: false, err: true, error: String((e && e.stack) || e).slice(0, 400) });
  }
});
