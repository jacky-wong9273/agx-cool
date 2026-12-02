# poker traces

`main` does not store match dumps. Training and match data live on the revision’s train branch, inside that version’s folder.

`2026-12-02_cash24_s011_v2_main_tip/` is the unmerged receipt for the cash-nn s011 base85-loader bytes. `poker/runscript.js` in that receipt is the byte copy of `cash24_best_v2.js` (sha256 `71cb483c54453fe5206a8f54badf5accd38b1edf53934539fe721a8014e114b5`, 3,410,308 bytes). The MAIN admission check rejected those bytes (`init_failed`, `request_id` `ede4de33-415e-5bc9-b00a-652f84a8e6f4`). No confirm was sent, and live MAIN poker stayed version 11, `code_hash` `94f279a8c5f8e777783b37c2c8a7665dc12afc43cae4e320f88c129afc19f8b8`. The directory records a local quickjs 1.19.4 init gate pass on the export machine (not agx.cool) and that the 0.2 s act budget is still exceeded there. It does not claim the init failure is fixed on agx.cool. It records that there is no official-trace comparison and no live v11 comparison, and that the self-play composite is inflated by the station panel. It does not claim a G1, G2, or G3 official-window pass. It is not the rejected old-loader receipt in `2026-12-02_cash24_s011_main_tip/` (PR #250) and not the rejected faster-loader receipt in `2026-12-02_cash24_s011_fast_main_tip/` (PR #251). Those receipts are not in this tree.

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
