# Round 9720 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 1.017e-04. entropy 0.0013.

Partition: 4 1 6 5 / 3 2 0 7

PPO: 0:-0.027 1:-0.161 2:-0.062 3:0.101 4:-0.101 5:-0.049 6:-0.085 7:0.030

Reward terms, mean per network seat: dense +5.44, taken_out -26.49, place -12.50, idle -5.00, star_denied -1.62, total -40.18, idle windows 10.0.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 211608817  ended tick 1200

4/shield P3 6 (k0 s0 L3 d0) | 1/boost P4 6 (k0 s0 L3 d0) | 6/shield P2 11 (k1 s2 L2 d1) | 5/shield P1 15 (k1 s4 L2 d1)

m1 tally  kills=2 deaths=2 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 4 net 4 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 24 | -64.50 |
| 1 | 1 net 1 locked | boost | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 24 | -63.50 |
| 2 | 6 net 6 free | shield | P2 | 11 | 1 | 2 | 2 | 1 | 0 | 2 | True | 3 | -23.00 |
| 3 | 5 net 5 free | shield | P1 | 15 | 1 | 4 | 2 | 1 | 0 | 1 | True | 2 | 16.85 |

Highlights:
- t162 star bot 5 (seat 3)
- t207 star bot 5 (seat 3)
- t489 died bot 5 (seat 3) lives left 2
- t489 kill bot 6 (seat 2) → bot 5 (seat 3)
- t746 star bot 5 (seat 3)
- t750 star bot 5 (seat 3)
- t784 star bot 6 (seat 2)
- t809 star bot 6 (seat 2)
- t851 died bot 6 (seat 2) lives left 2
- t851 kill bot 5 (seat 3) → bot 6 (seat 2)

## Match 2  seed 433191848  ended tick 1200

3/cloak P3 8 (k0 s4 L0 d3) | 2/pierce P2 15 (k3 s0 L3 d0) | 0/shield P1 24 (k2 s8 L1 d2) | 7/shield P4 6 (k0 s0 L3 d0)

m2 tally  kills=5 deaths=5 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 3 net 3 locked | cloak | P3 | 8 | 0 | 4 | 0 | 3 | 0 | 0 | False | 2 | -122.66 |
| 1 | 2 net 2 locked | pierce | P2 | 15 | 3 | 0 | 3 | 0 | 0 | 2 | True | 15 | -2.00 |
| 2 | 0 net 0 locked | shield | P1 | 24 | 2 | 8 | 1 | 2 | 0 | 3 | True | 0 | 5.38 |
| 3 | 7 net 7 free | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 10 | -68.00 |

Highlights:
- t236 star bot 0 (seat 2)
- t341 died bot 3 (seat 0) lives left 2
- t341 kill bot 2 (seat 1) → bot 3 (seat 0)
- t444 died bot 0 (seat 2) lives left 2
- t444 kill bot 2 (seat 1) → bot 0 (seat 2)
- t571 star bot 3 (seat 0)
- t778 star bot 3 (seat 0)
- t807 star bot 0 (seat 2)
- t809 died bot 3 (seat 0) lives left 1
- t809 kill bot 0 (seat 2) → bot 3 (seat 0)
- t852 star bot 0 (seat 2)
- t872 star bot 0 (seat 2)
- t926 died bot 0 (seat 2) lives left 1
- t926 kill bot 2 (seat 1) → bot 0 (seat 2)
- t943 star bot 3 (seat 0)
- t959 star bot 3 (seat 0)
- t1061 died bot 3 (seat 0) lives left 0
- t1061 kill bot 0 (seat 2) → bot 3 (seat 0)
- later star pickups omitted (kept the first 8)
