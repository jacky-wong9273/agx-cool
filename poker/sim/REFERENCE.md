# References for the cash-game simulator

This note records what was read while building `poker.sim`, what each source
offers, where it is a poor fit, and which pieces this simulator uses. It is a
design note for a dealing and betting engine. It does not implement a trainer,
does not reproduce a named poker agent, and does not treat a published result
as a strategy.

Sources were read in November 2026. Where a page was not opened, or a current
tree was not re-run, the note says so.

## Platform rules in this repository

`docs/poker/MODEL.md` identifies the competition as `poker-4-cash`, id
`b70f410e-2e0b-5136-8883-2e81f340cb7e`, rules `rsi-poker-4.1`. The shipping
entrypoint is `act(view)` in `poker/runscript.js`. The contract locks recorded
there are: always return `{type}`; a raise uses the key `to` only; emit
`allin`; the mask follows `legal`. This simulator's action objects use that
vocabulary. The runscript itself was not edited and was not used as the rules
source. It is a large inlined network.

`poker/v8/DESIGN.md` and the module docstring of `poker/v8/poker.py` describe
classical 6-max, blinds 50/100, no ante, and a hard reset to 10000 at every
hand. `docs/poker/INTENT_v10_rnn_constant_fold.md` likewise treats one big
blind as 100 chips. Jacky's brief for this simulator is blinds 100/200 and the
same 10000 refill. The conflict is real. This simulator follows 100/200 and
10000 by default, so the refill is 50 big blinds. An opt-in `blinds=(50, 100)`
argument plays the published level (100 big blinds); see the README.

The betting, dealing, and settlement rules that do not fight those constants
are taken from `poker/v8/poker.py` and the matching `poker/v10/poker.py`
engine:

- seats 4, 5, or 6, with 6-max as the live table and 4- and 5-seat tables marked research-only
- positions BTN, SB, BB, then UTG, HJ, CO as the seat count allows
- two hole cards per seat, then three flop cards, one turn, one river, with no burn card in that code
- street totals, a minimum full raise of the current bet plus the last full raise, and no raise-count cap
- all-in legal while chips remain, including when a sized raise is masked off
- an all-in that only matches the current bet logged as a call
- a short all-in that does not reopen a sized raise
- side pots by contribution level, with a remainder chip ordered by `(seat - button - 1) % n`
- `stack + invested` conserved until settlement, and the result reported as a zero-sum delta

`docs/poker/traces/README.md` says `main` does not store match dumps. Burn
cards, the platform shuffle, and the odd-chip rule were therefore not
re-checked against a live packet. The odd-chip order and the lack of a burn
are the in-repo engine's behavior.

Two engine differences are deliberate. The in-repo `legal` list can name
`raise` when the only legal total is an all-in, while the class mask turns
that class off and `decode_action` then faults it. This simulator omits the
sized verb in that spot and sets `canRaise` false. The in-repo engine
substitutes check/call or fold for an illegal action and counts a fault. This
simulator raises `IllegalAction` and does not change the hand. A `Hand` whose
test stack is below the blind posts only the chips it has. The in-repo `put`
raises if the blind exceeds the stack. `CashTable` never uses that short stack.

## OpenSpiel

Marc Lanctot and colleagues, "OpenSpiel: A Framework for Reinforcement
Learning in Games," arXiv:1908.09453, 2019.
<https://arxiv.org/abs/1908.09453>. The repository
<https://github.com/google-deepmind/open_spiel> is Apache-2.0.

The paper is a framework overview. It defines perfect and imperfect
information, perfect recall, and an observation as a partial view of an
information state. In the poker paragraph reviewed, the histories that share an information
state only differ in the chance outcomes that correspond to the opponent's
private cards. The API separates a game state from an observer.
`IIGObservationType` takes public information, a perfect-recall flag, and
private information of `SINGLE_PLAYER`, `ALL_PLAYERS`, or `NONE`
(<https://openspiel.readthedocs.io/en/latest/api_reference/game_make_observer.html>,
and the bindings in `open_spiel/python/pybind11/pyspiel.cc`). `universal_poker`
wraps ACPC poker.

