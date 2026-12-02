# poker traces

`main` does not store match dumps. Training and match data live on the revision’s train branch, inside that version’s folder.

`2026-12-02_cash24_s011_fast_main_tip/` is the unmerged receipt for the cash-nn s011 faster-loader bytes. `poker/runscript.js` in that receipt is the byte copy of `cash24_best_fast.js` (sha256 `c25b7c72f733932db5779bf19898e954b338ebe7bf1e0563f8e0589c89e1c8da`). The MAIN admission check rejected those bytes (`init_failed`, `request_id` `ba8525f3-9fe7-525f-b3d3-95dc95559b19`). No confirm was sent, and live MAIN poker stayed version 11. The directory records the local QuickJS projection over the 2 s init cap and the 0.2 s act cap, that those times were not measured on agx.cool, and that the init failure is not claimed fixed. It records that there is no official-trace comparison and no live v11 comparison, and that the self-play composite is inflated by the station panel. It does not claim a G1, G2, or G3 official-window pass. It is not the rejected old-loader receipt in `2026-12-02_cash24_s011_main_tip/`, which is PR #250 and is not in this tree.

`2026-11-06_20hkt_readonly.json` is the 20:32 HKT read-only health snapshot for MAIN v10 and the TEST fold/check tip. It is not a match dump.

`2026-11-07_12hkt_readonly.json` is the 12:40 HKT read-only health snapshot for the same MAIN v10 hash and the same TEST tip. It is not a match dump.

`2026-11-07_16hkt_readonly.json` is the 16:24 HKT read-only health snapshot for the same MAIN v10 hash and the same TEST tip. It is not a match dump.

`2026-11-07_20hkt_readonly.json` is the 20:31 HKT read-only health snapshot for the same MAIN v10 hash and the same TEST tip. It is not a match dump. Poker autonomy still waits for a verifiable v11 on MAIN.

`2026-11-08_08hkt_readonly.json` is the 08:18 HKT read-only health snapshot for the same MAIN v10 hash and the same TEST tip. It is not a match dump. Poker autonomy still waits for a verifiable v11 on MAIN.

`2026-11-08_12hkt_readonly.json` is the 12:22 HKT read-only health snapshot for the same MAIN v10 hash and the same TEST tip. It is not a match dump. Poker autonomy still waits for a verifiable v11 on MAIN.

`2026-11-08_16hkt_readonly.json` is the 16:12 HKT read-only health snapshot for the same MAIN v10 hash and the same TEST tip. It is not a match dump. Poker autonomy still waits for a verifiable v11 on MAIN.

`2026-11-08_20hkt_readonly.json` is the 20:36 HKT read-only health snapshot for the same MAIN v10 hash and the same TEST tip. It is not a match dump. Poker autonomy still waits for a verifiable v11 on MAIN.

`2026-11-09_04hkt_readonly.json` is the 04:47 HKT read-only health snapshot for the same MAIN v10 hash and the same TEST tip. It is not a match dump. Poker autonomy still waits for a verifiable v11 on MAIN.

`2026-11-09_08hkt_readonly.json` is the 08:46 HKT read-only health snapshot for the same MAIN v10 hash and the same TEST tip. It is not a match dump. Poker autonomy still waits for a verifiable v11 on MAIN.

`2026-11-09_12hkt_readonly.json` is the 12:43 HKT read-only health snapshot for the same MAIN v10 hash and the same TEST tip. It is not a match dump. Poker autonomy still waits for a verifiable v11 on MAIN.

`2026-11-09_16hkt_readonly.json` is the 16:45 HKT read-only health snapshot for the same MAIN v10 hash and the same TEST tip. It is not a match dump. Poker autonomy still waits for a verifiable v11 on MAIN.

Daily consolidate previously used `data/poker/` on `dev`. That path is retired for new runs.

`2026-11-10_08hkt_readonly.json` is the 08:46 HKT read-only snapshot for MAIN v10. It hash-checks one completed export and does not recompute the mbb window. It is not a match dump.
