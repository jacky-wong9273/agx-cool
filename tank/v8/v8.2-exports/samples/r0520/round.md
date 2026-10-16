# Round 520 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 9.940e-04. entropy 0.0095.

Partition: 3 0 7 4 / 2 6 1 5

PPO: 0:-0.090 1:-0.005 2:-0.047 3:0.058 4:2.335 5:0.043 6:-0.064 7:-0.056

Reward terms, mean per network seat: dense +1.19, taken_out -26.48, place -12.50, idle -6.62, star_denied -0.56, total -44.98, idle windows 13.2.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 400137801  ended tick 1200

3/cloak P3 6 (k0 s0 L3 d0) | 0/shield P2 8 (k0 s1 L3 d0) | 7/cloak P1 9 (k1 s0 L3 d0) | 4/shield P4 0 (k0 s0 L0 d3)

m1 tally  kills=1 deaths=3 suicides=2

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 3 net 3 locked | cloak | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 24 | -52.25 |
| 1 | 0 net 0 locked | shield | P2 | 8 | 0 | 1 | 3 | 0 | 0 | 1 | True | 6 | -2.00 |
| 2 | 7 net 7 free | cloak | P1 | 9 | 1 | 0 | 3 | 0 | 0 | 1 | True | 12 | 45.75 |
| 3 | 4 net 4 free | shield | P4 | 0 | 0 | 0 | 0 | 3 | 2 | 0 | False | 5 | -163.27 |

Highlights:
- t472 died bot 4 (seat 3) lives left 2
- t472 kill bot 7 (seat 2) → bot 4 (seat 3)
- t728 star bot 0 (seat 1)
- t728 died bot 4 (seat 3) lives left 1 (own_bomb)
- t889 died bot 4 (seat 3) lives left 0 (own_bomb)

## Match 2  seed 352336364  ended tick 1200

2/pierce P4 2 (k0 s0 L1 d2) | 6/shield P1 19 (k3 s2 L3 d0) | 1/boost P2 10 (k0 s3 L2 d1) | 5/shield P3 6 (k0 s0 L3 d0)

m2 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 locked | pierce | P4 | 2 | 0 | 0 | 1 | 2 | 0 | 2 | True | 14 | -142.38 |
| 1 | 6 net 6 free | shield | P1 | 19 | 3 | 2 | 3 | 0 | 0 | 2 | True | 7 | 57.75 |
| 2 | 1 net 1 locked | boost | P2 | 10 | 0 | 3 | 2 | 1 | 0 | 1 | True | 15 | -50.22 |
| 3 | 5 net 5 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 23 | -53.25 |

Highlights:
- t199 star bot 1 (seat 2)
- t200 star bot 1 (seat 2)
- t262 died bot 1 (seat 2) lives left 2
- t262 kill bot 6 (seat 1) → bot 1 (seat 2)
- t369 died bot 2 (seat 0) lives left 2
- t369 kill bot 6 (seat 1) → bot 2 (seat 0)
- t817 died bot 2 (seat 0) lives left 1
- t817 kill bot 6 (seat 1) → bot 2 (seat 0)
- t962 star bot 6 (seat 1)
- t1004 star bot 6 (seat 1)
- t1163 star bot 1 (seat 2)
