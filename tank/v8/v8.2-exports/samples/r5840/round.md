# Round 5840 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 4.327e-04. entropy 0.0047.

Partition: 4 6 2 0 / 7 5 3 1

PPO: 0:0.109 1:-0.002 2:-0.042 3:0.037 4:0.003 5:0.092 6:0.101 7:-0.003

Reward terms, mean per network seat: dense +4.94, taken_out -11.76, place -12.50, idle -5.94, star_denied -1.88, total -27.13, idle windows 11.9.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 1048731286  ended tick 1200

4/shield P4 6 (k0 s1 L2 d1) | 6/shield P2 16 (k2 s3 L2 d1) | 2/pierce P3 9 (k1 s0 L3 d0) | 0/shield P1 24 (k0 s10 L2 d1)

m1 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 4 net 4 free | shield | P4 | 6 | 0 | 1 | 2 | 1 | 0 | 1 | True | 15 | -100.07 |
| 1 | 6 net 6 free | shield | P2 | 16 | 2 | 3 | 2 | 1 | 0 | 3 | True | 6 | -21.76 |
| 2 | 2 net 2 locked | pierce | P3 | 9 | 1 | 0 | 3 | 0 | 0 | 1 | True | 7 | -45.00 |
| 3 | 0 net 0 locked | shield | P1 | 24 | 0 | 10 | 2 | 1 | 0 | 1 | True | 1 | 27.26 |

Highlights:
- t235 star bot 4 (seat 0)
- t337 star bot 0 (seat 3)
- t356 star bot 0 (seat 3)
- t390 star bot 6 (seat 1)
- t422 star bot 6 (seat 1)
- t516 star bot 0 (seat 3)
- t535 died bot 0 (seat 3) lives left 2
- t535 kill bot 6 (seat 1) → bot 0 (seat 3)
- t636 star bot 0 (seat 3)
- t731 star bot 0 (seat 3)
- t786 died bot 4 (seat 0) lives left 2
- t786 kill bot 6 (seat 1) → bot 4 (seat 0)
- t832 died bot 6 (seat 1) lives left 2
- t832 kill bot 2 (seat 2) → bot 6 (seat 1)
- later star pickups omitted (kept the first 8)

## Match 2  seed 239152261  ended tick 1200

7/shield P2 6 (k0 s0 L3 d0) | 5/shield P3 6 (k0 s0 L3 d0) | 3/cloak P1 18 (k0 s6 L3 d0) | 1/boost P4 6 (k0 s0 L3 d0)

m2 tally  kills=0 deaths=0 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 7 net 7 free | shield | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 24 | -47.33 |
| 1 | 5 net 5 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 21 | -45.83 |
| 2 | 3 net 3 locked | cloak | P1 | 18 | 0 | 6 | 3 | 0 | 0 | 2 | True | 2 | 60.50 |
| 3 | 1 net 1 locked | boost | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 19 | -44.83 |

Highlights:
- t169 star bot 3 (seat 2)
- t205 star bot 3 (seat 2)
- t627 star bot 3 (seat 2)
- t671 star bot 3 (seat 2)
- t771 star bot 3 (seat 2)
- t1022 star bot 3 (seat 2)
