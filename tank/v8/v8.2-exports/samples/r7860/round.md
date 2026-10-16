# Round 7860 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 1.979e-04. entropy 0.0029.

Partition: 1 3 2 0 / 6 4 7 5

PPO: 0:-0.052 1:-0.055 2:0.009 3:0.113 4:0.058 5:0.313 6:-0.355 7:-0.068

Reward terms, mean per network seat: dense +4.44, taken_out -7.28, place -12.50, idle -3.19, star_denied -1.59, total -20.13, idle windows 6.4.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 157511254  ended tick 1200

1/boost P1 9 (k1 s0 L3 d0) | 3/cloak P4 4 (k0 s0 L2 d1) | 2/pierce P2 9 (k1 s0 L3 d0) | 0/shield P3 8 (k0 s2 L2 d1)

m1 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 1 net 1 locked | boost | P1 | 9 | 1 | 0 | 3 | 0 | 0 | 3 | True | 7 | 24.00 |
| 1 | 3 net 3 locked | cloak | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 6 | -74.53 |
| 2 | 2 net 2 locked | pierce | P2 | 9 | 1 | 0 | 3 | 0 | 0 | 2 | True | 17 | 18.50 |
| 3 | 0 net 0 locked | shield | P3 | 8 | 0 | 2 | 2 | 1 | 0 | 3 | True | 6 | -66.34 |

Highlights:
- t214 star bot 0 (seat 3)
- t296 star bot 0 (seat 3)
- t854 died bot 0 (seat 3) lives left 2
- t854 kill bot 2 (seat 2) → bot 0 (seat 3)
- t1092 died bot 3 (seat 1) lives left 2
- t1092 kill bot 1 (seat 0) → bot 3 (seat 1)

## Match 2  seed 574525502  ended tick 1200

6/shield P1 32 (k0 s14 L2 d1) | 4/shield P3 6 (k0 s0 L3 d0) | 7/shield P2 11 (k1 s1 L3 d0) | 5/shield P4 6 (k0 s0 L3 d0)

m2 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 6 net 6 free | shield | P1 | 32 | 0 | 14 | 2 | 1 | 0 | 2 | True | 1 | 51.86 |
| 1 | 4 net 4 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 8 | -58.25 |
| 2 | 7 net 7 free | shield | P2 | 11 | 1 | 1 | 3 | 0 | 0 | 3 | True | 2 | 0.50 |
| 3 | 5 net 5 free | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 4 | -56.75 |

Highlights:
- t171 star bot 7 (seat 2)
- t223 star bot 6 (seat 0)
- t357 star bot 6 (seat 0)
- t511 star bot 6 (seat 0)
- t592 star bot 6 (seat 0)
- t602 star bot 6 (seat 0)
- t652 star bot 6 (seat 0)
- t717 star bot 6 (seat 0)
- t889 died bot 6 (seat 0) lives left 2
- t889 kill bot 7 (seat 2) → bot 6 (seat 0)
- later star pickups omitted (kept the first 8)
