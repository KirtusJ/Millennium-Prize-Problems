# r12b-allrange-chal: deposit record

Headless challenger worker of Director Z4, run on 29 November 2026 (03:46:56 to 03:51:02 UTC; the PCP check records 245 s). Local folder `~/z4-workers/r12-chal` on the Principal's machine. The name `r12-chal` was already used in this `reviews/` folder by an earlier, unrelated challenge of the flowed free Maxwell field, so this record is deposited as `r12b-allrange-chal`.

- **Target:** `input/STATEMENT.md`, which is §2 (Lemma G.1, Corollary G.2) and §12 of `yang-mills/z4/femto/NOTE.md` as it stood before the challenge (Lemma G.14, Theorem G.15, Hypothesis BZ′, Corollary G.16). The §12 test paragraph was excluded.
- **Brief and prompt:** `brief.txt` and `PROMPT.txt` (shared rules plus brief). Model: `sonnet`, launched by `~/z4-workers/launch.sh r12-chal sonnet` with `Z4_TIMEOUT=2400`.
- **Control:** `control.txt` = 0.272341 (−ln tanh 1 = 0.2723415…).
- **Programs and outputs:**
  - `p1_matrix.py`, `result_p1.txt`: first version. Its predicate failed through the worker's own coding error; kept.
  - `p1b_matrix.py`, `result_p1b.txt`: corrected version.
  - `p2_chain.py`, `result_p2.txt`: the chain checks.
  - The worker's delegated search is in `child/`.
- **Report:** `report.md`. **Register:** `pcp/` and `child/pcp/`. **Parent run log:** `parent_check.log`.
- **Recheck by the director:** `p2_chain.py` and `p1b_matrix.py` were rerun in a fresh directory, and both outputs are byte-identical to the deposited ones after removing carriage returns.
- Copied byte for byte from the local folder. Same model family as the author: this reduces exposure and is not independent review.
