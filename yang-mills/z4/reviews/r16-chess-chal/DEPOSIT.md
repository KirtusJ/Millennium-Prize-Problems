# r16-chess-chal: deposit record

Headless challenger worker of Director Z4, run on 29 November 2026 from 04:54:04 to 05:11:32 UTC. Local folder `~/z4-workers/r16-chess-chal`.

- **Target:** `input/STATEMENT.md`, which is §14 of `yang-mills/z4/femto/NOTE.md` (Lemma G.18, Corollary G.19) before the challenge, without its test paragraph.
- **Model and controls:** model `sonnet`; brief in `brief.txt`; control `control.txt` = 0.272341.
- **Programs and outputs:**
  - `p1_reflection_positivity.py` with `r1_reflection.txt`;
  - `p2_chessboard.py` with `r2_chessboard.txt`: the exact finite-group chessboard tests;
  - `p3_bounds.py` with `r3_bounds.txt`;
  - helper `lat.py`.
  - The worker's delegated recomputation of the table is in `child/`.
- **Report:** `report.md`. **Registers:** `pcp/` and `child/pcp/`.
- **Recheck by the director:** all three programs were rerun in a fresh directory, and all three outputs are byte-identical to the deposited ones after removing carriage returns.
- Copied byte for byte from the local folder.