GitHub issue 243, comment by Finbarr Timbers on 18 June 2020, says the
Universal Poker observation includes the pot size and omits the betting
sequence, and describes that as imperfect recall
(<https://github.com/deepmind/open_spiel/issues/243>). GitHub issue 1033,
opened 10 March 2023 by VitamintK, reports that with
`bettingAbstraction: fullgame` the information-state tensor still collapsed
bets of different sizes onto the same raise bits
(<https://github.com/google-deepmind/open_spiel/issues/1033>). The issue page
was closed when reviewed. Current master was not re-run, so this note does not
claim the tensor still behaves that way. The ACPC protocol manual was not
reviewed separately.

Used: the split between a full state and a per-seat observation, and perfect
recall of the exact action sizes. Left out: wrapping OpenSpiel, betting or
card abstraction, and an observation that keeps only the pot.

## PokerKit

Juho Kim, "PokerKit: A Comprehensive Python Library for Fine-Grained
Multi-Variant Poker Game Simulations," IEEE Transactions on Games, vol. 17,
no. 1, pp. 32–39, 2025, doi 10.1109/TG.2023.3325637. The README bibtex is the
source of that citation. An earlier preprint is arXiv:2308.07327
(<https://arxiv.org/abs/2308.07327>). The library
(<https://github.com/uoftcprg/pokerkit>) is MIT. Its README and `setup.py`
`python_requires` say Python 3.11 or newer. Version 0.7.7 was the `setup.py`
version when reviewed.

PokerKit models many variants as phases: antes, blinds, burns, hole dealing,
betting, board dealing, show-or-muck, and chip movement. `State.pots` yields
the main pot and then side pots, each with an amount and the player indices
still eligible (see `pokerkit/state.py` and the simulation docs at
<https://pokerkit.readthedocs.io/en/stable/simulation.html>). Callers step the
phases themselves or turn on automation.

Used: the idea of an explicit side-pot object, and a player view that is not
the whole state. Left out: the dependency, the burn and ante phases, and the
show-or-muck phase. This table's rules are fixed by the in-repo engine plus
the 100/200 and 10000 constants. PokerKit's phase list is a broader casino
model than that engine.

## RLCard

Daochen Zha and colleagues, "RLCard: A Toolkit for Reinforcement Learning in
Card Games," IJCAI, 2020. arXiv:1910.04376
(<https://arxiv.org/abs/1910.04376>). The repository
(<https://github.com/datamllab/rlcard>) is MIT and states Python 3.6 or newer.

The paper estimates environment size by information-set count and says a state
is what one player can observe. The no-limit Hold'em environment on current
master (`rlcard/envs/nolimitholdem.py`, reviewed November 2026) defaults to two
players and 100 chips each. Its observation is length 54: 52 card indicators
for the acting player's hand plus public cards, then that player's chips, then
`max` of the chip vector. `get_perfect_information()` is a separate call and
returns every seat's hole cards. The games page
(<https://rlcard.org/games.html>) lists six actions: fold, check, call, raise
half pot, raise pot, and all-in. That page's table labels the last two
observation entries as "chips of player 1" and "chips of player 2", which is
a different wording from the implementation's own chips and max chips. Both
were read; the code is the one described as the implementation.

Used: keeping a player observation separate from a perfect-information dump.
Left out: the two-player default, the 100-chip stacks, the six abstract
actions, and the 54-dimensional observation, which does not encode the betting
sequence. This simulator's observation keeps the full public history and exact
street totals.

## DeepStack

Matej Moravčík and colleagues, "DeepStack: Expert-level artificial intelligence
in heads-up no-limit poker," Science, 2017, doi 10.1126/science.aam6960. A
preprint is arXiv:1701.01724. The arXiv HTML reviewed says the state splits
into private hands and a public state of face-up cards plus the betting
sequence, and that the public states form a public tree.

The paper is about heads-up continual re-solving with learned values. This
simulator uses only the public/private split: the observation carries the
dealt board, the betting sequence, and the acting seat's own cards. It does
not implement re-solving or a value network, and it does not claim the
exploitability result. The experiment is heads-up; this table is 4- to 6-max.

## Libratus

Noam Brown and Tuomas Sandholm, "Superhuman AI for heads-up no-limit poker:
Libratus beats top professionals," Science, 2018, doi
10.1126/science.aao1733. The Science page reviewed describes three modules: a
blueprint computed in an abstraction, nested subgame solving when play reaches
a later subgame or an opponent chooses a bet outside the abstraction, and a
self-improver that fills blueprint branches the opponents actually use.

The relevant engine point is that an off-tree bet is a real action with a real
size. This simulator stores every public action with its street total. It does
not build a blueprint, run nested search, or abstract the bet sizes. The
published match is heads-up.

## Pluribus

Noam Brown and Tuomas Sandholm, "Superhuman AI for multiplayer poker,"
Science, 2019, doi 10.1126/science.aay2400. The supplement reviewed is
<https://noambrown.com/papers/19-Science-Superhuman_Supp.pdf>.

The supplement's rules section says each player starts each hand with $10,000,
blinds are $50 and $100, there are four betting rounds, the first raise on a
round must be at least $100, and a later raise must be at least the previous
raise and at most the remaining stack. The first round starts with player 3.
Later rounds start with player 1 when that player is still in the hand. Two
private cards are dealt, then three community cards, then one, then one. A
last remaining player takes the pot. Otherwise the best five-card hand wins,
and a tie splits the pot equally. The button rotates. That section does not
mention a burn card or an odd-chip remainder. The $10,000 reset and $50/$100
blinds match this repository's platform notes and differ from the 100/200
blinds used here. The six-player reset-each-hand shape is background for the
table size and the per-hand refill. The blind size in this simulator is
Jacky's 100/200.

The Science article reviewed says that, for six-player poker, the authors'
goal is an AI that empirically defeats human opponents, and that the
algorithms used to construct Pluribus are not guaranteed to converge to a Nash
equilibrium outside two-player zero-sum games. That is a statement about their
experiment. This simulator does not compute a strategy and does not claim an
equilibrium.

Pluribus uses information abstraction, which buckets information sets, and
action abstraction, which keeps a few bet sizes. Both are left out. The
observation here is the unabstracted information available to one seat: own
hole cards, dealt board, public bets with exact sizes, and public stacks.
Blueprint training, linear MCCFR, and depth-limited search are left out.

## MCCFR and information sets

Marc Lanctot, Kevin Waugh, Martin Zinkevich, and Michael Bowling, "Monte Carlo
Sampling for Regret Minimization in Extensive Games," Advances in Neural
Information Processing Systems 22, pp. 1078–1086, 2009.
<https://proceedings.neurips.cc/paper_files/paper/2009/hash/00411460f7c92d2124a67ea0f4cb5f85-Abstract.html>.
Bowling's publication list notes an errata in the original proceedings version
(<https://bowlingmh.github.io/publications/b2hd-09nips-mccfr-w-trws.html>).

The abstract describes outcome sampling and external sampling as Monte Carlo
variants of counterfactual regret minimization, and says they have bounded
regret with high probability in the setting of that paper. The 2007 CFR paper
(Zinkevich, Johanson, Bowling, Piccione) was not reopened; it is named here
only because the MCCFR abstract presents CFR as the parent method.

This simulator does not run MCCFR. The sampling paper is relevant only as a
reminder that an information set is a set of histories one player cannot tell
apart. Combined with the OpenSpiel poker paragraph above, the observation for
a seat is own hole cards, the board already dealt, and the public betting
record. Other hole cards and the undealt deck are exactly the hidden chance
outcomes that make several full histories share that observation.

## Hand evaluation

Cactus Kev's writeup, <http://www.suffe.cool/poker/evaluator.html>, collapses
the 2,598,960 five-card combinations to 7,462 distinct ranks and uses flush
and unique-rank lookups plus a prime-rank product with binary search. The same
page reports Paul Senzee's perfect-hash replacement for that search and a
claimed 2.7× speedup. Senzee's note is
<http://senzee.blogspot.com/2006/06/some-perfect-hash.html>. A five-card
evaluator ranks a seven-card Hold'em hand by scoring all 21 five-card subsets.

Luís Filipe Teófilo, Luís Paulo Reis, and Henrique Lopes Cardoso, "Computing
Card Probabilities in Texas Hold'em," PDF at
<https://repositorio-aberto.up.pt/bitstream/10216/67093/2/69172.pdf>. The pages
reviewed do not print a venue or a year, so none is assigned here. The survey
describes Cactus Kev, Senzee's five-card and seven-card tables, and the Two
Plus Two evaluator as a chained lookup of 32,487,834 entries and about 130 MB,
supporting five, six, and seven cards. This review did not re-download the
original Two Plus Two archive or rebuild that table. The PDF's reference list
cites D. Billings, A. Davidson, J. Schaeffer, and D. Szafron, "The challenge of
poker," Artificial Intelligence, vol. 134, no. 1–2, pp. 201–240, 2002. That
paper was not read for this note.

OMPEval (<https://github.com/zekyll/OMPEval>) documents a perfect-hash
evaluator, about 200 kB of tables, for hands of 0 to 7 cards. Its license was
not re-checked in this pass.

These are speed techniques. `poker.sim.cards.evaluate` ranks the 21 subsets
directly, compares category and kickers, and has no table and no third-party
package. The choice is auditability and a zero-dependency tree, not a claim
about throughput.

## What this simulator uses, and what it leaves out

Used:

- a full hand state separate from a per-seat observation
- perfect recall of public actions at their exact street totals
- explicit side-pot layers and a documented odd-chip order
- a direct five-card ranking of the seven cards known at showdown
- a refill to a fixed stack at each hand, which is also the in-repo session rule, with Jacky's blind size

Left out:

- CFR, MCCFR, distillation, blueprint construction, search, value networks, and any policy trainer
- card abstraction and betting abstraction
- an observation that keeps only the pot
- OpenSpiel, PokerKit, RLCard, and lookup-table evaluators as dependencies
- burn cards, antes, straddles, and chip carry
- a claim that any strategy, including one that might later train against this engine, is a Nash equilibrium
