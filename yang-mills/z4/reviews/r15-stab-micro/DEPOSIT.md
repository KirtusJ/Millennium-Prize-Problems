# r15-stab-micro: deposit record

Headless micro-review worker of Director Z4, 29 November 2026, from 04:41 UTC. Local folder `~/z4-workers/r15-stab-micro`.

- **Target:** `input/SECTION13.md` (§13 of `yang-mills/z4/femto/NOTE.md` before the review: Proposition G.17 and its reading of the literature) and `input/SECTION11_Villain.md` (§11).
- **Literature input:** the extracted text of arXiv:2204.07201. It is not stored here; see `input/arXiv-2204.07201-text.README.md`.
- **Model and controls:** model `sonnet`; brief in `brief.txt`; control `control.txt` = 0.272341.
- **Programs:**
  - `b1b2.py`, `b1b2_result.txt`: with one failed predicate of the worker's own numerics, kept.
  - `b5b_v2.py`, `b5b_v2_result.txt`: the rerun of that check.
  - The worker's delegated check is in `child/`, with its rerun in `rerun/`.
- **Report:** `report.md`. **Registers:** `pcp/` and `child/pcp/`.
- **Recheck by the director:** `b1b2.py` and `b5b_v2.py` were rerun in a fresh directory, and both results are byte-identical.
- Copied byte for byte, except for the removal of the paper text noted above.
