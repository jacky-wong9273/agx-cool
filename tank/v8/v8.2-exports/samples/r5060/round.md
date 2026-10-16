# Round 5060 / 10000

Seed 20261015. Map arena. Ticks 1200. Reward default. Hidden 256. lr 5.416e-04. entropy 0.0054.

Partition: 5 4 1 6 / 7 0 2 3

PPO: 0:-0.132 1:0.018 2:-0.128 3:-0.036 4:-0.096 5:-0.600 6:-0.085 7:0.027

Reward terms, mean per network seat: dense +4.00, taken_out -11.30, place -12.50, idle -4.00, star_denied -1.50, total -25.30, idle windows 8.0.

P1 is first. Score is official points (3×kills + 2×stars + 2×lives).
A seat cell is `bot/loadout Pplace score (k kills, s stars, L lives, d deaths)`.
Reward is that seat's training return for the match (all terms, undiscounted). Ties share the place bonus.

## Match 1  seed 445806440  ended tick 1200

5/shield P2 11 (k1 s1 L3 d0) | 4/shield P3 6 (k0 s0 L3 d0) | 1/boost P4 4 (k0 s0 L2 d1) | 6/shield P1 16 (k0 s5 L3 d0)

m1 tally  kills=1 deaths=1 suicides=0

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 5 net 5 free | shield | P2 | 11 | 1 | 1 | 3 | 0 | 0 | 1 | True | 4 | 0.75 |
| 1 | 4 net 4 free | shield | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 3 | True | 19 | -51.50 |
| 2 | 1 net 1 locked | boost | P4 | 4 | 0 | 0 | 2 | 1 | 0 | 2 | True | 6 | -87.64 |
| 3 | 6 net 6 free | shield | P1 | 16 | 0 | 5 | 3 | 0 | 0 | 3 | True | 5 | 57.25 |

Highlights:
- t200 star bot 6 (seat 3)
- t268 star bot 5 (seat 0)
- t725 star bot 6 (seat 3)
- t755 star bot 6 (seat 3)
- t927 died bot 1 (seat 2) lives left 2
- t927 kill bot 5 (seat 0) → bot 1 (seat 2)
- t929 star bot 6 (seat 3)
- t970 star bot 6 (seat 3)

## Match 2  seed 555382558  ended tick 1200

7/shield P4 4 (k0 s0 L2 d1) | 0/shield P2 14 (k2 s1 L3 d0) | 2/pierce P3 6 (k0 s0 L3 d0) | 3/cloak P1 20 (k0 s9 L1 d2)

m2 tally  kills=2 deaths=3 suicides=1

| Seat | Bot | Loadout | Place | Score | Kills | Stars | Lives | Deaths | Suicides | HP | Alive | Idle windows | Reward |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| 0 | 7 net 7 free | shield | P4 | 4 | 0 | 0 | 2 | 1 | 1 | 3 | True | 13 | -74.41 |
| 1 | 0 net 0 locked | shield | P2 | 14 | 2 | 1 | 3 | 0 | 0 | 3 | True | 4 | 3.75 |
| 2 | 2 net 2 locked | pierce | P3 | 6 | 0 | 0 | 3 | 0 | 0 | 1 | True | 10 | -48.50 |
| 3 | 3 net 3 locked | cloak | P1 | 20 | 0 | 9 | 1 | 2 | 0 | 3 | True | 3 | -2.13 |

Highlights:
- t310 star bot 3 (seat 3)
- t403 died bot 3 (seat 3) lives left 2
- t403 kill bot 0 (seat 1) → bot 3 (seat 3)
- t492 star bot 3 (seat 3)
- t616 star bot 3 (seat 3)
- t740 star bot 3 (seat 3)
- t753 star bot 3 (seat 3)
- t898 died bot 3 (seat 3) lives left 1
- t898 kill bot 0 (seat 1) → bot 3 (seat 3)
- t1026 star bot 3 (seat 3)
- t1061 star bot 0 (seat 1)
- t1076 star bot 3 (seat 3)
- t1158 died bot 7 (seat 0) lives left 2 (own_bomb)
- later star pickups omitted (kept the first 8)
