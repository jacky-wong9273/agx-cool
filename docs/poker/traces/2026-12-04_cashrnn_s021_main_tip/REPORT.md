# Poker runs inspection, IT-191, 2026-12-04 (HKT)

Recommendation: DO NOT TIP. The #253 export_rnn wrote nothing for the trained cashrnn best.pt (s021).
int8 passes the admitted-v10 gate but fails the tighter #253 margins on this box. The same box also fails
those margins for the random-weights seed-7 smoke that the design VM passed, so the margin result is
machine-dependent. It is not a platform measurement.

## Runs (IT-191 C:\Users\jackywong\Projects\~\poker-caiduo-v2\runs), all copied 2026-12-04 10:15 HKT
- cash24 (old full24h, job 146369): best.pt file sha256 c0fe3f0f..., teacher weights sha256 729309bd... Not a candidate.
- cashrnn (rnn-distill, slurm job 146966 on gpu-4080-401, start 2026-12-03 10:01 HKT, finished_at 2026-12-04 09:45:51 HKT):
  23.736 h, 1838 updates, 29,032,011 hands, actor_restarts 0, no traceback in log.
  best.pt = snapshot s021 (weights sha256 631283eabfcbb227b7f344a79d8feb7c4b736deed3b0ca782db36ef8fcd44a03), periodic score 13720.4 (1000 decks).
  final.pt = latest.pt weights (sha256 73ffb512a7bd23112398f51416a41cc26e6dc2aa3938e9b81ae04d364ed5ff8b), final eval 13262.8 (4000 decks).
  207,240 params, 173,956 exported. Teacher = cash24 best.pt (s011) weights 729309bd..., verified.
- Earlier failed job 146965 (untracked root file poker-cash-rnn-24h-146965.err): "teacher checkpoint runs/cash24/best.pt not found".

## Export (box, #253 source at 5197070d, LF-normalized; v10 reference sha256 9fb1d1cd..., 1,184,992 bytes)
python -m poker.train.export_rnn --ckpt it191/runs/cashrnn/best.pt --out export/cashrnn_best.js ...  -> exit 1, nothing written
int8: 443,741 bytes (0.374x); load 29.3 ms vs 53.4 (0.549x); v10-gate max/max 0.192x; margin act_max 0.696x; mean 10.74 vs 13.49 ms (0.796x);
      seat run 9.63 vs 12.84 s (0.750x); 6+425 proxy 4.74 vs 6.05 s (0.783x); heap 1.4 MiB; 6/6 contexts.
      v10 gate: PASS. Margins (<=0.5/0.5/0.6/0.65/0.65): FAIL.
f32 918,070 B and f16 599,685 B: fail v10 load gate (1.12x, 1.47x) and margins.
Diagnostic int8 render (not gated, NOT a tip): sha256 4dcd1948c957eb77327cf1acec19aacb6916eb96bc8e0a7e09338cb30f825f2c.
Node parity 1050 views: pass (0 mismatches, 0 illegal, 0 free-check folds).

## Live official
Public entries API ~10:21 HKT: jacky-wong9273 version 11, code_hash_short 94f279a8c5f8.
