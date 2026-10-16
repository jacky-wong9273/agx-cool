# Round 6560 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 3.382e-04. entropy 0.0041.

Partition: 3 5 6 2 / 0 4 7 1

PPO: 0:-0.052 1:0.032 2:-0.040 3:-0.098 4:-0.297 5:-0.314 6:0.104 7:-0.001

Reward terms, mean per network seat: dense +6.75, taken_out -23.23, place -12.50, idle -3.88, star_denied -2.44, total -35.29, idle windows 7.8.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 336026856  ended tick 1200

3/cloak P2 18 (k0 s8 L1 d2) | 5/shield P4 6 (k0 s0 L3 d0) | 6/shield P1 31 (k3 s8 L3 d0) | 2/pierce P3 7 (k1 s1 L1 d2)

m1 tally  kills=4 deaths=4 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 3 net 3 locked | cloak | P2 | 18 | 0 | 8 | 1 | 2 | 0 | 3 | True | 1 | -57.08 |
| 1 | 5 net 5 free | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 18 | -74.25 |
| 2 | 6 net 6 free | shield | P1 | 31 | 3 | 8 | 3 | 0 | 0 | 3 | True | 0 | 71.25 |
| 3 | 2 net 2 locked | pierce | P3 | 7 | 1 | 1 | 1 | 2 | 0 | 2 | True | 10 | -120.71 |

Highlights:
- t164 star bot 3 (seat 0)
- t303 star bot 3 (seat 0)
- t303 star bot 6 (seat 2)
- t317 died bot 3 (seat 0) lives left 2
- t317 kill bot 2 (seat 3) → bot 3 (seat 0)
- t322 died bot 2 (seat 3) lives left 2
- t322 kill bot 6 (seat 2) → bot 2 (seat 3)
- t443 star bot 6 (seat 2)
- t451 star bot 6 (seat 2)
- t505 star bot 2 (seat 3)
- t508 star bot 3 (seat 0)
- t535 star bot 6 (seat 2)
- t787 died bot 2 (seat 3) lives left 1
- t787 kill bot 6 (seat 2) → bot 2 (seat 3)
- t908 died bot 3 (seat 0) lives left 1
- t908 kill bot 6 (seat 2) → bot 3 (seat 0)
- later star pickups omitted (kept the first 8)

## Match 2  seed 598309199  ended tick 1200

0/shield P1 21 (k1 s7 L2 d1) | 4/shield P2 10 (k0 s2 L3 d0) | 7/shield P3 6 (k0 s0 L3 d0) | 1/boost P4 4 (k0 s0 L2 d1)

m2 tally  kills=1 deaths=2 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 0 net 0 locked | shield | P1 | 21 | 1 | 7 | 2 | 1 | 1 | 3 | True | 1 | 22.07 |
| 1 | 4 net 4 free | shield | P2 | 10 | 0 | 2 | 3 | 0 | 0 | 3 | True | 3 | 0.75 |
| 2 | 7 net 7 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 9 | -47.25 |
| 3 | 1 net 1 locked | boost | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 20 | -77.12 |

Highlights:
- t250 star bot 4 (seat 1)
- t259 star bot 0 (seat 0)
- t296 star bot 0 (seat 0)
- t406 died bot 0 (seat 0) lives left 2 (own_bomb)
- t489 star bot 0 (seat 0)
- t1029 star bot 0 (seat 0)
- t1057 star bot 0 (seat 0)
- t1118 star bot 0 (seat 0)
- t1163 star bot 0 (seat 0)
- t1164 died bot 1 (seat 3) lives left 2
- t1164 kill bot 0 (seat 0) → bot 1 (seat 3)
- later star pickups omitted (kept the first 8)
