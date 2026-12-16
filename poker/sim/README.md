# Cash-game Hold'em simulator

Multiplayer no-limit Texas Hold'em for one cash table, scoped to AGX Cool
`poker-4-cash` / `rsi-poker-4.1`. This package deals, bets, shows down, and
settles. It does not train a policy.

`poker/runscript.js` is untouched. Nothing here imports `poker.v8`, `poker.v9`,
`poker.v10`, or the shipping runscript.

The notes on other engines and papers are in [REFERENCE.md](REFERENCE.md).

## Constants

| Rule | Value |
|---|---|
| Small blind | 100 |
| Big blind | 200 |
| Starting chips | 10000, refilled at the start of every hand |
| Ante | none |
| Raise cap | none |

`poker/v8/DESIGN.md` and `poker/v8/poker.py` / `poker/v10/poker.py` describe the
same competition as blinds 50/100 with the same 10000 refill, so 10000 is 100
big blinds there. `docs/poker/INTENT_v10_rnn_constant_fold.md` also treats 1
big blind as 100 chips. This simulator follows Jacky's 100/200 and 10000
constants by default. 10000 chips is 50 big blinds here. The published
rules (agx.cool `/docs/poker.en.md`, section 1 and the constants table) are
50/100 with the 10000 refill, so `CashTable(blinds=(50, 100))` and
`Hand(..., blinds=(50, 100))` play that level; the default is unchanged.

`docs/poker/traces/README.md` says `main` does not store match dumps. Deal
order and the absence of a burn card are taken from the in-repo engines, not
from a platform packet.

## Table

The live table is 6-max: BTN, SB, BB, UTG, HJ, CO. `CashTable` also accepts 4
or 5 seats, the research-only shapes already present in the in-repo engines.
Heads-up and 3-max tables are rejected. A hand that becomes heads-up keeps the
same blind seats.

The button starts at `first_button` (default 0) and moves one seat left after
each hand. SB is the next seat, BB the seat after that. Preflop action starts
at the seat after the BB. Later streets start at the first still-live seat
after the button.

Each seat is dealt two hole cards, seat 0 first, both cards before the next
seat. The flop is three cards, then the turn, then the river. There is no
burn. A scripted `deck` is that same order, first element first. It does not
draw from the table RNG.

Cards use the in-repo encoding: rank `card % 13` in `23456789TJQKA`, suit
`card // 13` in `shdc`, strings such as `As`.

## Betting

Legal verbs, in order:

- facing a bet: `fold`, `call`, then `raise` when a sized raise exists, then `allin` when the seat still has chips
- no bet to face: `check`, then `bet` when a sized bet exists, then `allin`

`fold` exists only when `toCall > 0`. `check` and `call` are mutually exclusive.
`bet` and `raise` `to` is the street total, not the added chips. A missing `to`
on a legal sized action uses `minRaiseTo`. A legal sized `to` outside
`[minRaiseTo, maxRaiseTo)` is clamped into that interval and the pre-clamp
number is discarded. `to` on `fold`, `check`, `call`, and `allin` is ignored.

The opening minimum is one big blind. A full raise is the current street bet
plus the last full raise, which starts at the big blind each street. A sized
action is offered only when an integer total exists strictly below all-in. A
pure shove is `allin` only, and `canRaise` is false. The in-repo engines' class
mask uses that same cutoff. Their `legal` string list can still name `raise`
in the pure-shove spot; this view does not.

An all-in that only matches the current bet is logged as `call` and does not
reopen. An all-in that raises the street total is logged as `allin`. If the
increase is smaller than the previous full raise, players who already acted
must still respond, and they may fold, call, or shove, but they are not
offered a sized raise. An increase at least that large reopens sized raises.
A seat with `canRaise` false can still choose `allin`, and a shove above the
current bet is applied as a wager increase. That is the in-repo engine's rule.

An illegal verb, or an action from the wrong seat, raises `IllegalAction` and
leaves the hand unchanged. The in-repo engine instead substitutes check/call
or fold, counts a fault, and asserts that the fault count is zero at the end
of the hand.

`Hand` will post a blind of only the chips that seat has, so a test stack
below the blind becomes all-in for the blind. The in-repo `put` raises if the
requested blind exceeds the stack. `CashTable.start_hand` always refills to
10000 and does not accept a stack list, so the short-blind path is the `Hand`
test hook.

