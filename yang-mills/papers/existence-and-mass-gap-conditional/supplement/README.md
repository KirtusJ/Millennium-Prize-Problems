# Supplementary material

For the paper *Existence and mass gap for four-dimensional quantum Yang–Mills theory: givens, stipulations, and conditional theorems* (Kirtus Justus, 4 December 2026).

## Lean

`lean/YmGs.lean` (Lean 4.12.0, Mathlib v4.12.0) and its output `lean/YmGs.out`. Three elementary lemmas: `contraction_of_doubling_general`, `boost_energy_below`, `tilt_bound` (Appendix A of the paper).

Run from a Mathlib v4.12.0 project directory:

```bash
lake env lean /path/to/YmGs.lean
```

Exit code 0; seven `#print axioms` lines, each `[propext, Classical.choice, Quot.sound]`; one linter warning (an unused hypothesis kept in the statement). SHA-256 of `YmGs.lean`: `60ef995f91328a0732ab3d4682f7168a09143eac82f4b284c42f97199764a4e6`. Compiled twice in separate runs with the same output.

## Numerical checks

`checks/ym_gs_checks_v2.py` (Python 3.13, numpy 2.5.3; seed 20261204; predicates in the header). It tests formulas on finite models and proves nothing.

```bash
python3 checks/ym_gs_checks_v2.py /path/to/fresh/directory
```

- `checks/ym_gs_checks_result.json`: result of version 2, all fourteen predicates hold; two runs in fresh directories gave identical bytes (SHA-256 `6e0db40ee412bdb3d7c6fffaa4b5ee31c807feb03961110b30412862ad187708`).
- `checks/ym_gs_checks_v1.py` and `checks/ym_gs_checks_result_v1_FAILED.json`: the first version and its result, in which predicates P1 and P1c failed through two defects of the program (described in the header of version 2 and in Appendix B of the paper). Kept.

- `checks/ym_gs_mixture_checks_v1.py` and `checks/ym_gs_mixture_checks_result.json`: mixture checks computed on the actual quotient (ten predicates, all hold; two runs in fresh directories gave identical bytes, SHA-256 `f3b91a9f2228aacfd657a8ea23f7a1ffd9efb7fe0d0e4f7ba46bb866899eed32`). They replace predicates P4(b)–(d) of version 2, which a reviewer found did not compute what their description said (Appendix B of the paper). Version 2 and its result are unchanged.

```bash
python3 checks/ym_gs_mixture_checks_v1.py /path/to/fresh/directory
```

## Review records

`reviews/` holds the reports of the internal reviewers (instances of the assisting language model given the paper text only), their programs and result files, and the record of the rerun of each program. Agreement among instances of one model is not independent review.
