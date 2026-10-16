# Round 1480 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 9.523e-04. entropy 0.0087.

Partition: 1 3 7 6 / 2 5 0 4

PPO: 0:-0.084 1:-0.068 2:-0.076 3:-0.142 4:-0.492 5:2.926 6:-0.033 7:-0.481

Reward terms, mean per network seat: dense +2.12, taken_out -31.84, place -12.50, idle -3.44, star_denied -0.47, total -46.12, idle windows 6.9.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 358471608  ended tick 1200

1/boost P4 2 (k0 s0 L1 d2) | 3/cloak P2 11 (k1 s2 L2 d1) | 7/shield P1 14 (k2 s2 L2 d1) | 6/boost P3 10 (k2 s0 L2 d1)

m1 tally  kills=5 deaths=5 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 1 net 1 locked | boost | P4 | 2 | 0 | 0 | 1 | 2 | 0 | 3 | True | 4 | -115.35 |
| 1 | 3 net 3 locked | cloak | P2 | 11 | 1 | 2 | 2 | 1 | 0 | 2 | True | 11 | -34.84 |
| 2 | 7 net 7 free | shield | P1 | 14 | 2 | 2 | 2 | 1 | 0 | 3 | True | 8 | 40.10 |
| 3 | 6 net 6 free | boost | P3 | 10 | 2 | 0 | 2 | 1 | 0 | 3 | True | 7 | -59.70 |

Highlights:
- t511 died bot 1 (seat 0) lives left 2
- t511 kill bot 6 (seat 3) → bot 1 (seat 0)
- t672 died bot 3 (seat 1) lives left 2
- t672 kill bot 7 (seat 2) → bot 3 (seat 1)
- t785 star bot 3 (seat 1)
- t800 star bot 3 (seat 1)
- t950 died bot 6 (seat 3) lives left 2
- t950 kill bot 7 (seat 2) → bot 6 (seat 3)
- t1035 died bot 7 (seat 2) lives left 2
- t1035 kill bot 6 (seat 3) → bot 7 (seat 2)
- t1094 died bot 1 (seat 0) lives left 1
- t1094 kill bot 3 (seat 1) → bot 1 (seat 0)
- t1158 star bot 7 (seat 2)
- t1170 star bot 7 (seat 2)

## Match 2  seed 997163620  ended tick 1200

2/pierce P3 4 (k0 s0 L2 d1) | 5/shield P4 0 (k0 s0 L0 d3) | 0/shield P1 11 (k1 s1 L3 d0) | 4/shield P2 10 (k2 s0 L2 d1)

m2 tally  kills=3 deaths=5 suicides=2

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 locked | pierce | P3 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 7 | -67.05 |
| 1 | 5 net 5 free | shield | P4 | 0 | 0 | 0 | 0 | 3 | 1 | 0 | False | 5 | -162.75 |
| 2 | 0 net 0 locked | shield | P1 | 11 | 1 | 1 | 3 | 0 | 0 | 1 | True | 7 | 50.50 |
| 3 | 4 net 4 free | shield | P2 | 10 | 2 | 0 | 2 | 1 | 1 | 3 | True | 6 | -19.89 |

Highlights:
- t226 died bot 5 (seat 1) lives left 2
- t226 kill bot 4 (seat 3) → bot 5 (seat 1)
- t232 star bot 0 (seat 2)
- t577 died bot 5 (seat 1) lives left 1
- t577 kill bot 0 (seat 2) → bot 5 (seat 1)
- t916 died bot 2 (seat 0) lives left 2
- t916 kill bot 4 (seat 3) → bot 2 (seat 0)
- t927 died bot 4 (seat 3) lives left 2 (own_bomb)
- t1064 died bot 5 (seat 1) lives left 0 (own_bomb)
