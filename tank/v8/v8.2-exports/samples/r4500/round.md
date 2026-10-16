# Round 4500 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 6.205e-04. entropy 0.0060.

Partition: 5 7 2 0 / 4 6 3 1

PPO: 0:0.022 1:-0.000 2:-0.029 3:-0.069 4:-0.139 5:0.019 6:0.045 7:-0.201

Reward terms, mean per network seat: dense +3.31, taken_out -18.08, place -12.50, idle -6.56, star_denied -1.22, total -35.04, idle windows 13.1.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 991493208  ended tick 1200

5/shield P3 4 (k0 s0 L2 d1) | 7/shield P1 12 (k2 s0 L3 d0) | 2/pierce P2 6 (k0 s0 L3 d0) | 0/shield P4 4 (k0 s0 L2 d1)

m1 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 free | shield | P3 | 4 | 0 | 0 | 2 | 1 | 0 | 2 | True | 7 | -96.59 |
| 1 | 7 net 7 free | shield | P1 | 12 | 2 | 0 | 3 | 0 | 0 | 3 | True | 3 | 54.50 |
| 2 | 2 net 2 locked | pierce | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 23 | -11.50 |
| 3 | 0 net 0 locked | shield | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 17 | -88.04 |

Highlights:
- t456 died bot 5 (seat 0) lives left 2
- t456 kill bot 7 (seat 1) → bot 5 (seat 0)
- t802 died bot 0 (seat 3) lives left 2
- t802 kill bot 7 (seat 1) → bot 0 (seat 3)

## Match 2  seed 725909850  ended tick 1200

4/shield P3 4 (k0 s0 L2 d1) | 6/shield P4 4 (k0 s0 L2 d1) | 3/cloak P1 33 (k1 s12 L3 d0) | 1/boost P2 8 (k0 s1 L3 d0)

m2 tally  kills=1 deaths=2 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 4 net 4 free | shield | P3 | 4 | 0 | 0 | 2 | 1 | 0 | 2 | True | 21 | -101.03 |
| 1 | 6 net 6 free | shield | P4 | 4 | 0 | 0 | 2 | 1 | 1 | 2 | True | 14 | -102.45 |
| 2 | 3 net 3 locked | cloak | P1 | 33 | 1 | 12 | 3 | 0 | 0 | 3 | True | 3 | 75.25 |
| 3 | 1 net 1 locked | boost | P2 | 8 | 0 | 1 | 3 | 0 | 0 | 2 | True | 17 | -10.50 |

Highlights:
- t335 star bot 1 (seat 3)
- t346 star bot 3 (seat 2)
- t392 star bot 3 (seat 2)
- t436 star bot 3 (seat 2)
- t465 star bot 3 (seat 2)
- t487 died bot 6 (seat 1) lives left 2 (own_bomb)
- t491 star bot 3 (seat 2)
- t548 star bot 3 (seat 2)
- t614 star bot 3 (seat 2)
- t635 died bot 4 (seat 0) lives left 2
- t635 kill bot 3 (seat 2) → bot 4 (seat 0)
- later star pickups omitted (kept the first 8)
