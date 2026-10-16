# Round 60 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 9.999e-04. entropy 0.0099.

Partition: 3 4 5 7 / 1 0 6 2

PPO: 0:-0.126 1:-0.087 2:-0.025 3:-0.010 4:0.031 5:-0.039 6:1.018 7:-0.188

Reward terms, mean per network seat: dense +0.25, taken_out -72.17, place -12.50, idle -5.56, star_denied -0.66, total -90.63, idle windows 11.1.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 406965200  ended tick 1200

3/cloak P4 0 (k0 s0 L0 d3) | 4/shield P1 17 (k5 s0 L1 d2) | 5/shield P3 4 (k0 s0 L2 d1) | 7/shield P2 10 (k0 s5 L0 d3)

m1 tally  kills=5 deaths=9 suicides=4

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 3 net 3 locked | cloak | P4 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | False | 9 | -142.78 |
| 1 | 4 net 4 free | shield | P1 | 17 | 5 | 0 | 1 | 2 | 2 | 1 | True | 8 | -3.91 |
| 2 | 5 net 5 free | shield | P3 | 4 | 0 | 0 | 2 | 1 | 1 | 3 | True | 17 | -56.02 |
| 3 | 7 net 7 free | shield | P2 | 10 | 0 | 5 | 0 | 3 | 1 | 0 | False | 4 | -81.28 |

Highlights:
- t180 star bot 7 (seat 3)
- t256 star bot 7 (seat 3)
- t268 star bot 7 (seat 3)
- t298 died bot 4 (seat 1) lives left 2 (own_bomb)
- t305 died bot 3 (seat 0) lives left 2
- t305 kill bot 4 (seat 1) → bot 3 (seat 0)
- t358 died bot 7 (seat 3) lives left 2
- t358 kill bot 4 (seat 1) → bot 7 (seat 3)
- t520 star bot 7 (seat 3)
- t570 star bot 7 (seat 3)
- t692 died bot 7 (seat 3) lives left 1 (own_bomb)
- t952 died bot 3 (seat 0) lives left 1
- t952 kill bot 4 (seat 1) → bot 3 (seat 0)
- t1031 died bot 4 (seat 1) lives left 1 (own_bomb)
- t1109 died bot 3 (seat 0) lives left 0
- t1109 kill bot 4 (seat 1) → bot 3 (seat 0)
- t1121 died bot 7 (seat 3) lives left 0
- t1121 kill bot 4 (seat 1) → bot 7 (seat 3)
- t1154 died bot 5 (seat 2) lives left 2 (own_bomb)

## Match 2  seed 558553712  ended tick 1200

1/boost P1 7 (k1 s2 L0 d3) | 0/shield P2 3 (k1 s0 L0 d3) | 6/shield P3 2 (k0 s0 L1 d2) | 2/pierce P4 2 (k0 s0 L1 d2)

m2 tally  kills=2 deaths=10 suicides=8

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 1 net 1 locked | boost | P1 | 7 | 1 | 2 | 0 | 3 | 2 | 0 | False | 9 | -65.54 |
| 1 | 0 net 0 locked | shield | P2 | 3 | 1 | 0 | 0 | 3 | 2 | 0 | False | 5 | -106.68 |
| 2 | 6 net 6 free | shield | P3 | 2 | 0 | 0 | 1 | 2 | 2 | 2 | True | 18 | -141.01 |
| 3 | 2 net 2 locked | pierce | P4 | 2 | 0 | 0 | 1 | 2 | 2 | 2 | True | 19 | -127.86 |

Highlights:
- t110 died bot 0 (seat 1) lives left 2 (own_bomb)
- t166 died bot 1 (seat 0) lives left 2
- t166 kill bot 0 (seat 1) → bot 1 (seat 0)
- t342 died bot 6 (seat 2) lives left 2 (own_bomb)
- t346 star bot 1 (seat 0)
- t350 star bot 1 (seat 0)
- t367 died bot 1 (seat 0) lives left 1 (own_bomb)
- t394 died bot 2 (seat 3) lives left 2 (own_bomb)
- t433 died bot 0 (seat 1) lives left 1
- t433 kill bot 1 (seat 0) → bot 0 (seat 1)
- t680 died bot 6 (seat 2) lives left 1 (own_bomb)
- t902 died bot 1 (seat 0) lives left 0 (own_bomb)
- t919 died bot 2 (seat 3) lives left 1 (own_bomb)
- t1060 died bot 0 (seat 1) lives left 0 (own_bomb)
