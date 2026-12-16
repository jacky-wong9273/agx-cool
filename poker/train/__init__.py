"""Neural-network trainer for the `poker.sim` cash table (`poker-4-cash` / `rsi-poker-4.1`).

League self-play PPO on one GPU, sized for a 24-hour run on an RTX 4080 16 GB.
Players see only `CashTable.observation(seat)`. The design and budget math are
in `docs/poker/DESIGN_cash_nn_trainer.md`; run commands are in `README.md`.
Nothing here reads or writes `poker/runscript.js`; `export_js` writes a separate,
new `act(view)` file.
"""
