# Why this MAIN tip

Jacky authorized an official MAIN tip on 2026-12-04 at 10:49:06 HKT (Asia/Hong_Kong). The purpose is to observe admission on agx.cool, including the official timer. Local and VM time gates are reference only.

The file is the cashrnn s021 int8 export from job 146966. It is an int8 export of the #253 rnn-distill student. The best.pt weights sha256 is `631283eabfcbb227b7f344a79d8feb7c4b736deed3b0ca782db36ef8fcd44a03`. The teacher is cash24 s011, weights `729309bd0fb4c2feea8a4e005199b148b65cf128c583610045b8f463d07c0a0f`.

This is not a G1/G2/G3 official-window pass. It is not a proven improvement versus live official poker v11 (`code_hash` `94f279a8c5f8e777783b37c2c8a7665dc12afc43cae4e320f88c129afc19f8b8`). It is not a Nash claim.

Local #253 tighter time margins missed on the export machines and are reference only. On the box, int8 443,741 bytes passed the admitted-v10 gate and missed the tighter margins (load 0.549 vs 0.5, slowest act 0.696 vs 0.6, mean act 0.796 vs 0.65, whole-seat 0.750 vs 0.65). On IT-191, the same int8 size passed the admitted-v10 gate; tighter load missed 0.750 vs 0.5; the other tighter margins passed there (slowest act 0.50, mean act 0.426, whole-seat 0.436). Those local numbers are not platform measurements and do not predict official admission. The inspection write-up in `REPORT.md` recommended not tipping. Jacky authorized the official tip anyway, to observe the official timer on agx.cool.

The posted account is MAIN. The key is `AGX_COOL_API_KEY` taken from the saved environment name `agx_cool_api_key`. The TEST key is not used. Tank is not posted. No seat bar and no time bar in this repository is changed.

The platform admitted the file. POST returned 202 `admission_checking` (`request_id` `bd3920fd-ac65-5b2e-93b7-e6967f0a09c5`). Status then returned `passed`. The confirm POST returned 201, official poker version 12, `code_hash` `4dcd1948c957eb77327cf1acec19aacb6916eb96bc8e0a7e09338cb30f825f2c`. That is the official admission result. It is still not a G1/G2/G3 official-window pass, not a proven improvement versus the previous live official poker v11, and not a Nash claim.
