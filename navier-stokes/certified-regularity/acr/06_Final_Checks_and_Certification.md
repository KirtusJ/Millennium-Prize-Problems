# 6. Final checks and certification

"Certification" here means that the listed checks were executed on the listed objects with the listed results. It is not a statement about the Clay problem and not an endorsement by any body.

## Executed checks

| Check | Command or method | Result |
|---|---|---|
| Lean package | `lake build` of the files in `lean/FPHPM`, Lean 4.33.1, with Mathlib `0df444a3` built from source and required by path | completed, no error. The packaged `lakefile.toml` pins the same revision by address; that route was not run, because the Mathlib cache was not reachable |
| Axioms | `FPHPM/Axioms.lean`, 22 theorems | only `propext`, `Classical.choice`, `Quot.sound` |
| Kernel controls | `lean/controls/*.lean` | both rejected, as required |
| Borrowed definitions | text comparison of seven blocks with `Challenge.lean` of the unforced package | identical |
| Non-vacuity | `FPHPM/NonVacuity.lean` | hypotheses hold for a nonzero solution |
| Verifier reruns | Taylor–Green ν = 3/32 and Kida–Murakami ν = 1/4 rerun with two threads | byte-identical to the first runs |
| Exact residual | `check_exact.py` on step 10 of an N = 6 run | bound above the exact value, relative gap 8 × 10⁻¹² |
| Planted error | one coefficient changed by 10⁻³ | detected by both programs |
| Error recursion | Lean kernel, `humboldt run recursion.txt` and 40-digit arithmetic, for all four tables | agree |
| Independent simulation | `dns.c` | norms agree to six digits at two times for each datum (ν = 3/32 and ν = 1/4) |
| Energy balance of the simulation | integral of ν‖∇u‖² against the energy loss, ν = 0.01 | relative defect 5.4 × 10⁻⁷ up to t = 12 |
| Splendida | five claims, one supplied certificate, three false or altered inputs | accepted and rejected as required |
| Constants of the unforced paper | `consts.py` | agree with the printed bounds |

## Certified

- The statements of the Lean files, relative to the Lean kernel and the three standard axioms.
- The theorem on the Taylor–Green and Kida–Murakami data in the note, relative to its hand proof, to the verifier `cert.c`, to IEEE 754 directed rounding and to the stated accuracy of the library exponential.

## Not certified

- Any of the statements (A), (B), (C) or (D).
- The claim of unforced blow-up, or its negation.
- The claim of forced blow-up, which was read and not rebuilt.
- Priority of the regularity results over all of the literature.

## Disposition

| Claim | Disposition |
|---|---|
| E1 | No defect found in the formal endpoints. Third-party rebuilds reported. Awaiting Clay |
| E2 | Conditional theorem accepted as read. Unconditional claim **unresolved** pending release of the certificate |
| R1 | Accepted by this review at the listed viscosities. Independent review requested |
| R2, R3 | Accepted, formally proved |
| Navier–Stokes problem as a whole | **Not solved here** |

The gates P0–P12 of the program are unaffected.
