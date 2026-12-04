# Existence and mass gap for four-dimensional quantum Yang–Mills theory: givens, stipulations, and conditional theorems

Kirtus Justus, Theoretical Physicist, Port Coquitlam, British Columbia, Canada. Part of the research program [From Prephysical Hypotheses to Physical Models](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models). 4 December 2026.

The paper does not solve the Yang–Mills problem and proves no mass gap. It sorts what a solution may take as given (theorems of record, and separately the October 2026 construction as its assessors describe it) from what must still be supplied, states the missing part as inequalities between Euclidean correlation functions, and proves the implications between the two. It has not been peer reviewed.

- [Paper (PDF)](Existence%20and%20mass%20gap%20for%20four-dimensional%20quantum%20Yang-Mills%20theory.pdf)
- [Source (LaTeX)](source/): `main.tex` with one file per section; three passes of `pdflatex main.tex`.
- [Supplementary material](supplement/README.md): the Lean file, the numerical checks and the internal review records.

## What is proved, and from what

| Result | Hypotheses | Statement |
|---|---|---|
| Theorem A | lattice states, lattice fields, convergence of their correlation functions away from coinciding points (L1–L3); then a gap uniform in physical units (L4), non-triviality (L5), rotation invariance and regularity (L6, L7) | Hilbert space, vacuum and Hamiltonian of the limit; unique vacuum and no spectrum in (0, m); finite mass with upper bounds; Wightman theory with the relativistic form of the gap |
| Theorem B | statements E1 and E4–E8 (and E2 for part (v)) taken from the assessment of the October 2026 construction; the stipulation Σ(m) | Σ(m) is equivalent to a gap of the selected phase's Euclidean Hamiltonian and implies the relativistic gap and a finite mass; the gap of the mixed limit is the gap of almost every phase; clustering of the mixed limit leaves one phase |
| Theorem C | L1–L3 | the lattice gap in lattice units is at most (Δ + o(1)) times the lattice spacing; a bound uniform in lattice units forces a trivial limit |

Every hypothesis marked "stipulation" in the paper is unproved. The construction of October 2026 is not verified here.
