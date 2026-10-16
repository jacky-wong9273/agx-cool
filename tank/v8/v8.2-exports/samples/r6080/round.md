# Round 6080 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 4.003e-04. entropy 0.0045.

Partition: 4 1 7 3 / 0 5 6 2

PPO: 0:0.022 1:0.039 2:-0.093 3:-0.002 4:-0.036 5:-0.067 6:0.127 7:-0.068

Reward terms, mean per network seat: dense +6.12, taken_out -5.56, place -12.50, idle -4.94, star_denied -2.34, total -19.21, idle windows 9.9.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 1025612870  ended tick 1200

4/shield P4 4 (k0 s0 L2 d1) | 1/boost P3 6 (k0 s0 L3 d0) | 7/shield P2 8 (k0 s1 L3 d0) | 3/cloak P1 32 (k0 s13 L3 d0)

m1 tally  kills=0 deaths=1 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 4 net 4 free | shield | P4 | 4 | 0 | 0 | 2 | 1 | 1 | 2 | True | 9 | -98.68 |
| 1 | 1 net 1 locked | boost | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 24 | -55.50 |
| 2 | 7 net 7 free | shield | P2 | 8 | 0 | 1 | 3 | 0 | 0 | 2 | True | 18 | -10.75 |
| 3 | 3 net 3 locked | cloak | P1 | 32 | 0 | 13 | 3 | 0 | 0 | 3 | True | 1 | 74.75 |

Highlights:
- t100 star bot 7 (seat 2)
- t204 star bot 3 (seat 3)
- t272 star bot 3 (seat 3)
- t343 star bot 3 (seat 3)
- t642 star bot 3 (seat 3)
- t655 star bot 3 (seat 3)
- t704 star bot 3 (seat 3)
- t752 star bot 3 (seat 3)
- t789 died bot 4 (seat 0) lives left 2 (own_bomb)
- later star pickups omitted (kept the first 8)

## Match 2  seed 816353791  ended tick 1200

0/shield P2 17 (k1 s5 L2 d1) | 5/shield P4 4 (k0 s0 L2 d1) | 6/shield P3 9 (k1 s0 L3 d0) | 2/pierce P1 18 (k0 s6 L3 d0)

m2 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 locked | shield | P2 | 17 | 1 | 5 | 2 | 1 | 0 | 3 | True | 2 | -2.88 |
| 1 | 5 net 5 free | shield | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 6 | -71.16 |
| 2 | 6 net 6 free | shield | P3 | 9 | 1 | 0 | 3 | 0 | 0 | 3 | True | 17 | -48.75 |
| 3 | 2 net 2 locked | pierce | P1 | 18 | 0 | 6 | 3 | 0 | 0 | 2 | True | 2 | 59.25 |

Highlights:
- t255 star bot 0 (seat 0)
- t266 star bot 0 (seat 0)
- t362 star bot 0 (seat 0)
- t415 star bot 2 (seat 3)
- t436 star bot 2 (seat 3)
- t450 star bot 2 (seat 3)
- t568 star bot 2 (seat 3)
- t609 star bot 2 (seat 3)
- t1062 died bot 0 (seat 0) lives left 2
- t1062 kill bot 6 (seat 2) → bot 0 (seat 0)
- t1158 died bot 5 (seat 1) lives left 2
- t1158 kill bot 0 (seat 0) → bot 5 (seat 1)
- later star pickups omitted (kept the first 8)