## Pots and showdown

`pot` is the sum of chips invested, including the current bets and any
uncalled portion still to be returned. During a hand, `stack + invested`
equals that seat's starting chips. The payout is reported as `delta`
(chips returned minus chips invested) and is not pushed back into `stack`.
The next hand refills. Deltas sum to zero.

Side pots are contribution layers. A layer's amount is `(level - previous) *
contributors`. Folded seats are not eligible. A tied layer splits equally. A
remainder chip goes to the tied winner nearest the left of the button, then
onward in that order: winners are sorted by `(seat - button - 1) % seats`.
The remainder is applied per layer. Uncalled chips return as a layer whose
only eligible seat is the bettor. If a layer somehow has no eligible seat, it
is paid to the live seat with the most invested. A well-formed hand does not
hit that fallback; it is the in-repo engine's defensive branch.

If only one seat remains, the hand ends without dealing further board cards
and the remaining chips are awarded. If two or more seats remain and no one
still has a decision, the rest of the board is dealt and the best five-card
hand wins. Ranking enumerates every five-card subset. Category order is
straight flush, quads, full house, flush, straight, trips, two pair, one pair,
high card. A wheel's high card is the five. Suits do not break ties.

## Observations

`observation(seat)` is that seat's information. A new dict is returned on
every call. It contains:

- table size, this seat, street, button, pot, blinds, and `startingStack` (always 10000)
- this seat's hole cards, stack, street bet, invested chips, and position
- board cards already dealt
- every seat's public stack, bet, invested chips, state (`in`, `allin`, `folded`), and position
- the public action history, each entry `{seat, street, type, to}`
- `toAct`, `toCall`, `minRaiseTo`, `maxRaiseTo`, `canRaise`, `legal`, and `status`

`CashTable.observation` adds `hand`, the 1-based hand number in the session.

After the hand, the same view adds `shown` and `delta`. `shown` lists hole
cards of seats that did not fold. Folded cards stay out of every other seat's
view and out of `result()`. The folder still sees their own cards in
`me.cards`. A fold-out has an empty `shown` list.

The view does not contain the deck, undealt board cards, other seats' hole
cards, the RNG seed, or anyone's private action. A previous hand's cards,
actions, and deltas are absent, and the refill means a previous result cannot
be read off the next stack. `repr` of `Hand` and `CashTable` omits cards and
the seed.

`operator_record()` is the operator log: every hole, the remaining deck in
deal order, stacks, and, on `CashTable`, the seed and a copy of the RNG
state. It is not a player observation.

`legal_actions(seat)` returns structured actions for the current actor:
`{type, minTo, maxTo}` for a sized bet or raise (`maxTo` is the largest
non-all-in total), `{type, to}` for `call` and `allin`, and `{type}` for
`check` and `fold`.

## Use

From the repository root, with the standard library only:

```python
from poker.sim import CashTable

table = CashTable(seats=6, seed=0)
table.start_hand()
while table.to_act is not None:
    seat = table.to_act
    view = table.observation(seat)
    action = {"type": view["legal"][0]}
    if action["type"] in ("bet", "raise"):
        action["to"] = view["minRaiseTo"]
    table.act(seat, action)
result = table.result()
```

`Hand(seats, button, rng, starting_stacks=None, deck=None)` is one hand.
`starting_stacks` is a one-hand override for side-pot tests. `CashTable` does
not accept it.

The shuffle is an explicit Fisher-Yates on that instance's `random.Random`.
It is deterministic for a given CPython `random.Random` and seed. It is not a
model of the platform shuffler, and it is not claimed to match
`random.Random.shuffle` bit for bit.

## Tests

```bash
python3 -m unittest poker.sim.test_holdem
```

The suite covers the 10000 refill, blinds 100/200, legal actions, clamping,
all-in calls, short all-ins, side pots, odd chips, showdown, hand reset, and
the information boundary. A player view fails the leak checks when it carries
a hidden card as a value or a key. The operator record is allowed to contain
the full deck.

## Left out

No training loop, CFR, MCCFR, distillation, blueprint, policy network, feature
encoder, reward shaping, or G-gate. No card or betting abstraction. No ante,
straddle, burn card, or chip carry. No 2-max or 3-max table. No change to
`poker/runscript.js` or `docs/poker/MODEL.md`.
