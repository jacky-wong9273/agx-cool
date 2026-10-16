# Round 7360 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 2.461e-04. entropy 0.0034.

Partition: 6 3 2 7 / 5 1 4 0

PPO: 0:0.025 1:0.029 2:-0.022 3:-0.101 4:0.026 5:0.087 6:0.322 7:-0.545

Reward terms, mean per network seat: dense +4.44, taken_out -17.20, place -12.50, idle -4.19, star_denied -1.59, total -31.04, idle windows 8.4.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 168608113  ended tick 1200

6/shield P3 10 (k2 s0 L2 d1) | 3/cloak P4 4 (k0 s0 L2 d1) | 2/pierce P2 12 (k0 s4 L2 d1) | 7/shield P1 17 (k1 s4 L3 d0)

m1 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 6 net 6 free | shield | P3 | 10 | 2 | 0 | 2 | 1 | 0 | 3 | True | 9 | -68.70 |
| 1 | 3 net 3 locked | cloak | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 2 | True | 9 | -111.16 |
| 2 | 2 net 2 locked | pierce | P2 | 12 | 0 | 4 | 2 | 1 | 0 | 3 | True | 5 | -0.09 |
| 3 | 7 net 7 free | shield | P1 | 17 | 1 | 4 | 3 | 0 | 0 | 1 | True | 2 | 58.00 |

Highlights:
- t250 star bot 7 (seat 3)
- t319 star bot 7 (seat 3)
- t344 star bot 7 (seat 3)
- t397 died bot 3 (seat 1) lives left 2
- t397 kill bot 6 (seat 0) → bot 3 (seat 1)
- t401 star bot 7 (seat 3)
- t520 star bot 2 (seat 2)
- t572 star bot 2 (seat 2)
- t614 star bot 2 (seat 2)
- t656 star bot 2 (seat 2)
- t838 died bot 6 (seat 0) lives left 2
- t838 kill bot 7 (seat 3) → bot 6 (seat 0)
- t1167 died bot 2 (seat 2) lives left 2
- t1167 kill bot 6 (seat 0) → bot 2 (seat 2)

## Match 2  seed 425796812  ended tick 1200

5/shield P2 14 (k0 s5 L2 d1) | 1/boost P4 4 (k0 s0 L2 d1) | 4/shield P3 6 (k0 s0 L3 d0) | 0/shield P1 20 (k2 s4 L3 d0)

m2 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 free | shield | P2 | 14 | 0 | 5 | 2 | 1 | 0 | 1 | True | 6 | -32.05 |
| 1 | 1 net 1 locked | boost | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 2 | True | 19 | -104.35 |
| 2 | 4 net 4 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 12 | -48.75 |
| 3 | 0 net 0 locked | shield | P1 | 20 | 2 | 4 | 3 | 0 | 0 | 2 | True | 5 | 58.75 |

Highlights:
- t354 star bot 0 (seat 3)
- t422 star bot 0 (seat 3)
- t496 star bot 5 (seat 0)
- t569 star bot 5 (seat 0)
- t641 died bot 5 (seat 0) lives left 2
- t641 kill bot 0 (seat 3) → bot 5 (seat 0)
- t748 died bot 1 (seat 1) lives left 2
- t748 kill bot 0 (seat 3) → bot 1 (seat 1)
- t1091 star bot 5 (seat 0)
- t1112 star bot 5 (seat 0)
- t1134 star bot 0 (seat 3)
- t1171 star bot 0 (seat 3)
- later star pickups omitted (kept the first 8)
