# Round 9140 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 1.163e-04. entropy 0.0018.

Partition: 1 0 7 3 / 5 2 6 4

PPO: 0:0.010 1:0.051 2:-0.140 3:-0.023 4:0.107 5:-0.360 6:-0.158 7:0.109

Reward terms, mean per network seat: dense +4.06, taken_out -22.55, place -12.50, idle -5.81, star_denied -1.22, total -38.02, idle windows 11.6.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 917713965  ended tick 1200

1/boost P4 9 (k1 s0 L3 d0) | 0/shield P2 15 (k1 s5 L1 d2) | 7/shield P1 19 (k3 s4 L1 d2) | 3/cloak P3 13 (k1 s4 L1 d2)

m1 tally  kills=6 deaths=6 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 1 net 1 locked | boost | P4 | 9 | 1 | 0 | 3 | 0 | 0 | 3 | True | 15 | -68.25 |
| 1 | 0 net 0 locked | shield | P2 | 15 | 1 | 5 | 1 | 2 | 0 | 3 | True | 3 | -33.31 |
| 2 | 7 net 7 free | shield | P1 | 19 | 3 | 4 | 1 | 2 | 0 | 3 | True | 2 | -14.53 |
| 3 | 3 net 3 locked | cloak | P3 | 13 | 1 | 4 | 1 | 2 | 0 | 3 | True | 3 | -101.03 |

Highlights:
- t91 star bot 7 (seat 2)
- t278 died bot 3 (seat 3) lives left 2
- t278 kill bot 7 (seat 2) → bot 3 (seat 3)
- t424 died bot 7 (seat 2) lives left 2
- t424 kill bot 3 (seat 3) → bot 7 (seat 2)
- t429 star bot 3 (seat 3)
- t458 star bot 3 (seat 3)
- t540 star bot 0 (seat 1)
- t550 star bot 0 (seat 1)
- t583 star bot 7 (seat 2)
- t638 star bot 7 (seat 2)
- t685 died bot 7 (seat 2) lives left 1
- t685 kill bot 0 (seat 1) → bot 7 (seat 2)
- t821 star bot 7 (seat 2)
- t825 died bot 0 (seat 1) lives left 2
- t825 kill bot 1 (seat 0) → bot 0 (seat 1)
- t947 died bot 3 (seat 3) lives left 1
- t947 kill bot 7 (seat 2) → bot 3 (seat 3)
- t1048 died bot 0 (seat 1) lives left 1
- t1048 kill bot 7 (seat 2) → bot 0 (seat 1)
- later star pickups omitted (kept the first 8)

## Match 2  seed 594010089  ended tick 1200

5/shield P1 6 (k0 s0 L3 d0) | 2/pierce P2 6 (k0 s0 L3 d0) | 6/shield P3 6 (k0 s0 L3 d0) | 4/shield P4 6 (k0 s0 L3 d0)

m2 tally  kills=0 deaths=0 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 free | shield | P1 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 23 | -24.00 |
| 1 | 2 net 2 locked | pierce | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 20 | -22.50 |
| 2 | 6 net 6 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 7 | -17.00 |
| 3 | 4 net 4 free | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 20 | -23.50 |

Highlights: none recorded.
