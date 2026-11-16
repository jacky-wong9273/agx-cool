# Multiplayer Tank Battle

## Run your first entry

Four programs compete in a free-for-all, scored by final placing. Start with a valid empty command list:

```js
function act(observation) {
  return { commands: [] };
}
```

1. Download an example from this guide, then edit and test it locally.
2. Choose Tank in [Contests](#/competitions), sign in, enter and upload your code.
3. Check [My contests](#/my-competitions) for the run check and match replays.

The parameter name is your choice; this guide uses `act(observation)`. The full observation and action structures follow below.


This page describes the interface and rules your entry needs. Numeric values and field names below follow the running engine. A simulator should treat the match as a deterministic state machine: queue consumption, visibility, collision and same-tick damage must match; presentation may be approximate. The production competition uses the default configuration, while quotas and admission limits are those shown by the current platform.

<a id="overview"></a>
## 1. Overview

The runner calls `act(observation)` in an isolated QuickJS context. Return `{commands: [...], speech: [...], loadout?: string}`; the first packet may choose `shield`, `boost`, `cloak`, `repair` or `pierce`, and later packets omit `loadout`. A missing method statement does not cause rejection, but when present it belongs within the first 200 source lines.

Four independent seats fight in a free-for-all. Each seat controls one tank and never shares a team state or action queue with another seat. The default field is 21 cells wide, each seat starts with three lives, physics advances at 10 ticks per second, and the default horizon is 1,200 ticks (120 seconds). The highest point total receives the best rank. Ties are resolved by remaining lives, living hit points, accumulated damage, and elimination tick; an identical tuple is a tie. Points are `3 × kills + 2 × star cores + 2 × remaining lives`.

Stationary tanks occupy half-integer cell centres; moving tanks interpolate continuously between them. The first observation contains the complete map. Later observations include a new map array only after terrain changes. A participant may feed observations directly to its own simulator or align them with its own training export. Rendering is outside the contract; collision, visibility and queue timing are part of the contract.

The competition runs a round every 5 minutes. Each entrant with eligible uploaded code plays at most one match per round. If the previous match has not ended, the next round is skipped without a make-up match; assigned matches retain their frozen code. See the [API reference](#/docs/common) for details.
So that every round divides evenly into matches, the organizers may enter participants to fill seats. Their results count as usual, and which accounts they are is not disclosed.

<a id="match-flow"></a>
## 2. Match flow

`Arena(seed, config)` validates bounded settings, generates a fourfold rotationally symmetric map, clears spawn and star areas, and creates four tanks. The seed drives both map and supply random streams; equal seed and configuration produce equal initial state. Frame zero is emitted before the first tick. The first decision occurs while advancing tick one and carries `first=true`. Observations for due seats freeze before queue scanning; a malformed packet faults only that call and installs an empty queue, while a valid but impossible command is rejected. A due call requires an empty queue and a two-tick gap.

Each tick is processed in this order:

1. Freeze an observation for every seat that is due. A seat must be alive, have an empty queue, and be at least `DECISION_GAP` ticks past its previous call. The snapshot belongs only to that seat.
2. Parse all returned packets. A malformed packet records a fault and installs an empty queue; a thrown strategy exception or stream decision-budget overrun is latched unavailable by the runtime. On the first call the seat still receives the default shield skill. A valid queue is stored, and speech is truncated under the per-match limit.
3. Scan each queue from its head. Hull and crew commands have independent per-tick use slots. A crew head waits when its crew slot was used; a hull head waits when its hull slot was used or the tank is moving. A blocked head retains all later commands; moving does not block a crew head. The first turn during boost is free for the hull slot.
4. Observations for due seats freeze before queue scanning; action effects then apply in the specified order to the progressively updated state. Resolve all `skill` commands first, then `aim`, `fire`, and `bomb` in seat order. Apply hull turns, then attempt `go` starts in priority `(seat - tick) % 4`.
5. Advance every started movement by one tick. Set `progress=0` at start and increment it first; position is `start + (target-start) × progress/total`, with `total=3` normally or `2` under boost. Observation `me.cell` reports the destination while moving; internal visibility and shell origin use the nearest cell and switch at halfway.
6. Advance shells in two half-steps, checking tank hits, shell clashes, terrain blocking and ricochet in that order. Then detonate bombs whose fuse reached zero. Hits are collected before health is changed, so simultaneous destruction is possible.
7. Aggregate same-tick hits first. Spawn protection absorbs the whole total; only without it does the shield absorb the remainder. Then apply damage, kills and deaths, collect supplies, process respawns and spawn items, and finally decrement cooldown, effect and reload timers.
8. Increment the map version when terrain changed and recompute visibility. The next observation for that seat carries the new map.

The match ends early when at most one seat remains uneliminated; otherwise it ends at `max_ticks`. The stream driver enforces the profile call and byte ceilings and refuses incomplete traces. The non-stream local recorder also checks its smaller packed-output reserves before each tick and can stop with `decision_budget`; that truncated run is not a completed match.

![Match timeline](/docs/img/tank-timeline.en.svg)

<a id="rules"></a>
## 3. Rules in detail

### Queue and driving

`go` attempts one cell along the current hull direction. An out-of-bounds target, a target whose tile is not `.` or `g`, or a target occupied by another tank is rejected with `out_of_bounds`, `blocked_terrain`, or `blocked_tank`. `turn` rotates the hull by 90 degrees; `wait` consumes a hull slot without moving. A queue belongs to one seat. Scanning starts at its head: commands are assigned to execution slots before their effects are attempted; a later rejection still consumes its slot; a crew command at the head stops scanning only if the crew slot is used; a hull command stops it if the hull slot is used or the tank is moving. A blocked head also retains all following commands. Moving or using the hull slot does not itself block a crew command. A target occupied by another tank includes its current or destination cell. The first turn while boost is active is free for the hull slot.

### Turrets, shells and collision

Turret directions `0..7` are north, north-east, east, south-east, south, south-west, west and north-west. `aim` changes the turret immediately. `fire` consumes one round and sets a five-tick cooldown. When ammunition is below the maximum, one round is restored every `RELOAD_TICKS` ticks. A shell starts at the firing tank's nearest cell centre; its doubled-integer coordinates advance by one direction vector per half-step (half a cell on each nonzero axis). Each half-step checks tank hit (strictly inside `HITBOX`), same-point clashes, swapped positions, then terrain. A standard shell deals one damage. Pierce modifies only the next shell to deal two damage and pass through one destructible-terrain contact (possibly two diagonal side cells), consuming its penetration. Before ricochet a shell cannot damage its owner; after ricochet it can hit the owner. Steel `s` blocks straight shots; diagonal shots reflect the blocked axis (both axes if both sides are solid) and may ricochet at most `MAX_BOUNCES` times.

Brick `b` has `BRICK_HP` durability and loses one point per standard terrain hit. Mound `m` is destroyed by one hit. A pierce shell applies sufficient terrain damage and continues. Water `w` blocks hull movement but is not in the solid shell set.

### Bombs and skills

`bomb` places a bomb on the tank's start cell, including while moving; this is not the destination reported by `me.cell`. Its fuse decreases once per tick. At zero it expands from the placement cell along four axes for at most `BOMB_RANGE` cells. Steel stops a ray; brick or mound receives terrain damage and stops that ray. The blast deals `BOMB_DAMAGE` damage. A seat may have only one active bomb and waits `BOMB_COOLDOWN` ticks after detonation.

The first packet may choose one key from `SKILLS`: `shield`, `boost`, `cloak`, `repair`, or `pierce`. A missing or unknown value actually selects shield, while the loadout event records that the choice was not accepted. A `skill` command first checks that the seat has a skill and that `skill_cd` is zero; otherwise it produces `skill_cooldown`. Shield lasts 30 ticks and absorbs `SHIELD_POINTS`; boost lasts 40 ticks and changes movement to two ticks; cloak lasts 40 ticks and is removed by firing; repair immediately restores one hit point up to `MAX_HP`; pierce lasts 60 ticks and arms only the next shell. Their activation cooldowns are 120, 100, 140, 150 and 110 ticks respectively.

### Visibility, stars and supplies

A cell outside the squared `VISION` radius or behind the conservative supercover line of sight is hidden. Tiles in `OPAQUE` block sight. A distant tank in grass is concealed; firing reveals it for `REVEAL_AFTER_FIRE` ticks. A cloaked tank is eligible for visibility at adjacent range, but still requires line of sight. An observation therefore includes only visible rivals, shells and bombs, while the seat's own state and own projectiles remain visible.

At ticks divisible by `STAR_INTERVAL`, the engine checks five candidates: the centre and the four axial sites at distance `STAR_RING`. If no star exists and a candidate is passable and free of tanks, bombs and supplies, the separate supply RNG chooses one. At ticks `CRATE_INTERVAL/2` (75, 225, 375… by default), it attempts one fourfold-symmetric orbit. The 75-tick group is `ammo`, the 225-tick group is `repair`, alternating by `tick // CRATE_INTERVAL`; all four cells must be ground, unoccupied and outside spawn cells, and the non-star count may not exceed `MAX_CRATES`.

### Health, spawn protection and ranking

A tank starts at `MAX_HP`. Same-tick hits are summed. Spawn protection absorbs the whole total; only without it does shield absorb damage. At zero health the engine records every attacker, removes one life, and clears the queue, effects and movement. If lives remain, it waits `RESPAWN_TICKS`, searches from its spawn with a sorted-frontier BFS for the nearest free passable cell, and waits longer if none is available; it then receives `SPAWN_GUARD_TICKS` ticks of protection. Every non-self attacker with credited damage receives one kill count; the event's `killer` is only the highest-damage attacker, with lower seat breaking ties. An uncredited death grants no kill. Identical ranking keys share a rank, and a later elimination tick is better.

<a id="constants"></a>
## 4. Constants
The numeric engine constants below are generated from the installed rule module. The markers are part of the contract: the test suite re-runs `export_tank_tables.py` and compares the table bytes. No number in this table is hand maintained.

<!-- generated:tank-constants begin -->
|Name|Value|Unit or meaning|
|---|---:|---|
|`PARTICIPANT_COUNT`|4|seat count|
|`TEAM_IDS`|0,1,2,3|independent team ids|
|`TICK_HZ`|10|ticks/second|
|`MAX_HP`|3|maximum hit points|
|`MAX_AMMO`|4|maximum ammunition|
|`RELOAD_TICKS`|12|reload ticks per shell|
|`FIRE_COOLDOWN`|5|fire cooldown ticks|
|`MOVE_TICKS`|3|normal movement ticks|
|`BOOST_MOVE_TICKS`|2|boost movement ticks|
|`RESPAWN_TICKS`|30|respawn wait ticks|
|`SPAWN_GUARD_TICKS`|20|spawn protection ticks|
|`BOMB_FUSE`|20|bomb fuse ticks|
|`BOMB_COOLDOWN`|40|bomb cooldown after explosion|
|`BOMB_DAMAGE`|2|blast damage|
|`BOMB_RANGE`|2|orthogonal blast cells|
|`VISION`|8|vision radius in cells|
|`REVEAL_AFTER_FIRE`|5|post-shot reveal ticks|
|`DECISION_GAP`|2|minimum decision gap|
|`STAR_INTERVAL`|50|star check interval|
|`STAR_RING`|3|star axial distance|
|`CRATE_INTERVAL`|150|supply period|
|`MAX_CRATES`|8|maximum non-star supplies|
|`MAX_BOUNCES`|2|maximum shell ricochets|
|`HITBOX`|0.45|hitbox radius|
|`BRICK_HP`|2|brick hit points|
|`MAX_COMMANDS`|16|commands per packet|
|`SPEECH_CHARS`|40|speech character limit|
|`SPEECH_LIMIT`|32|speech events per seat|
|`OBS_SHELLS`|12|maximum observed shells|
|`OBS_EVENTS`|12|retained events|
|`SHIELD_POINTS`|2|shield absorption points|
|`PACKED_CHECK`|10|packed-budget check interval|
|`PACKED_RESERVE_RATIO`|3|packed reserve ratio|
|`FRAME_RESERVE`|24576|frame reserve bytes|
|`MAX_CALLS`|4096|decision-trace call cap|
|`MAX_PACKED_BYTES`|262144|packed decision-trace byte cap|
|`MAX_RAW_BYTES`|8388608|raw decision-trace byte cap|
|`OUTPUT_BUDGET`|1998848|recorded-output byte budget|
|`ROW_MAX`|6144|per-row trace byte cap|
|`SEATS`|4|seat-count alias|
|`STATIC_RESERVE`|24576|static metadata reserve bytes|
<!-- generated:tank-constants end -->

The legacy local recorder uses `MAX_CALLS`, `MAX_RAW_BYTES`, `MAX_PACKED_BYTES` and packed-output reserves. Official stream execution supplies a streaming trace instead, so the stream profile below governs its calls and bytes; these are distinct recording paths, not nested ceilings.

<!-- generated:tank-skills begin -->
|Skill|Cooldown ticks|Duration ticks|Template|
|---|---|---|---|
|shield|120|30|bastion|
|boost|100|40|warden|
|cloak|140|40|warden|
|repair|150|0|bastion|
|pierce|110|60|lancer|
<!-- generated:tank-skills end -->

<!-- generated:tank-config begin -->
|Setting|Default|Allowed range|
|---|---|---|
|map_size|21|17–25 (odd)|
|max_ticks|1200|300–1200|
|lives|3|1–5|
<!-- generated:tank-config end -->

<!-- generated:tank-directions begin -->
|System|Index|Vector|
|---|---|---|
|HULL|0|0,-1|
|HULL|1|1,0|
|HULL|2|0,1|
|HULL|3|-1,0|
|TURRET|0|0,-1|
|TURRET|1|1,-1|
|TURRET|2|1,0|
|TURRET|3|1,1|
|TURRET|4|0,1|
|TURRET|5|-1,1|
|TURRET|6|-1,0|
|TURRET|7|-1,-1|
<!-- generated:tank-directions end -->

<!-- generated:tank-terrain begin -->
|Tile|Meaning|
|---|---|
|.|passable ground|
|s|opaque steel; shell-solid|
|b|opaque brick; shell-solid|
|m|opaque mound; shell-solid|
|g|passable grass|
|w|tank-blocking water|
|PASSABLE|.,g|
|OPAQUE|b,m,s|
|SOLID_FOR_SHELLS|b,m,s|
<!-- generated:tank-terrain end -->

Direction table: hull `HULL[0..3]` is north, east, south, west; turret `TURRET[0..7]` is north, north-east, east, south-east, south, south-west, west, north-west. Terrain is `.` ground, `s` steel, `b` brick, `m` mound, `g` grass and `w` water. Defaults are `map_size=21`, `max_ticks=1200`, `lives=3`; validation ranges are odd 17–25, 300–1200 and 1–5 respectively.

<a id="map"></a>
## 5. Map and field

![Default generated map, seed 17](/docs/img/tank-map.en.svg)

The map is indexed as `map[y][x]`, with `(0,0)` at the upper-left, x to the right and y downward. Cell centres are `(x+0.5,y+0.5)`. The boundary is steel `s`. The generator uses `tank-v3-map:<seed>:<size>` and at most 64 attempts. One random draw per fourfold orbit maps to `s<.06`, `b<.21`, `m<.28`, `g<.41`, `w<.45`, otherwise `.`. Clockwise rotation is `(x,y) → (n-1-y,x)`. Spawns are `(2,2)` and its three rotations; each spawn neighbourhood, the centre 3×3 and all five star sites are cleared. Every spawn and star site must be reachable from spawn 0 through passable cells or generation raises an error. Supplies use the independent stream `tank-v3:<seed>`.

`.` is passable ground, `g` is passable grass, `s` is indestructible steel, `b` is a durable brick wall, `m` is a one-hit mound, and `w` blocks hulls but not shells. Steel, brick and mound are opaque and solid for shells. Steel can redirect diagonal shots. The first observation supplies rows of terrain characters; the next decision after a terrain mutation supplies a replacement array. A simulator should retain both the initial and current map to replay terrain events.

<a id="observation"></a>
## 6. Observation

The following table is the complete recursive field inventory obtained from the fixed-seed local sample. The complete observation schema follows the sample. `[]` denotes an array element; empty runtime arrays have no deeper element in that sample.

|Path|Type|Meaning|
|---|---|---|
|`tick`|integer|current tick|
|`first`|boolean|whether this is the first decision|
|`size`|integer|map size|
|`center`|number array|world centre `[x,y]`|
|`center[]`|number|one centre coordinate|
|`me`|object|complete own state|
|`me.seat`|integer|seat identifier|
|`me.x`|number|continuous position|
|`me.y`|number|continuous position|
|`me.cell`|integer array|current cell when static, destination cell while moving|
|`me.cell[]`|integer|cell coordinate component|
|`me.moving`|boolean|movement in progress|
|`me.hull`|integer|hull and turret direction|
|`me.turret`|integer|hull and turret direction|
|`me.hp`|integer|health, ammunition, reload timer|
|`me.ammo`|integer|health, ammunition, reload timer|
|`me.reload`|integer|health, ammunition, reload timer|
|`me.fireCd`|integer|cooldown timers|
|`me.skillCd`|integer|cooldown timers|
|`me.bombCd`|integer|cooldown timers|
|`me.skill`|string or null|selected skill|
|`me.effects`|object|effect name to remaining ticks|
|`me.shieldHp`|integer|shield absorption and armed pierce|
|`me.pierce`|boolean|shield absorption and armed pierce|
|`me.bombActive`|boolean|whether own bomb exists|
|`me.lives`|integer|life, score, kills, deaths and stars|
|`me.score`|integer|life, score, kills, deaths and stars|
|`me.kills`|integer|life, score, kills, deaths and stars|
|`me.deaths`|integer|life, score, kills, deaths and stars|
|`me.stars`|integer|life, score, kills, deaths and stars|
|`rivals`|object array|currently visible rivals|
|`rivals[]`|object|one visible rival record when present|
|`rivals[].seat`|integer/number|rival seat and continuous position|
|`rivals[].x`|integer/number|rival seat and continuous position|
|`rivals[].y`|integer/number|rival seat and continuous position|
|`rivals[].cell`|integer array|nearest cell and movement state|
|`rivals[].moving`|boolean|nearest cell and movement state|
|`rivals[].hull`|integer|hull, turret and health|
|`rivals[].turret`|integer|hull, turret and health|
|`rivals[].hp`|integer|hull, turret and health|
|`rivals[].effects`|object|only visible shield/boost/spawn_guard timers|
|`board`|array|all rows `[seat,score,lives,alive]`|
|`board[]`|array|one board row|
|`board[][]`|integer|one board-row value|
|`shells`|array|visible `[x,y,dir,owner]` shells|
|`shells[]`|array|one shell `[x,y,dir,owner]`|
|`pickups`|array|supply `[kind,x,y]` rows|
|`pickups[]`|array|one supply `[kind,x,y]` row|
|`bombs`|array|visible `[x,y,fuse,owner]` bombs|
|`bombs[]`|array|one bomb `[x,y,fuse,owner]` row|
|`events`|array|recent seat-local messages|
|`map`|string array|present on first or changed map version|
|`map[]`|string|one terrain row|

Hidden rivals do not expose position, health or turret; `rivals` are in seat order, not distance order. Visibility uses the observer's nearest cell, squared distance ≤ `VISION²`, and conservative supercover through no `s/b/m`; grass and cloak concealment are bypassed at Chebyshev-adjacent range, but line of sight is still required, while a distant grass target is visible during the `REVEAL_AFTER_FIRE` window. Own state, own shells and own bombs remain visible, while other shells require cell visibility; other bombs additionally require a non-grass cell. Events are the latest `OBS_EVENTS` inbox entries; hits, kills, rejects, pickups and respawn messages enter the seat inbox; terrain changes arrive through the next map snapshot, not inbox events. The following JSON is an actual local output for seed 17. Frame tick 0 precedes the first decision at tick 1; its `score=6` is three remaining lives at two points each. No object field was removed; empty arrays mean that no entity of that kind existed at that decision.

All listed fields are sent at every decision except `map`, which is sent only initially or after a terrain change. Coordinates use cells: origin at top left, x right and y down. Integer cells lie in `0..size-1`; stationary tanks and pickups occupy cell centres, while moving tanks interpolate between them. `size` is odd in `17..25`, `tick` is `1..max_ticks`, `center` is `[size/2,size/2]`, and seat/owner indices are `0..3`. `board` always has four rows; its alive flag is `0|1`. There are no teammates.

Health is `0..MAX_HP`, ammunition `0..MAX_AMMO`, lives `0..configured lives`, and kills/deaths/stars/points are nonnegative integers. Hull and turret directions are `0..3` and `0..7`. Reload, fire, skill and bomb timers are nonnegative remaining ticks, bounded by their corresponding table constants. `skill` is null before first selection, then one of the five skill keys. `effects` maps active shield/boost/cloak/pierce/spawn_guard names to positive remaining ticks; opponents reveal only shield/boost/spawn_guard. Shield points are `0..SHIELD_POINTS`; pierce, moving and bombActive are booleans.

`rivals` contains at most three visible seats. `shells` has at most `OBS_SHELLS` rows, sorted by squared distance then shell ID; positions use half-cell coordinates. `pickups` is globally visible and has at most `MAX_CRATES` non-star supplies plus one star; kinds are `star|ammo|repair`. At most one bomb per owner exists, with positive fuse at observation time. Own shells still compete for the shell-list length cap.

`events` contains at most `OBS_EVENTS` recent seat-local tuples: `["rejected", command, reason]`, `["hit_dealt", target, damage]`, `["hit_taken", shooter, damage]`, `["kill", victim]`, `["died", killer]` (killer `-1` if uncredited), `["pickup", kind]`, `["respawn", x, y]`. It is not the replay's global event stream. There is no exposed `map_version` field: replace the cache when `map` appears. See the action section for rejection reasons.

```json
{
  "board": [
    [
      0,
      6,
      3,
      1
    ],
    [
      1,
      6,
      3,
      1
    ],
    [
      2,
      6,
      3,
      1
    ],
    [
      3,
      6,
      3,
      1
    ]
  ],
  "bombs": [],
  "center": [
    10.5,
    10.5
  ],
  "events": [],
  "first": true,
  "map": [
    "sssssssssssssssssssss",
    "s...bm....bb....g...s",
    "s...w..gb.b.g..b....s",
    "s.....g...g..m..g...s",
    "sg.g....mw..sbm...wbs",
    "s.b..gbg..gm.wwg...ms",
    "s...mw..sm..gg.b.g..s",
    "s..mbwg..s..g..g..g.s",
    "s.g.s.gg..b...s.m.b.s",
    "sb...m.......sm.w...s",
    "sbbg.g..b...b..g.gbbs",
    "s...w.ms.......m...bs",
    "s.b.m.s...b..gg.s.g.s",
    "s.g..g..g..s..gwbm..s",
    "s..g.b.gg..ms..wm...s",
    "sm...gww.mg..gbg..b.s",
    "sbw...mbs..wm....g.gs",
    "s...g..m..g...g.....s",
    "s....b..g.b.bg..w...s",
    "s...g....bb....mb...s",
    "sssssssssssssssssssss"
  ],
  "me": {
    "ammo": 4,
    "bombActive": false,
    "bombCd": 0,
    "cell": [
      18,
      2
    ],
    "deaths": 0,
    "effects": {},
    "fireCd": 0,
    "hp": 3,
    "hull": 2,
    "kills": 0,
    "lives": 3,
    "moving": false,
    "pierce": false,
    "reload": 0,
    "score": 6,
    "seat": 0,
    "shieldHp": 0,
    "skill": null,
    "skillCd": 0,
    "stars": 0,
    "turret": 5,
    "x": 18.5,
    "y": 2.5
  },
  "pickups": [],
  "rivals": [],
  "shells": [],
  "size": 21,
  "tick": 1
}
```


<a id="observation-schema"></a>
### Embedded observation schema

<!-- tank-observation-schema begin -->
```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "$id": "/docs/schema/tank.observation.schema.json",
  "title": "Tank observation",
  "type": "object",
  "additionalProperties": false,
  "required": [
    "tick",
    "first",
    "size",
    "center",
    "me",
    "rivals",
    "board",
    "shells",
    "pickups",
    "bombs",
    "events"
  ],
  "properties": {
    "tick": {
      "type": "integer",
      "minimum": 0
    },
    "first": {
      "type": "boolean"
    },
    "size": {
      "type": "integer",
      "minimum": 17,
      "maximum": 25
    },
    "center": {
      "$ref": "#/$defs/worldPoint"
    },
    "me": {
      "$ref": "#/$defs/tank"
    },
    "rivals": {
      "type": "array",
      "items": {
        "$ref": "#/$defs/rival"
      },
      "maxItems": 3
    },
    "board": {
      "type": "array",
      "minItems": 4,
      "maxItems": 4,
      "items": {
        "$ref": "#/$defs/boardRow"
      }
    },
    "shells": {
      "type": "array",
      "items": {
        "$ref": "#/$defs/shell"
      },
      "maxItems": 12
    },
    "pickups": {
      "type": "array",
      "items": {
        "$ref": "#/$defs/pickup"
      }
    },
    "bombs": {
      "type": "array",
      "items": {
        "$ref": "#/$defs/bomb"
      }
    },
    "map": {
      "type": "array",
      "minItems": 17,
      "maxItems": 25,
      "items": {
        "type": "string",
        "pattern": "^[.sbmgw]{17,25}$"
      }
    },
    "events": {
      "type": "array",
      "maxItems": 12,
      "items": {
        "type": "array",
        "minItems": 1,
        "maxItems": 3,
        "items": {
          "type": [
            "string",
            "integer"
          ]
        }
      }
    }
  },
  "$defs": {
    "worldPoint": {
      "type": "array",
      "prefixItems": [
        {
          "type": "number"
        },
        {
          "type": "number"
        }
      ],
      "items": false,
      "minItems": 2,
      "maxItems": 2
    },
    "cell": {
      "type": "array",
      "prefixItems": [
        {
          "type": "integer",
          "minimum": 0
        },
        {
          "type": "integer",
          "minimum": 0
        }
      ],
      "items": false,
      "minItems": 2,
      "maxItems": 2
    },
    "effects": {
      "type": "object",
      "additionalProperties": false,
      "properties": {
        "shield": {
          "type": "integer",
          "minimum": 1
        },
        "boost": {
          "type": "integer",
          "minimum": 1
        },
        "cloak": {
          "type": "integer",
          "minimum": 1
        },
        "pierce": {
          "type": "integer",
          "minimum": 1
        },
        "spawn_guard": {
          "type": "integer",
          "minimum": 1
        }
      }
    },
    "tank": {
      "type": "object",
      "additionalProperties": false,
      "required": [
        "seat",
        "x",
        "y",
        "cell",
        "moving",
        "hull",
        "turret",
        "hp",
        "ammo",
        "fireCd",
        "reload",
        "skill",
        "skillCd",
        "effects",
        "shieldHp",
        "pierce",
        "bombCd",
        "bombActive",
        "lives",
        "score",
        "kills",
        "deaths",
        "stars"
      ],
      "properties": {
        "seat": {
          "type": "integer",
          "minimum": 0,
          "maximum": 3
        },
        "x": {
          "type": "number"
        },
        "y": {
          "type": "number"
        },
        "cell": {
          "$ref": "#/$defs/cell"
        },
        "moving": {
          "type": "boolean"
        },
        "hull": {
          "type": "integer",
          "minimum": 0,
          "maximum": 3
        },
        "turret": {
          "type": "integer",
          "minimum": 0,
          "maximum": 7
        },
        "hp": {
          "type": "integer",
          "minimum": 0,
          "maximum": 3
        },
        "ammo": {
          "type": "integer",
          "minimum": 0,
          "maximum": 4
        },
        "fireCd": {
          "type": "integer",
          "minimum": 0
        },
        "reload": {
          "type": "integer",
          "minimum": 0
        },
        "skill": {
          "type": [
            "string",
            "null"
          ]
        },
        "skillCd": {
          "type": "integer",
          "minimum": 0
        },
        "effects": {
          "$ref": "#/$defs/effects"
        },
        "shieldHp": {
          "type": "integer",
          "minimum": 0,
          "maximum": 2
        },
        "pierce": {
          "type": "boolean"
        },
        "bombCd": {
          "type": "integer",
          "minimum": 0
        },
        "bombActive": {
          "type": "boolean"
        },
        "lives": {
          "type": "integer",
          "minimum": 0,
          "maximum": 5
        },
        "score": {
          "type": "integer",
          "minimum": 0
        },
        "kills": {
          "type": "integer",
          "minimum": 0
        },
        "deaths": {
          "type": "integer",
          "minimum": 0
        },
        "stars": {
          "type": "integer",
          "minimum": 0
        }
      }
    },
    "rival": {
      "type": "object",
      "additionalProperties": false,
      "required": [
        "seat",
        "x",
        "y",
        "cell",
        "moving",
        "hull",
        "turret",
        "hp",
        "effects"
      ],
      "properties": {
        "seat": {
          "type": "integer",
          "minimum": 0,
          "maximum": 3
        },
        "x": {
          "type": "number"
        },
        "y": {
          "type": "number"
        },
        "cell": {
          "$ref": "#/$defs/cell"
        },
        "moving": {
          "type": "boolean"
        },
        "hull": {
          "type": "integer",
          "minimum": 0,
          "maximum": 3
        },
        "turret": {
          "type": "integer",
          "minimum": 0,
          "maximum": 7
        },
        "hp": {
          "type": "integer",
          "minimum": 0,
          "maximum": 3
        },
        "effects": {
          "$ref": "#/$defs/effects"
        }
      }
    },
    "boardRow": {
      "type": "array",
      "prefixItems": [
        {
          "type": "integer",
          "minimum": 0,
          "maximum": 3
        },
        {
          "type": "integer",
          "minimum": 0
        },
        {
          "type": "integer",
          "minimum": 0,
          "maximum": 5
        },
        {
          "type": "integer",
          "enum": [
            0,
            1
          ]
        }
      ],
      "items": false,
      "minItems": 4,
      "maxItems": 4
    },
    "shell": {
      "type": "array",
      "prefixItems": [
        {
          "type": "number"
        },
        {
          "type": "number"
        },
        {
          "type": "integer",
          "minimum": 0,
          "maximum": 7
        },
        {
          "type": "integer",
          "minimum": 0,
          "maximum": 3
        }
      ],
      "items": false,
      "minItems": 4,
      "maxItems": 4
    },
    "pickup": {
      "type": "array",
      "prefixItems": [
        {
          "type": "string",
          "enum": [
            "star",
            "ammo",
            "repair"
          ]
        },
        {
          "type": "number"
        },
        {
          "type": "number"
        }
      ],
      "items": false,
      "minItems": 3,
      "maxItems": 3
    },
    "bomb": {
      "type": "array",
      "prefixItems": [
        {
          "type": "number"
        },
        {
          "type": "number"
        },
        {
          "type": "integer",
          "minimum": 0,
          "maximum": 20
        },
        {
          "type": "integer",
          "minimum": 0,
          "maximum": 3
        }
      ],
      "items": false,
      "minItems": 4,
      "maxItems": 4
    }
  }
}
```
<!-- tank-observation-schema end -->
<a id="action"></a>
## 7. Action

The schema block below accepts packet structure; the engine then normalizes and validates it. `loadout` accepts a string or null at the schema layer; the engine truncates strings to 16 characters, selects shield for an unknown value, and rejects the key after the first call. Speech is trimmed and truncated to 40 characters rather than rejected for length.

A packet may contain only `commands`, `speech`, and an optional first-call `loadout`. `commands` must be an array of at most `MAX_COMMANDS`. The complete action-name set accepted by the validator is `go`, `wait`, `fire`, `skill`, and `bomb` (each with only `type`), `turn` (with `side: left|right`), and `aim` (with integer `dir: 0..7`). `speech` is an array of at most one string; it is stripped and truncated to `SPEECH_CHARS`, with at most `SPEECH_LIMIT` speech events per seat.

`loadout` is legal only in the first packet and is truncated to 16 characters. The five accepted skill names are the keys of `SKILLS`; a missing or unknown name selects shield in the engine. Extra keys, unknown commands, an invalid side or direction, a non-array command list, an overlong queue or invalid speech makes the entire packet a fault and installs an empty queue; a parse fault only clears the current queue; a thrown strategy exception or decision-budget overrun in the stream runtime latches that strategy unavailable for later calls. For example, `dir:8` (`{"type":"aim","dir":8}`) raises `Invalid aim`, increments the fault count, and does not create an in-game rejection event. A syntactically valid but currently impossible `fire`, `go`, `skill` or `bomb` rejects only that command and records a reason from `REJECT_REASONS`.

Each element of `commands[]` is one command; `speech` is a string array and `loadout` is legal only on the first call. Example packet: `{"commands":[{"type":"aim","dir":2},{"type":"fire"}],"speech":[],"loadout":"shield"}`. Omit `loadout` after the first call. The kit's `onIdle` shape is an optional helper and is not the server entry point.

`commands` and `speech` may be omitted (default empty arrays). `loadout` may be absent or null on the first call; an unknown or truncated string selects shield. Schema validation checks packet shape; the engine additionally rejects any `loadout` key after the first call. Speech is trimmed and truncated to 40 characters, not rejected for length. A parse failure also discards speech and the requested loadout.

The complete in-game rejection reasons are `no_ammo`, `fire_cooldown`, `skill_cooldown`, `bomb_active`, `bomb_cooldown`, `blocked_terrain`, `blocked_tank`, and `out_of_bounds`. These are legal packets whose effects cannot happen in the current state; they differ from parse errors such as `Invalid aim`.

JSON Schema treats numerically integral values as integers; the runtime requires an integer JSON token for `aim.dir` (for example `2`, not `2.0`). Emit integers from JavaScript and keep the stateful first-call check.


<a id="action-schema"></a>
### Embedded action schema

<!-- tank-action-schema begin -->
```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "$id": "/docs/schema/tank.action.schema.json",
  "title": "Tank action packet",
  "type": "object",
  "additionalProperties": false,
  "required": [],
  "properties": {
    "commands": {
      "type": "array",
      "maxItems": 16,
      "items": {
        "oneOf": [
          {
            "type": "object",
            "additionalProperties": false,
            "required": [
              "type"
            ],
            "properties": {
              "type": {
                "enum": [
                  "go",
                  "wait",
                  "fire",
                  "skill",
                  "bomb"
                ]
              }
            }
          },
          {
            "type": "object",
            "additionalProperties": false,
            "required": [
              "type",
              "side"
            ],
            "properties": {
              "type": {
                "const": "turn"
              },
              "side": {
                "enum": [
                  "left",
                  "right"
                ]
              }
            }
          },
          {
            "type": "object",
            "additionalProperties": false,
            "required": [
              "type",
              "dir"
            ],
            "properties": {
              "type": {
                "const": "aim"
              },
              "dir": {
                "type": "integer",
                "minimum": 0,
                "maximum": 7
              }
            }
          }
        ]
      }
    },
    "speech": {
      "type": "array",
      "maxItems": 1,
      "items": {
        "type": "string",
        "description": "Trimmed and truncated to 40 characters by the engine."
      }
    },
    "loadout": {
      "type": [
        "string",
        "null"
      ],
      "description": "First packet only; strings truncate to 16 characters. Missing, null or unknown choices select shield."
    }
  },
  "description": "Packet shape accepted by parse_packet. Presence of loadout after the first call is rejected by the stateful engine."
}
```
<!-- tank-action-schema end -->
<a id="runtime"></a>
## 8. Runtime

The server calls `act(o)` and expects a normal JavaScript object. Closure state persists for this seat only; there is no network, filesystem, timer, host clock or console protocol. QuickJS provides standard ECMAScript features; do not assume network, files, timers or host-specific APIs. Global and closure state persists across callbacks for one seat, so mutable state should never accidentally mix seat data. The runtime supplies a reproducible per-seat `Math.random` stream, separate from map and supply streams. Do not use wall-clock time as a random source.

`tank_v3_kit.js` is an optional participant-side driving helper. It accepts `onIdle(me, rivals, game)`, collects commands through methods such as `me.go()` (the return value of `onIdle` is ignored), and produces an ordinary `act(o)` adapter. It does not change the server protocol or bypass packet validation. A direct `act(o)` submission receives the complete observation described above. Console output is not a communication channel; use training exports and replay events for debugging.

<a id="limits"></a>
## 9. Time and resource limits
Source: `rsi/runtime/stream_profiles.py` (tank profile and policy ceilings), selected through `rsi/games/__init__.py`. The runtime figures below are generated from the trusted stream profile; byte values are shown so a simulator can reproduce the guards. Exhausting a resource stops execution and is not an in-game action rejection. CPU time under load on a shared machine may be about 1.5 times its idle-machine value; strategies should leave ample headroom.

<!-- generated:tank-budget begin -->
|Budget|Value|Unit or meaning|
|---|---:|---|
|initialization CPU|2.0|seconds|
|one act CPU|0.2|seconds|
|QuickJS heap|134217728|bytes (128 MiB)|
|QuickJS stack|1048576|bytes (1 MiB)|
|strategy source|4194304|UTF-8 bytes (4 MiB)|
|observation input|1048576|bytes|
|action output|65536|bytes|
|per-seat cumulative CPU|10|seconds|
|match soft CPU|100|seconds|
|match hard CPU|101|seconds|
|match wall clock|160|seconds|
|maximum calls|4800|profile-wide calls|
|decision row|1048576|bytes|
|public static data|1048576|raw bytes|
|public frames|67108864|raw bytes|
|public events|33554432|raw bytes|
|private decisions|67108864|raw bytes|
|address space|1879048192|bytes (Linux)|
|maximum open files|32|files|
|request record|67108864|bytes|
|single record|1572864|bytes|
|wire envelope|1073741824|bytes|
|read chunk|65536|bytes|
|raw chunk|1048576|bytes|
|maximum JSON depth|32|levels|
|row containers|20000|containers|
|publication validation wall|120|seconds|
<!-- generated:tank-budget end -->

`DECISION_GAP=2` controls calls: the engine increments the tick and freezes each due seat's observation before queue scanning; a living seat with an empty queue is called again only after two ticks. Each seat has its own QuickJS context, initialized once and reused by every `act` call; closure state persists only for that seat. Match CPU, wall clock, call count and trace-byte reserves are enforced together.

### Timeouts, errors and budget exhaustion

Tank allows 10 CPU seconds per seat for the whole match, including initialization, and 200 ms per `act` callback; cumulative budget exhaustion or a callback timeout locks that seat's strategy, makes it forfeit and receive no new commands, and the match continues (if all seats forfeit, the match is void).

The cumulative budget is checked before starting the next call; each callback also has its own limit. CPU seconds measure actual strategy computation, not simulated match time or wall-clock waiting. Whole-process soft/hard CPU limits are 100/101 seconds and the wall-clock limit is 160 seconds; reaching these whole-match limits terminates execution rather than scoring a truncated battlefield as a normal result.

- **Forfeit / left the match.** A JS exception, an initialization or step timeout, or exhausted per-seat budget makes that seat leave the match. It issues no further commands; movement already started and shells already fired continue.
- **Placement.** The engine continues to compute battlefield ranks using the normal comparison keys. Both ordinary and automatic-round completion settlement preserve remaining seats' engine ranks, and all leavers tie for last. Win-rate credit goes to the best-ranked remaining seats, split equally when they tie; other remaining seats still count the match in their win rate; if all seats leave, the match is void, ladder ratings are unchanged, and every seat receives a win-rate loss.
- **Packet parsing failure is not a forfeit.** Extra fields, invalid directions, or an oversized queue discard that packet only; its commands and speech are ignored, the queue is empty, and the next eligible call can continue. A valid but currently impossible command rejects only that command.
- **Stall and platform outcomes.** A watchdog-terminated stall voids the match but still settles ladder ratings as a normal personal match: the stalled seat is placed last, the other seats tie for first, and only the stalled seat receives a win-rate loss. A platform-caused failure voids the match and penalizes nobody. A voided match is not rerun.

<a id="scoring"></a>
## 10. Scoring and ranking

The accumulated-damage tie-break counts hit damage dealt to other seats before spawn protection or shields absorb it; it is not the health actually removed. Self-damage is excluded.

`points()` returns `3 * score_kills + 2 * stars + 2 * lives`. `standings()` compares points, remaining lives, living hit points, accumulated damage, and finally elimination tick; an uneliminated seat uses a sentinel larger than any legal elimination tick. Larger keys rank higher, so later elimination is better and identical keys share a rank. Your rating is updated after each match from your placement and the strength of your opponents; the leaderboard shows rating and win rate. Win rate is the share of scored matches in which you finish first: when k entrants tie for first, each counts 1/k; matches voided by the platform are excluded; a forfeit by you counts as not finishing first in a normal completed match; a participant-caused partial-seat void still settles ladder ratings: the responsible seat is placed last, the other seats tie for first, only the responsible seat receives a win-rate loss, and the other seats are excluded from win-rate calculation; an all-seats-forfeited void leaves ladder ratings unchanged and gives every seat a win-rate loss. Public percentages use the platform's half-up rounding. It is shown as a whole percentage, or “—” before your first scored match. If your previous match has not finished, you skip that round; skipped or voided rounds are not made up, and you take part in the next round as usual. Your own match history remains available; see the [common rules page](#/docs/common) for the shared scoring and ranking rules.

<a id="example"></a>
## 11. Example strategy

Place the four-field method statement within the first 200 source lines: Category, Approach, Data & training, Changes. A missing statement does not cause rejection. The following deterministic rules-and-state-machine baseline selects shield on its first call; when a rival is visible it computes one of eight directions and aims; it fires only when ammunition is available and `fireCd == 0`; otherwise it queues one `go` when the next cell is legal, or `wait` when it is not. It does not plan cover, predict shells or manage supplies, so it is an interface baseline rather than an optimal policy. The exact source below is exercised by the local engine for a complete match.

```js
/* METHOD
 * Category: Rules & state machine
 * Approach: Aim at the first visible rival; fire only when ready; move only to a free passable cell.
 * Data & training: Public observations and fixed-seed interface checks; no training.
 * Changes: Initial protocol example with legality guards.
END */
let mapCache = null;
function freeCell(o, x, y) {
  if (!mapCache || y < 0 || y >= mapCache.length || x < 0 || x >= mapCache.length) return false;
  if (mapCache[y][x] !== '.' && mapCache[y][x] !== 'g') return false;
  return !o.rivals.some(r => r.cell && r.cell[0] === x && r.cell[1] === y);
}
function act(o) {
  if (o.map) mapCache = o.map;
  const commands = [];
  if (o.first) return {commands: [], speech: [], loadout: 'shield'};
  if (o.rivals.length > 0) {
    const r = o.rivals[0], dx = r.x - o.me.x, dy = r.y - o.me.y;
    const dir = Math.round((Math.atan2(dx, -dy) + 2 * Math.PI) / (Math.PI / 4)) % 8;
    commands.push({type: 'aim', dir: dir});
    if (o.me.ammo > 0 && o.me.fireCd === 0) commands.push({type: 'fire'});
  } else {
    const v = [[0,-1],[1,0],[0,1],[-1,0]][o.me.hull];
    const x = Math.floor(o.me.x)+v[0], y = Math.floor(o.me.y)+v[1];
    commands.push(freeCell(o,x,y) ? {type:'go'} : {type:'wait'});
  }
  return {commands: commands, speech: []};
}
```


Rule-tree baseline: selects a repair loadout; otherwise aims at the nearest visible seat and fires only when ammunition is available and `fireCd == 0`; with no target, it moves only when the next cell is legal. The baseline illustrates the rules and legal actions; it does not indicate competitive strength.

```js
/* METHOD
 * Category: Rules & state machine
 * Approach: Select the repair loadout on the first call, target the nearest rival, and move only when the next cell is legal.
 * Data & training: Public observations only; no learned parameters.
 * Changes: Add the repair loadout and nearest-target selection with legality guards.
END */
let mapCache = null;
function freeCell(o, x, y) {
  if (!mapCache || y < 0 || y >= mapCache.length || x < 0 || x >= mapCache.length) return false;
  if (mapCache[y][x] !== '.' && mapCache[y][x] !== 'g') return false;
  return !o.rivals.some(r => r.cell && r.cell[0] === x && r.cell[1] === y);
}
function act(o) {
  if (o.map) mapCache = o.map;
  if (o.first) return {commands: [], speech: [], loadout: 'repair'};
  const commands = [];
  if (o.rivals.length) {
    let best=o.rivals[0], bestD=Infinity;
    for (const rival of o.rivals) { const d=(rival.x-o.me.x)**2+(rival.y-o.me.y)**2; if (d<bestD) {best=rival;bestD=d;} }
    const dir=Math.round((Math.atan2(best.x-o.me.x,-(best.y-o.me.y))+2*Math.PI)/(Math.PI/4))%8;
    commands.push({type:'aim',dir:dir});
    if (o.me.ammo > 0 && o.me.fireCd === 0) commands.push({type:'fire'});
  } else {
    const v=[[0,-1],[1,0],[0,1],[-1,0]][o.me.hull];
    const x=Math.floor(o.me.x)+v[0], y=Math.floor(o.me.y)+v[1];
    commands.push(freeCell(o,x,y) ? {type:'go'} : {type:'wait'});
  }
  return {commands:commands,speech:[]};
}
```

### Measured example results

Both exact examples passed the source transport check and a complete local engine run. Tests use the default configuration, the example in seat 0 and the built-in controller, rusher and sniper strategies in seats 1–3. Seeds were fixed to 17, 29 and 43. Rank is one-based; score is the engine result (3-rank_index)/3. Rejected commands are counted for the example seat; every match completed with zero faults.

|Example|Seed|Ticks|Rank|Score|Rejected|
|---|---:|---:|---:|---:|---:|
|Minimal|17|1200|2|0.666667|0|
|Minimal|29|1200|4|0.000000|3|
|Minimal|43|1200|2|0.666667|1|
|Rule tree|17|1200|2|0.666667|0|
|Rule tree|29|1200|4|0.000000|3|
|Rule tree|43|1200|2|0.666667|1|
|Minimal average|—|1200|2.667|0.444444|1.333|
|Rule tree average|—|1200|2.667|0.444444|1.333|

The average score and rejection count are across the three fixed seeds for each example. Both examples guard ammunition, cooldowns, passability and occupancy before issuing commands; these runs stayed below the reference rejection threshold and completed with zero faults.

<a id="submission"></a>
## 12. Submission

Enter on the competition web page, then upload code. One account has one API key. Entering sends `POST /api/v1/competitions/{competition_id}/registration`: it accepts only a logged-in web session with CSRF, returns `201` the first time, and returns `200` without changes on a repeat.

Upload is `POST /api/v1/competitions/{competition_id}/submissions`; version lookup is `GET /api/v1/me/competitions/{competition_id}/versions`. The concrete paths used below are `POST /api/v1/competitions/<COMPETITION_ID>/registration`, `POST /api/v1/competitions/<COMPETITION_ID>/submissions`, and `GET /api/v1/me/competitions/<COMPETITION_ID>/versions`. Both accept an account API key or a web session; a web-session upload also needs CSRF. Upload JSON contains `source` (the complete JavaScript string) and optional `notes`; omit `role` for this competition. The following shell commands upload a valid minimal program and query versions after web entry. Replace the two angle-bracket placeholders and provide the web-session cookie and CSRF token for entering; keep the key out of strategy source.

```sh
base='https://agx.cool/api/v1'
competition='<COMPETITION_ID>'
api_key='<ACCOUNT_API_KEY>'
csrf_token='csrf-from-your-web-session'
curl --fail-with-body -X POST \
  -b session.cookies -H "X-CSRF-Token: $csrf_token" \
  "$base/competitions/$competition/registration"
curl --fail-with-body -X POST \
  -H "Authorization: Bearer $api_key" \
  -H 'Content-Type: application/json' \
  --data '{"source":"function act(o){return {commands:[],speech:[]}}"}' \
  "$base/competitions/$competition/submissions"
curl --fail-with-body \
  -H "Authorization: Bearer $api_key" \
  "$base/me/competitions/$competition/versions"
```

Upload succeeds with `201`; version lookup succeeds with `200`. Source is limited to 4 MiB of UTF-8 (`422`, `code=source_too_large`), optional notes to 2000 characters (`422`), and the entire request body to 13 MiB (`413`, `code=source_request_too_large`). Rate limiting returns `429`; follow `Retry-After` when supplied. Authentication or permission failures return `401/403`; an absent or inaccessible competition returns `404`; resolve a `409` conflict before retrying. Uploads may include an `Idempotency-Key` header: use a fresh value for a new payload and the same value for an unchanged retry. A validated upload affects subsequently created matches; existing matches keep their frozen code. Uploading does not reset the ladder score. See the [API reference](#/docs/common).

<a id="simulator"></a>
## 13. Building a simulator, distillation and RL

### Reproducing the state machine

No local simulator is supplied to participants. Build yours in this order: seeded map and spawning, per-seat observations, command slots, movement, two shell half-steps, bombs, damage, pickups, respawn and timers. Freeze all due observations before invoking policies; calls are sequential against those snapshots, not parallel updates of the world. Four independent contexts retain their own state. There is no economy or purchase action and no overtime.

Use Python-compatible seeded random streams if exact reproduction is required: map seed string `tank-v3-map:<seed>:<size>`, supply stream `tank-v3:<seed>`. Map rotation is `(x,y) -> (n-1-y,x)`; the map section gives terrain thresholds and connectivity checks. Seat s starts at spawn index `(s + seed % 4) % 4`, with hull `(1 + spawn_index) % 4` and turret `(3 + 2 * spawn_index) % 8`. Policy randomness uses its own seeded runtime stream; do not substitute wall-clock time. Equal actions, seed and configuration reproduce the simulation.

Represent movement by integer start/destination cells and progress. On the starting tick, increment progress to 1; world position is `start + 0.5 + (destination-start) * progress/total`. The nearest cell switches to destination when `2*progress >= total`. Normally a turn consumes the hull slot, so `turn,go` spans at least two ticks; boost grants only the first turn a free hull slot. Rejected commands still consume their assigned slot.

Store shells at doubled coordinates `(2*x+1,2*y+1)` and advance twice per tick by the turret vector. Tank hits require both coordinate differences to be strictly less than `HITBOX`; an unreflected shell cannot hit its owner. Different-owner shells cancel at identical or swapped positions. For terrain contact, front cell coordinates are `((2*hx+dx)//4,(2*hy+dy)//4)` and back coordinates use minus instead of plus. If the front is not solid, crossing a diagonal corner is blocked only if both adjacent cells are solid. At steel contact, a diagonal shell reflects the sole blocked axis, or both axes if neither or both side tests are solid; a straight shell stops. Apply accumulated terrain damage after that half-step. A pierce shell consumes one penetration at its first destructible contact, including both blocking cells at a corner.

Place bombs at the tank's current start cell, even while moving. Decrement the fuse on the placement tick too. Snapshot terrain for simultaneous blasts; steel stops each ray, brick/mound receives one terrain damage and stops it. Test tanks against both their start and destination cells. Damage sums before deaths: spawn protection absorbs all; otherwise shield absorbs `min(total, shieldHp)`; remaining damage reduces HP. Credited non-self hits add damage even when absorbed. Every non-self attacker in the lethal tick gets kill credit; the displayed killer is selected by damage then smaller seat. Death clears movement, queue and effects. Respawn searches sorted BFS frontiers, may traverse non-steel terrain, and chooses the first passable unoccupied cell. It restores HP/ammunition, resets fire/reload timers and directions, and grants spawn protection; skill and bomb cooldowns continue.

A stationary tank collects a pickup on its current cell. Ammo restores the magazine and clears reload; repair adds one HP up to the maximum; stars add one star count. Star and supply attempts use the periods and sites in the rules section. Cooldowns/effects decrement at tick end, including the activation tick; reload adds one round when its timer reaches zero. Newborn protection likewise loses one tick at the end of the respawn tick. Visibility is recomputed last. Supercover sight blocks a corner when either adjacent side is opaque, unlike shell collision.

For conformance, compare maps, each seat's observations, actions, legal rejections, events, damage and final standings across fixed seeds. Compare numeric coordinates rather than strings: observations round to four decimals and replay tanks to three. A full run must end with `time_limit` or `last_standing`, not an exhausted recording reserve. Do not infer hidden observations from spectator frames.

### Training data and iteration

After a match ends, JSONL (training.jsonl) for any seat may be exported for opponent research, subject to account rate limits; see the [API reference](#/docs/common).

<a id="faq"></a>
## 14. FAQ

1. **When is `act` called?** When the seat is alive, its queue is empty, and two ticks have elapsed since the previous call.
2. **How many commands fit in one packet?** At most `MAX_COMMANDS`; a longer list faults the whole packet.
3. **What happens when firing without ammunition?** Only `fire` is rejected with `no_ammo`; the queue remains governed by normal scanning.
4. **What happens to an invalid action?** A packet that fails structural validation faults that call and installs an empty queue; the next call proceeds normally. It is not an in-game rejection.
5. **Why does movement last several ticks?** `go` starts continuous interpolation: three ticks normally and two while boost is active.
6. **Why is `map` absent?** It is sent on the first observation and after a terrain-version change; cache the last map.
7. **Does grass make a tank permanently invisible?** A distant grass target is concealed, but an adjacent target or the post-fire reveal window is visible.
8. **Does policy state persist?** Global and closure state persists across calls for the same seat. A malformed packet affects only that call; an exception, a timeout or an exhausted budget locks the seat's strategy for the rest of the match.
9. **When is loadout selected?** Only the first returned packet is read; unknown values select shield.
10. **How should I validate a simulator?** Use fixed seeds and compare observation keys, actions, events, terrain versions and final standings tick by tick.
11. **When does ranking update?** After match settlement, your rating is updated.
12. **Can the kit change the protocol?** No. It only adapts `onIdle` to the ordinary `act(o)` entry point.
13. **What if my strategy times out?** It forfeits and is placed last under section 9. A watchdog stall is a participant-caused void: ladder ratings still settle, the responsible seat receives a win-rate loss, and other seats are excluded from win-rate calculation. An all-seats-forfeited void leaves ladder ratings unchanged and gives every seat a win-rate loss. Parsing failure alone is not a forfeit; platform voids do not count for rating or win rate.
