# Round 7400 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 2.420e-04. entropy 0.0033.

Partition: 3 1 7 4 / 0 2 6 5

PPO: 0:-0.031 1:0.098 2:0.174 3:0.035 4:-0.463 5:-0.041 6:0.023 7:0.005

Reward terms, mean per network seat: dense +2.12, taken_out -6.19, place -12.50, idle -5.25, star_denied -0.84, total -22.66, idle windows 10.5.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 828741227  ended tick 1200

3/cloak P3 6 (k0 s0 L3 d0) | 1/boost P4 4 (k0 s0 L2 d1) | 7/shield P2 6 (k0 s1 L2 d1) | 4/shield P1 14 (k2 s1 L3 d0)

m1 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 3 net 3 locked | cloak | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 22 | -51.50 |
| 1 | 1 net 1 locked | boost | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 2 | True | 20 | -88.27 |
| 2 | 7 net 7 free | shield | P2 | 6 | 0 | 1 | 2 | 1 | 0 | 1 | True | 4 | -36.32 |
| 3 | 4 net 4 free | shield | P1 | 14 | 2 | 1 | 3 | 0 | 0 | 1 | True | 10 | 51.75 |

Highlights:
- t691 died bot 7 (seat 2) lives left 2
- t691 kill bot 4 (seat 3) → bot 7 (seat 2)
- t938 star bot 7 (seat 2)
- t1009 died bot 1 (seat 1) lives left 2
- t1009 kill bot 4 (seat 3) → bot 1 (seat 1)
- t1167 star bot 4 (seat 3)

## Match 2  seed 122646812  ended tick 1200

0/shield P2 8 (k0 s2 L2 d1) | 2/pierce P1 17 (k1 s4 L3 d0) | 6/shield P3 8 (k0 s1 L3 d0) | 5/shield P4 6 (k0 s0 L3 d0)

m2 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 locked | shield | P2 | 8 | 0 | 2 | 2 | 1 | 0 | 0 | False | 4 | -1.42 |
| 1 | 2 net 2 locked | pierce | P1 | 17 | 1 | 4 | 3 | 0 | 0 | 1 | True | 3 | 57.75 |
| 2 | 6 net 6 free | shield | P3 | 8 | 0 | 1 | 3 | 0 | 0 | 2 | True | 5 | -42.50 |
| 3 | 5 net 5 free | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 16 | -70.75 |

Highlights:
- t522 star bot 2 (seat 1)
- t528 star bot 6 (seat 2)
- t577 star bot 2 (seat 1)
- t627 star bot 2 (seat 1)
- t729 star bot 2 (seat 1)
- t787 star bot 0 (seat 0)
- t835 star bot 0 (seat 0)
- t1193 died bot 0 (seat 0) lives left 2
- t1193 kill bot 2 (seat 1) → bot 0 (seat 0)
