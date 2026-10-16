# Round 7960 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 1.893e-04. entropy 0.0028.

Partition: 6 3 7 5 / 0 1 4 2

PPO: 0:-0.018 1:-0.068 2:-0.008 3:-0.100 4:-0.107 5:-0.331 6:-0.043 7:-0.072

Reward terms, mean per network seat: dense +3.25, taken_out -8.51, place -12.50, idle -3.88, star_denied -1.12, total -22.76, idle windows 7.8.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 1006750955  ended tick 1200

6/shield P3 10 (k0 s5 L0 d3) | 3/cloak P4 6 (k0 s0 L3 d0) | 7/shield P2 15 (k3 s0 L3 d0) | 5/shield P1 20 (k0 s7 L3 d0)

m1 tally  kills=3 deaths=3 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 6 net 6 free | shield | P3 | 10 | 0 | 5 | 0 | 3 | 0 | 0 | False | 3 | -103.09 |
| 1 | 3 net 3 locked | cloak | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 10 | -68.00 |
| 2 | 7 net 7 free | shield | P2 | 15 | 3 | 0 | 3 | 0 | 0 | 1 | True | 8 | 1.00 |
| 3 | 5 net 5 free | shield | P1 | 20 | 0 | 7 | 3 | 0 | 0 | 2 | True | 2 | 61.25 |

Highlights:
- t108 star bot 6 (seat 0)
- t166 star bot 6 (seat 0)
- t395 star bot 5 (seat 3)
- t400 star bot 5 (seat 3)
- t461 died bot 6 (seat 0) lives left 2
- t461 kill bot 7 (seat 2) → bot 6 (seat 0)
- t489 star bot 5 (seat 3)
- t500 star bot 5 (seat 3)
- t534 star bot 5 (seat 3)
- t555 star bot 6 (seat 0)
- t929 died bot 6 (seat 0) lives left 1
- t929 kill bot 7 (seat 2) → bot 6 (seat 0)
- t1164 died bot 6 (seat 0) lives left 0
- t1164 kill bot 7 (seat 2) → bot 6 (seat 0)
- later star pickups omitted (kept the first 8)

## Match 2  seed 771168254  ended tick 1200

0/shield P4 4 (k0 s0 L2 d1) | 1/boost P1 9 (k1 s0 L3 d0) | 4/shield P2 6 (k0 s0 L3 d0) | 2/pierce P3 6 (k0 s0 L3 d0)

m2 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 locked | shield | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 0 | False | 14 | -71.73 |
| 1 | 1 net 1 locked | boost | P1 | 9 | 1 | 0 | 3 | 0 | 0 | 3 | True | 6 | 50.00 |
| 2 | 4 net 4 free | shield | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 5 | -23.50 |
| 3 | 2 net 2 locked | pierce | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 14 | -28.00 |

Highlights:
- t1171 died bot 0 (seat 0) lives left 2
- t1171 kill bot 1 (seat 1) → bot 0 (seat 0)
