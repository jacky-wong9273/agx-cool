# Round 1180 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 9.695e-04. entropy 0.0089.

Partition: 6 3 1 4 / 5 7 2 0

PPO: 0:-0.033 1:-0.086 2:-0.080 3:-0.017 4:-0.078 5:-0.553 6:-0.405 7:-0.059

Reward terms, mean per network seat: dense +2.81, taken_out -12.10, place -12.50, idle -4.12, star_denied -1.22, total -27.13, idle windows 8.2.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 226166197  ended tick 1200

6/shield P2 11 (k1 s1 L3 d0) | 3/cloak P3 6 (k0 s0 L3 d0) | 1/boost P4 6 (k0 s0 L3 d0) | 4/shield P1 24 (k0 s10 L2 d1)

m1 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 6 net 6 free | shield | P2 | 11 | 1 | 1 | 3 | 0 | 0 | 3 | True | 6 | -1.00 |
| 1 | 3 net 3 locked | cloak | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 17 | -61.75 |
| 2 | 1 net 1 locked | boost | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 6 | -56.75 |
| 3 | 4 net 4 free | shield | P1 | 24 | 0 | 10 | 2 | 1 | 0 | 1 | True | 3 | 34.39 |

Highlights:
- t350 star bot 6 (seat 0)
- t392 star bot 4 (seat 3)
- t476 star bot 4 (seat 3)
- t508 star bot 4 (seat 3)
- t588 star bot 4 (seat 3)
- t600 star bot 4 (seat 3)
- t664 star bot 4 (seat 3)
- t705 star bot 4 (seat 3)
- t731 died bot 4 (seat 3) lives left 2
- t731 kill bot 6 (seat 0) → bot 4 (seat 3)
- later star pickups omitted (kept the first 8)

## Match 2  seed 351012332  ended tick 1200

5/shield P1 11 (k1 s1 L3 d0) | 7/boost P3 4 (k0 s0 L2 d1) | 2/pierce P4 4 (k0 s0 L2 d1) | 0/shield P2 8 (k0 s1 L3 d0)

m2 tally  kills=1 deaths=2 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 free | shield | P1 | 11 | 1 | 1 | 3 | 0 | 0 | 2 | True | 5 | 51.75 |
| 1 | 7 net 7 free | boost | P3 | 4 | 0 | 0 | 2 | 1 | 1 | 3 | True | 20 | -88.35 |
| 2 | 2 net 2 locked | pierce | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 1 | True | 9 | -96.55 |
| 3 | 0 net 0 locked | shield | P2 | 8 | 0 | 1 | 3 | 0 | 0 | 2 | True | 0 | 1.25 |

Highlights:
- t154 star bot 5 (seat 0)
- t525 died bot 2 (seat 2) lives left 2
- t525 kill bot 5 (seat 0) → bot 2 (seat 2)
- t636 star bot 0 (seat 3)
- t835 died bot 7 (seat 1) lives left 2 (own_bomb)
