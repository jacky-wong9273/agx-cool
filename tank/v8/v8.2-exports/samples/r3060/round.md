# Round 3060 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 8.077e-04. entropy 0.0072.

Partition: 6 5 7 0 / 4 1 3 2

PPO: 0:-0.102 1:-0.068 2:-0.121 3:-0.012 4:-0.031 5:0.055 6:-0.076 7:-0.466

Reward terms, mean per network seat: dense +3.69, taken_out -42.84, place -12.50, idle -3.62, star_denied -0.94, total -56.22, idle windows 7.2.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 818689668  ended tick 1200

6/shield P4 4 (k0 s0 L2 d1) | 5/shield P2 10 (k2 s0 L2 d1) | 7/pierce P1 13 (k1 s3 L2 d1) | 0/shield P3 4 (k0 s1 L1 d2)

m1 tally  kills=3 deaths=5 suicides=2

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 6 net 6 free | shield | P4 | 4 | 0 | 0 | 2 | 1 | 1 | 2 | True | 12 | -105.76 |
| 1 | 5 net 5 free | shield | P2 | 10 | 2 | 0 | 2 | 1 | 1 | 1 | True | 11 | -36.60 |
| 2 | 7 net 7 free | pierce | P1 | 13 | 1 | 3 | 2 | 1 | 0 | 2 | True | 3 | 24.88 |
| 3 | 0 net 0 locked | shield | P3 | 4 | 0 | 1 | 1 | 2 | 0 | 3 | True | 2 | -94.82 |

Highlights:
- t250 star bot 0 (seat 3)
- t343 star bot 7 (seat 2)
- t594 died bot 6 (seat 0) lives left 2 (own_bomb)
- t653 died bot 0 (seat 3) lives left 2
- t653 kill bot 7 (seat 2) → bot 0 (seat 3)
- t678 died bot 5 (seat 1) lives left 2 (own_bomb)
- t690 star bot 7 (seat 2)
- t700 star bot 7 (seat 2)
- t753 died bot 7 (seat 2) lives left 2
- t753 kill bot 5 (seat 1) → bot 7 (seat 2)
- t984 died bot 0 (seat 3) lives left 1
- t984 kill bot 5 (seat 1) → bot 0 (seat 3)

## Match 2  seed 826917020  ended tick 1200

4/shield P3 11 (k3 s0 L1 d2) | 1/boost P4 5 (k1 s0 L1 d2) | 3/cloak P1 14 (k0 s6 L1 d2) | 2/pierce P2 13 (k3 s0 L2 d1)

m2 tally  kills=7 deaths=7 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 4 net 4 free | shield | P3 | 11 | 3 | 0 | 1 | 2 | 0 | 2 | True | 11 | -132.36 |
| 1 | 1 net 1 locked | boost | P4 | 5 | 1 | 0 | 1 | 2 | 0 | 0 | False | 4 | -106.13 |
| 2 | 3 net 3 locked | cloak | P1 | 14 | 0 | 6 | 1 | 2 | 0 | 3 | True | 12 | 17.56 |
| 3 | 2 net 2 locked | pierce | P2 | 13 | 3 | 0 | 2 | 1 | 0 | 3 | True | 3 | -16.52 |

Highlights:
- t103 died bot 4 (seat 0) lives left 2
- t103 kill bot 1 (seat 1) → bot 4 (seat 0)
- t410 died bot 4 (seat 0) lives left 1
- t410 kill bot 2 (seat 3) → bot 4 (seat 0)
- t452 died bot 1 (seat 1) lives left 2
- t452 kill bot 2 (seat 3) → bot 1 (seat 1)
- t668 star bot 3 (seat 2)
- t699 star bot 3 (seat 2)
- t700 star bot 3 (seat 2)
- t761 star bot 3 (seat 2)
- t802 star bot 3 (seat 2)
- t850 star bot 3 (seat 2)
- t918 died bot 3 (seat 2) lives left 2
- t918 kill bot 4 (seat 0) → bot 3 (seat 2)
- t929 died bot 2 (seat 3) lives left 2
- t929 kill bot 4 (seat 0) → bot 2 (seat 3)
- t1037 died bot 3 (seat 2) lives left 1
- t1037 kill bot 4 (seat 0) → bot 3 (seat 2)
- t1185 died bot 1 (seat 1) lives left 1
- t1185 kill bot 2 (seat 3) → bot 1 (seat 1)
