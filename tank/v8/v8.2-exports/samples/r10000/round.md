# Round 10000 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 1.000e-04. entropy 0.0010.

Partition: 0 4 3 7 / 6 5 2 1

PPO: 0:0.003 1:-0.190 2:-0.013 3:0.013 4:0.016 5:-0.545 6:0.469 7:-0.141

Reward terms, mean per network seat: dense +5.31, taken_out -31.13, place -12.50, idle -4.81, star_denied -1.69, total -44.82, idle windows 9.6.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 662234383  ended tick 1200

0/shield P1 24 (k0 s10 L2 d1) | 4/shield P4 9 (k1 s0 L3 d0) | 3/cloak P2 14 (k0 s5 L2 d1) | 7/shield P3 13 (k1 s2 L3 d0)

m1 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 locked | shield | P1 | 24 | 0 | 10 | 2 | 1 | 0 | 3 | True | 4 | 25.98 |
| 1 | 4 net 4 free | shield | P4 | 9 | 1 | 0 | 3 | 0 | 0 | 1 | True | 12 | -68.25 |
| 2 | 3 net 3 locked | cloak | P2 | 14 | 0 | 5 | 2 | 1 | 0 | 2 | True | 6 | -11.89 |
| 3 | 7 net 7 free | shield | P3 | 13 | 1 | 2 | 3 | 0 | 0 | 3 | True | 5 | -39.25 |

Highlights:
- t144 star bot 7 (seat 3)
- t328 star bot 0 (seat 0)
- t354 star bot 3 (seat 2)
- t361 star bot 0 (seat 0)
- t402 star bot 3 (seat 2)
- t414 star bot 0 (seat 0)
- t534 died bot 0 (seat 0) lives left 2
- t534 kill bot 4 (seat 1) → bot 0 (seat 0)
- t561 star bot 3 (seat 2)
- t613 star bot 3 (seat 2)
- t1042 died bot 3 (seat 2) lives left 2
- t1042 kill bot 7 (seat 3) → bot 3 (seat 2)
- later star pickups omitted (kept the first 8)

## Match 2  seed 590562980  ended tick 1200

6/shield P2 10 (k2 s0 L2 d1) | 5/boost P1 12 (k2 s0 L3 d0) | 2/pierce P3 7 (k1 s0 L2 d1) | 1/boost P4 2 (k0 s1 L0 d3)

m2 tally  kills=5 deaths=5 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 6 net 6 free | shield | P2 | 10 | 2 | 0 | 2 | 1 | 0 | 2 | True | 14 | -46.86 |
| 1 | 5 net 5 free | boost | P1 | 12 | 2 | 0 | 3 | 0 | 0 | 2 | True | 14 | 48.25 |
| 2 | 2 net 2 locked | pierce | P3 | 7 | 1 | 0 | 2 | 1 | 0 | 1 | True | 16 | -84.20 |
| 3 | 1 net 1 locked | boost | P4 | 2 | 0 | 1 | 0 | 3 | 0 | 0 | False | 6 | -182.34 |

Highlights:
- t126 star bot 1 (seat 3)
- t236 died bot 1 (seat 3) lives left 2
- t236 kill bot 2 (seat 2) → bot 1 (seat 3)
- t358 died bot 6 (seat 0) lives left 2
- t358 kill bot 5 (seat 1) → bot 6 (seat 0)
- t507 died bot 1 (seat 3) lives left 1
- t507 kill bot 6 (seat 0) → bot 1 (seat 3)
- t603 died bot 2 (seat 2) lives left 2
- t603 kill bot 5 (seat 1) → bot 2 (seat 2)
- t739 died bot 1 (seat 3) lives left 0
- t739 kill bot 6 (seat 0) → bot 1 (seat 3)
