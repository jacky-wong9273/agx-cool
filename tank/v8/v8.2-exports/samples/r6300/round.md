# Round 6300 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 3.713e-04. entropy 0.0043.

Partition: 3 0 7 1 / 4 6 5 2

PPO: 0:0.030 1:-0.092 2:0.011 3:-0.056 4:-0.081 5:0.206 6:-0.125 7:-0.450

Reward terms, mean per network seat: dense +3.56, taken_out -9.49, place -12.50, idle -2.62, star_denied -1.41, total -22.46, idle windows 5.2.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 514988804  ended tick 1200

3/cloak P2 6 (k0 s0 L3 d0) | 0/shield P3 6 (k0 s0 L3 d0) | 7/shield P1 11 (k1 s1 L3 d0) | 1/boost P4 4 (k0 s0 L2 d1)

m1 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 3 net 3 locked | cloak | P2 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 4 | -23.25 |
| 1 | 0 net 0 locked | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 3 | -21.75 |
| 2 | 7 net 7 free | shield | P1 | 11 | 1 | 1 | 3 | 0 | 0 | 2 | True | 4 | 52.50 |
| 3 | 1 net 1 locked | boost | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 2 | True | 7 | -103.00 |

Highlights:
- t580 died bot 1 (seat 3) lives left 2
- t580 kill bot 7 (seat 2) → bot 1 (seat 3)
- t1200 star bot 7 (seat 2)

## Match 2  seed 11271354  ended tick 1200

4/shield P2 10 (k0 s3 L2 d1) | 6/shield P1 27 (k1 s9 L3 d0) | 5/shield P4 6 (k0 s0 L3 d0) | 2/pierce P3 10 (k0 s2 L3 d0)

m2 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 4 net 4 free | shield | P2 | 10 | 0 | 3 | 2 | 1 | 0 | 3 | True | 1 | -37.89 |
| 1 | 6 net 6 free | shield | P1 | 27 | 1 | 9 | 3 | 0 | 0 | 2 | True | 6 | 66.25 |
| 2 | 5 net 5 free | shield | P4 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 7 | -67.00 |
| 3 | 2 net 2 locked | pierce | P3 | 10 | 0 | 2 | 3 | 0 | 0 | 1 | True | 10 | -45.50 |

Highlights:
- t527 star bot 4 (seat 0)
- t527 star bot 6 (seat 1)
- t538 died bot 4 (seat 0) lives left 2
- t538 kill bot 6 (seat 1) → bot 4 (seat 0)
- t575 star bot 6 (seat 1)
- t653 star bot 6 (seat 1)
- t709 star bot 6 (seat 1)
- t783 star bot 6 (seat 1)
- t821 star bot 6 (seat 1)
- t880 star bot 2 (seat 3)
- later star pickups omitted (kept the first 8)
