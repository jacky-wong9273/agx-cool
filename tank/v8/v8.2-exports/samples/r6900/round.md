# Round 6900 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 2.971e-04. entropy 0.0038.

Partition: 7 0 1 5 / 6 2 4 3

PPO: 0:0.005 1:0.026 2:0.009 3:-0.093 4:0.066 5:0.047 6:-0.305 7:-0.332

Reward terms, mean per network seat: dense +6.25, taken_out -20.05, place -12.50, idle -2.50, star_denied -2.16, total -30.96, idle windows 5.0.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 936921737  ended tick 1200

7/shield P2 15 (k3 s0 L3 d0) | 0/shield P1 20 (k0 s9 L1 d2) | 1/boost P4 9 (k1 s1 L2 d1) | 5/shield P3 13 (k1 s4 L1 d2)

m1 tally  kills=5 deaths=5 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 7 net 7 free | shield | P2 | 15 | 3 | 0 | 3 | 0 | 0 | 1 | True | 2 | 3.50 |
| 1 | 0 net 0 locked | shield | P1 | 20 | 0 | 9 | 1 | 2 | 0 | 1 | True | 2 | 1.05 |
| 2 | 1 net 1 locked | boost | P4 | 9 | 1 | 1 | 2 | 1 | 0 | 2 | True | 5 | -106.22 |
| 3 | 5 net 5 free | shield | P3 | 13 | 1 | 4 | 1 | 2 | 0 | 2 | True | 2 | -83.94 |

Highlights:
- t319 star bot 0 (seat 1)
- t350 star bot 0 (seat 1)
- t364 died bot 1 (seat 2) lives left 2
- t364 kill bot 7 (seat 0) → bot 1 (seat 2)
- t451 star bot 1 (seat 2)
- t525 star bot 0 (seat 1)
- t545 died bot 0 (seat 1) lives left 2
- t545 kill bot 7 (seat 0) → bot 0 (seat 1)
- t646 star bot 5 (seat 3)
- t650 star bot 5 (seat 3)
- t692 died bot 5 (seat 3) lives left 2
- t692 kill bot 1 (seat 2) → bot 5 (seat 3)
- t794 star bot 5 (seat 3)
- t810 star bot 0 (seat 1)
- t908 died bot 0 (seat 1) lives left 1
- t908 kill bot 5 (seat 3) → bot 0 (seat 1)
- t1021 died bot 5 (seat 3) lives left 1
- t1021 kill bot 7 (seat 0) → bot 5 (seat 3)
- later star pickups omitted (kept the first 8)

## Match 2  seed 731200108  ended tick 1200

6/boost P1 21 (k1 s6 L3 d0) | 2/pierce P3 6 (k0 s0 L3 d0) | 4/shield P2 12 (k0 s3 L3 d0) | 3/cloak P4 4 (k0 s0 L2 d1)

m2 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 6 net 6 free | boost | P1 | 21 | 1 | 6 | 3 | 0 | 0 | 1 | True | 0 | 63.25 |
| 1 | 2 net 2 locked | pierce | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 2 | True | 12 | -48.75 |
| 2 | 4 net 4 free | shield | P2 | 12 | 0 | 3 | 3 | 0 | 0 | 2 | True | 6 | 1.00 |
| 3 | 3 net 3 locked | cloak | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 3 | True | 11 | -77.55 |

Highlights:
- t237 star bot 6 (seat 0)
- t257 star bot 6 (seat 0)
- t412 star bot 6 (seat 0)
- t784 star bot 6 (seat 0)
- t800 star bot 6 (seat 0)
- t1065 star bot 4 (seat 2)
- t1107 died bot 3 (seat 3) lives left 2
- t1107 kill bot 6 (seat 0) → bot 3 (seat 3)
- t1107 star bot 4 (seat 2)
- t1152 star bot 4 (seat 2)
- later star pickups omitted (kept the first 8)
