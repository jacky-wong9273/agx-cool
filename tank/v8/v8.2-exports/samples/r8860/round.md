# Round 8860 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 1.286e-04. entropy 0.0020.

Partition: 4 6 0 2 / 3 1 5 7

PPO: 0:0.076 1:-0.068 2:0.010 3:0.012 4:1.151 5:-0.085 6:-0.114 7:-0.292

Reward terms, mean per network seat: dense +4.12, taken_out -6.24, place -12.50, idle -6.44, star_denied -1.31, total -22.37, idle windows 12.9.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 1019590614  ended tick 1200

4/shield P4 5 (k1 s0 L1 d2) | 6/shield P2 6 (k0 s0 L3 d0) | 0/shield P1 36 (k2 s13 L2 d1) | 2/pierce P3 6 (k0 s0 L3 d0)

m1 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 4 net 4 free | shield | P4 | 5 | 1 | 0 | 1 | 2 | 0 | 0 | False | 21 | -120.95 |
| 1 | 6 net 6 free | shield | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 23 | -34.75 |
| 2 | 0 net 0 locked | shield | P1 | 36 | 2 | 13 | 2 | 1 | 0 | 0 | False | 0 | 80.12 |
| 3 | 2 net 2 locked | pierce | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 24 | -35.25 |

Highlights:
- t170 star bot 0 (seat 2)
- t220 died bot 4 (seat 0) lives left 2
- t220 kill bot 0 (seat 2) → bot 4 (seat 0)
- t337 star bot 0 (seat 2)
- t348 star bot 0 (seat 2)
- t350 star bot 0 (seat 2)
- t373 star bot 0 (seat 2)
- t553 star bot 0 (seat 2)
- t614 star bot 0 (seat 2)
- t647 star bot 0 (seat 2)
- t1193 died bot 4 (seat 0) lives left 1
- t1193 kill bot 0 (seat 2) → bot 4 (seat 0)
- t1196 died bot 0 (seat 2) lives left 2
- t1196 kill bot 4 (seat 0) → bot 0 (seat 2)
- later star pickups omitted (kept the first 8)

## Match 2  seed 199335951  ended tick 1200

3/cloak P4 4 (k0 s0 L2 d1) | 1/boost P2 8 (k0 s1 L3 d0) | 5/shield P3 6 (k0 s0 L3 d0) | 7/shield P1 9 (k1 s0 L3 d0)

m2 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 3 net 3 locked | cloak | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 0 | False | 5 | -66.61 |
| 1 | 1 net 1 locked | boost | P2 | 8 | 0 | 1 | 3 | 0 | 0 | 3 | True | 12 | -4.50 |
| 2 | 5 net 5 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 13 | -46.75 |
| 3 | 7 net 7 free | shield | P1 | 9 | 1 | 0 | 3 | 0 | 0 | 2 | True | 5 | 49.75 |

Highlights:
- t511 star bot 1 (seat 1)
- t1175 died bot 3 (seat 0) lives left 2
- t1175 kill bot 7 (seat 3) → bot 3 (seat 0)
