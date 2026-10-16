# Round 3620 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 7.391e-04. entropy 0.0067.

Partition: 2 3 1 4 / 0 6 5 7

PPO: 0:-0.127 1:-0.053 2:-0.087 3:0.084 4:0.054 5:-0.169 6:-0.029 7:-0.298

Reward terms, mean per network seat: dense +4.69, taken_out -39.83, place -12.50, idle -3.75, star_denied -1.41, total -52.80, idle windows 7.5.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 1013204787  ended tick 1200

2/pierce P2 11 (k3 s0 L1 d2) | 3/cloak P1 14 (k0 s5 L2 d1) | 1/boost P3 9 (k1 s2 L1 d2) | 4/shield P4 9 (k1 s2 L1 d2)

m1 tally  kills=5 deaths=7 suicides=2

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 2 net 2 locked | pierce | P2 | 11 | 3 | 0 | 1 | 2 | 1 | 3 | True | 8 | -62.66 |
| 1 | 3 net 3 locked | cloak | P1 | 14 | 0 | 5 | 2 | 1 | 0 | 3 | True | 3 | 40.66 |
| 2 | 1 net 1 locked | boost | P3 | 9 | 1 | 2 | 1 | 2 | 0 | 2 | True | 7 | -104.73 |
| 3 | 4 net 4 free | shield | P4 | 9 | 1 | 2 | 1 | 2 | 1 | 3 | True | 5 | -111.50 |

Highlights:
- t305 star bot 4 (seat 3)
- t437 died bot 4 (seat 3) lives left 2
- t437 kill bot 2 (seat 0) → bot 4 (seat 3)
- t478 star bot 3 (seat 1)
- t537 star bot 3 (seat 1)
- t561 died bot 2 (seat 0) lives left 2 (own_bomb)
- t583 star bot 4 (seat 3)
- t710 died bot 1 (seat 2) lives left 2
- t710 kill bot 2 (seat 0) → bot 1 (seat 2)
- t827 star bot 3 (seat 1)
- t878 died bot 2 (seat 0) lives left 1
- t878 kill bot 4 (seat 3) → bot 2 (seat 0)
- t884 star bot 3 (seat 1)
- t934 died bot 1 (seat 2) lives left 1
- t934 kill bot 2 (seat 0) → bot 1 (seat 2)
- t951 died bot 4 (seat 3) lives left 1 (own_bomb)
- t961 star bot 3 (seat 1)
- t1015 died bot 3 (seat 1) lives left 2
- t1015 kill bot 1 (seat 2) → bot 3 (seat 1)
- t1025 star bot 1 (seat 2)
- later star pickups omitted (kept the first 8)

## Match 2  seed 675961120  ended tick 1200

0/shield P1 17 (k1 s5 L2 d1) | 6/shield P3 9 (k1 s0 L3 d0) | 5/shield P4 4 (k0 s1 L1 d2) | 7/shield P2 10 (k2 s0 L2 d1)

m2 tally  kills=4 deaths=4 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 locked | shield | P1 | 17 | 1 | 5 | 2 | 1 | 0 | 1 | True | 5 | 21.52 |
| 1 | 6 net 6 free | shield | P3 | 9 | 1 | 0 | 3 | 0 | 0 | 2 | True | 9 | -43.50 |
| 2 | 5 net 5 free | shield | P4 | 4 | 0 | 1 | 1 | 2 | 0 | 3 | True | 8 | -145.84 |
| 3 | 7 net 7 free | shield | P2 | 10 | 2 | 0 | 2 | 1 | 0 | 3 | True | 15 | -16.34 |

Highlights:
- t233 star bot 5 (seat 2)
- t296 star bot 0 (seat 0)
- t434 died bot 5 (seat 2) lives left 2
- t434 kill bot 6 (seat 1) → bot 5 (seat 2)
- t561 died bot 5 (seat 2) lives left 1
- t561 kill bot 7 (seat 3) → bot 5 (seat 2)
- t609 died bot 0 (seat 0) lives left 2
- t609 kill bot 7 (seat 3) → bot 0 (seat 0)
- t710 star bot 0 (seat 0)
- t899 star bot 0 (seat 0)
- t900 star bot 0 (seat 0)
- t976 star bot 0 (seat 0)
- t1069 died bot 7 (seat 3) lives left 2
- t1069 kill bot 0 (seat 0) → bot 7 (seat 3)
