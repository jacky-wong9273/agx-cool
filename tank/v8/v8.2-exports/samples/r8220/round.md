# Round 8220 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 1.686e-04. entropy 0.0026.

Partition: 4 7 2 1 / 3 6 5 0

PPO: 0:0.108 1:0.062 2:-0.052 3:0.025 4:0.011 5:-0.054 6:0.062 7:-0.188

Reward terms, mean per network seat: dense +2.94, taken_out -4.27, place -12.50, idle -5.94, star_denied -1.12, total -20.89, idle windows 11.9.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 588897620  ended tick 1200

4/shield P3 6 (k0 s0 L3 d0) | 7/shield P1 25 (k1 s9 L2 d1) | 2/pierce P4 6 (k0 s0 L3 d0) | 1/boost P2 7 (k1 s0 L2 d1)

m1 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 4 net 4 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 23 | -63.75 |
| 1 | 7 net 7 free | shield | P1 | 25 | 1 | 9 | 2 | 1 | 0 | 2 | True | 4 | 35.20 |
| 2 | 2 net 2 locked | pierce | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 24 | -64.25 |
| 3 | 1 net 1 locked | boost | P2 | 7 | 1 | 0 | 2 | 1 | 0 | 0 | False | 19 | -12.61 |

Highlights:
- t226 star bot 7 (seat 1)
- t250 star bot 7 (seat 1)
- t465 star bot 7 (seat 1)
- t477 star bot 7 (seat 1)
- t558 star bot 7 (seat 1)
- t721 died bot 7 (seat 1) lives left 2
- t721 kill bot 1 (seat 3) → bot 7 (seat 1)
- t864 star bot 7 (seat 1)
- t889 star bot 7 (seat 1)
- t928 star bot 7 (seat 1)
- t1175 died bot 1 (seat 3) lives left 2
- t1175 kill bot 7 (seat 1) → bot 1 (seat 3)
- later star pickups omitted (kept the first 8)

## Match 2  seed 516303761  ended tick 1200

3/cloak P2 8 (k0 s1 L3 d0) | 6/shield P3 6 (k0 s0 L3 d0) | 5/shield P4 6 (k0 s0 L3 d0) | 0/shield P1 10 (k0 s2 L3 d0)

m2 tally  kills=0 deaths=0 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 3 net 3 locked | cloak | P2 | 8 | 0 | 1 | 3 | 0 | 0 | 1 | True | 3 | -1.00 |
| 1 | 6 net 6 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 1 | -52.25 |
| 2 | 5 net 5 free | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 21 | -61.25 |
| 3 | 0 net 0 locked | shield | P1 | 10 | 0 | 2 | 3 | 0 | 0 | 1 | True | 0 | 52.75 |

Highlights:
- t118 star bot 0 (seat 3)
- t264 star bot 0 (seat 3)
- t325 star bot 3 (seat 0)
