# Round 3140 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 7.983e-04. entropy 0.0072.

Partition: 6 0 5 4 / 2 3 1 7

PPO: 0:0.085 1:-0.080 2:-0.048 3:-0.053 4:-0.115 5:-0.597 6:0.241 7:-0.634

Reward terms, mean per network seat: dense +3.81, taken_out -15.32, place -12.50, idle -5.81, star_denied -1.41, total -31.23, idle windows 11.6.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 759748640  ended tick 1200

6/shield P3 7 (k1 s0 L2 d1) | 0/shield P1 16 (k0 s6 L2 d1) | 5/shield P2 9 (k1 s1 L2 d1) | 4/shield P4 4 (k0 s0 L2 d1)

m1 tally  kills=2 deaths=4 suicides=2

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 6 net 6 free | shield | P3 | 7 | 1 | 0 | 2 | 1 | 1 | 1 | True | 7 | -78.75 |
| 1 | 0 net 0 locked | shield | P1 | 16 | 0 | 6 | 2 | 1 | 0 | 3 | True | 3 | 44.05 |
| 2 | 5 net 5 free | shield | P2 | 9 | 1 | 1 | 2 | 1 | 1 | 2 | True | 9 | -36.68 |
| 3 | 4 net 4 free | shield | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 0 | False | 18 | -73.02 |

Highlights:
- t302 star bot 0 (seat 1)
- t577 star bot 5 (seat 2)
- t668 died bot 6 (seat 0) lives left 2 (own_bomb)
- t676 died bot 5 (seat 2) lives left 2 (own_bomb)
- t718 star bot 0 (seat 1)
- t840 star bot 0 (seat 1)
- t852 star bot 0 (seat 1)
- t958 star bot 0 (seat 1)
- t1024 died bot 0 (seat 1) lives left 2
- t1024 kill bot 6 (seat 0) → bot 0 (seat 1)
- t1192 died bot 4 (seat 3) lives left 2
- t1192 kill bot 5 (seat 2) → bot 4 (seat 3)
- t1195 star bot 0 (seat 1)

## Match 2  seed 137723418  ended tick 1200

2/pierce P2 12 (k2 s0 L3 d0) | 3/cloak P3 6 (k0 s0 L3 d0) | 1/boost P4 2 (k0 s0 L1 d2) | 7/cloak P1 22 (k0 s8 L3 d0)

m2 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 locked | pierce | P2 | 12 | 2 | 0 | 3 | 0 | 0 | 3 | True | 21 | -6.50 |
| 1 | 3 net 3 locked | cloak | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 23 | -53.50 |
| 2 | 1 net 1 locked | boost | P4 | 2 | 0 | 0 | 1 | 2 | 0 | 2 | True | 11 | -110.44 |
| 3 | 7 net 7 free | cloak | P1 | 22 | 0 | 8 | 3 | 0 | 0 | 2 | True | 1 | 65.00 |

Highlights:
- t312 star bot 7 (seat 3)
- t350 star bot 7 (seat 3)
- t427 star bot 7 (seat 3)
- t640 star bot 7 (seat 3)
- t660 star bot 7 (seat 3)
- t701 star bot 7 (seat 3)
- t842 star bot 7 (seat 3)
- t849 died bot 1 (seat 2) lives left 2
- t849 kill bot 2 (seat 0) → bot 1 (seat 2)
- t1036 died bot 1 (seat 2) lives left 1
- t1036 kill bot 2 (seat 0) → bot 1 (seat 2)
- t1066 star bot 7 (seat 3)
