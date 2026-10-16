# Round 5660 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 4.574e-04. entropy 0.0049.

Partition: 1 2 7 6 / 4 0 3 5

PPO: 0:0.032 1:-0.112 2:0.080 3:0.011 4:0.328 5:-0.155 6:-0.478 7:0.029

Reward terms, mean per network seat: dense +2.38, taken_out -14.33, place -12.50, idle -3.06, star_denied -0.94, total -28.46, idle windows 6.1.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 715649585  ended tick 1200

1/boost P3 6 (k0 s0 L3 d0) | 2/pierce P4 4 (k0 s0 L2 d1) | 7/pierce P2 6 (k0 s1 L2 d1) | 6/shield P1 12 (k2 s0 L3 d0)

m1 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 1 net 1 locked | boost | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 12 | -46.75 |
| 1 | 2 net 2 locked | pierce | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 1 | True | 6 | -102.12 |
| 2 | 7 net 7 free | pierce | P2 | 6 | 0 | 1 | 2 | 1 | 0 | 1 | True | 3 | -44.22 |
| 3 | 6 net 6 free | shield | P1 | 12 | 2 | 0 | 3 | 0 | 0 | 1 | True | 4 | 52.75 |

Highlights:
- t433 died bot 7 (seat 2) lives left 2
- t433 kill bot 6 (seat 3) → bot 7 (seat 2)
- t531 star bot 7 (seat 2)
- t605 died bot 2 (seat 1) lives left 2
- t605 kill bot 6 (seat 3) → bot 2 (seat 1)

## Match 2  seed 767846548  ended tick 1200

4/shield P4 6 (k0 s0 L3 d0) | 0/shield P1 20 (k0 s8 L2 d1) | 3/cloak P3 8 (k0 s1 L3 d0) | 5/shield P2 9 (k1 s0 L3 d0)

m2 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 4 net 4 free | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 7 | -65.75 |
| 1 | 0 net 0 locked | shield | P1 | 20 | 0 | 8 | 2 | 1 | 0 | 2 | True | 1 | 26.70 |
| 2 | 3 net 3 locked | cloak | P3 | 8 | 0 | 1 | 3 | 0 | 0 | 3 | True | 9 | -44.50 |
| 3 | 5 net 5 free | shield | P2 | 9 | 1 | 0 | 3 | 0 | 0 | 1 | True | 7 | -3.75 |

Highlights:
- t156 star bot 0 (seat 1)
- t372 star bot 0 (seat 1)
- t472 star bot 0 (seat 1)
- t600 died bot 0 (seat 1) lives left 2
- t600 kill bot 5 (seat 3) → bot 0 (seat 1)
- t823 star bot 0 (seat 1)
- t965 star bot 0 (seat 1)
- t1032 star bot 0 (seat 1)
- t1050 star bot 0 (seat 1)
- t1102 star bot 0 (seat 1)
- later star pickups omitted (kept the first 8)
