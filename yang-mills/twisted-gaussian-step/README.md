# Gaussian step for SU(2) on ℤ² × T² with one unit of 't Hooft flux

Research direction and responsibility: Kirtus Justus. Computation, proofs and Lean formalisation: Claude (Anthropic). Port Coquitlam, British Columbia, Canada; 22 December 2026, B.C. Pacific Time (PCT, UTC−07:00).

This is a construction with stated stipulations and a fixed geometry. It proves no mass gap and makes no claim about the interacting theory. Its purpose is to test whether the Gaussian part of a block-spin analysis on a small twisted torus has constants independent of the number N of lattice sites around the torus. The small-torus preprint arXiv:2612.00849 obtains its lattice gap only for each fixed N.

## Setting

The quadratic part of the SU(2) Wilson action at the flat twisted connection on ℤ² × (ℤ/N)², in Feynman gauge, blocked in factors of 2 with line-and-block averaging until the blocks have side ℓ/2, where ℓ = Na is the side of the small torus. The eight stipulations are listed in [PLAN.md](PLAN.md), each one adopted and none derived.

## Results

- **Numerical ([RESULTS.md](RESULTS.md)).** For N = 4 to 256, the block fluctuation covariances satisfy |C_k(x, y)| ≤ 1.285 e^{−0.4 |x−y|} at every scale. The last-scale floor approaches 0.600, and the U(1) control has no floor. None of the four stop conditions in the plan is met.
- **Proved ([PROOF.md](PROOF.md), Theorem A).** For every N = 2ⁿ ≥ 4, the last-scale effective quadratic form is bounded below by [1/(N² sin²(π/2N)) + 4/3]⁻¹ ≥ 0.568. The twist enters the proof at one point, which is why no such floor holds for U(1).
- **Computer-assisted (PROOF.md, Theorem B).** The first-step fluctuation covariance satisfies |C₁(x, y)| ≤ 8.89 e^{−0.049 d} for every N and every twist. Its one numerical input is a floating-point branch-and-bound without interval arithmetic.
- **Reduction (PROOF.md, Lemma 5).** On the twisted lattice, every block quantity is the untwisted ℤ⁴ quantity evaluated at the allowed momenta. Uniformity in N of the block constants is therefore the classical question of uniformity in the number of steps for the massless Gaussian block-spin transformation on ℤ⁴, which stays open here.
- **Lean ([lean/GaussFloor.lean](lean/GaussFloor.lean)).** Theorem A for the explicit alias-sum expression of the last-scale covariance, in the form Γ ≤ 1/(N² sin²(π/2N)) + 4/3 and Γ ≤ 1.775. It has no `sorry` and uses only the standard axioms. The derivation of that expression from the lattice Gaussian measure is not formalised; it is checked numerically.

## Open

- Uniform-in-k decay of the effective quadratic form for the later steps (PROOF.md, final section).
- The same bounds in Bałaban's gauge and averaging.
- The first interacting renormalisation step, and the limit ℓ → ∞.

## Files

- `checks/`: free twisted spectrum, U(1) control, compatibility of the averaging with the twist.
- `step/`: construction of the block covariances (`gauss.py`), validation and all runs.
- `proof/`: checks for Lemmas 3 and 5, Theorem A, the branch-and-bound and the Combes–Thomas constants.
- `lean/`: the formalisation and its cross-check against `step/gauss.py`.
