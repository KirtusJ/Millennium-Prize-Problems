# Gaussian step for SU(2) on ℤ² × T² with one unit of 't Hooft flux: results

Research direction and responsibility: Kirtus Justus. Computation, proofs and Lean formalisation: Claude (Anthropic). Port Coquitlam, British Columbia, Canada; 22 December 2026, B.C. Pacific Time (PCT, UTC−07:00).

Scope: the free theory defined by stipulations S1–S8 of PLAN.md. Numerical evidence at finite N, not a proof. Nothing here concerns the interacting theory.

## Setting as run

- Stipulations S1, S3–S8 as in PLAN.md.
- S2 as run: N = 2ⁿ from 4 to 256. At each scale the base is a periodic grid of Bg = 32, 64 or 128 blocks of that scale (in place of a fixed base of side 4ℓ). Results at Bg = 32, 64 and 128 agree wherever the fit windows overlap.
- Distances are base distances (maximum norm) in units of the blocks at the scale where the covariance lives. The profile f(r) is the maximum of |C_k(x, y)| over the colour, the component μ, the 16 positions of x inside its block and the small-torus positions of y.

## Validation

| Check | Result |
|---|---|
| Q* is the adjoint of Q | to 2 × 10⁻¹⁵ |
| Γ₁ from the factorised alias formula against real-space recursion | relative error 2 × 10⁻¹¹ |
| Γ₂ from the alias formula against one recursion step from Γ₁ | relative error 7 × 10⁻¹⁶ |
| Fluctuation covariance by the Woodbury form against a dense inverse (4⁴ lattice) | 2 × 10⁻¹⁶ |
| Base decay of the last-scale covariance against the free mass m(N)·N/2 | agree to 0.2% for N = 4 to 64 |

## T1: block fluctuation covariances

**Uniform bound.** For every step k, every N from 4 to 256 and every distance where f(r) is above 10⁻¹⁴ f(0),

|C_k(x, y)| ≤ K e^{−0.4 |x − y|},  with K = sup_x C_k(x, x).

| N | 4 | 8 | 16 | 32 | 64 | 128 | 256 |
|---|---|---|---|---|---|---|---|
| K (largest over steps) | 0.1511 | 1.0677 | 1.2350 | 1.2727 | 1.2819 | 1.2842 | 1.2848 |

The increments of K fall by about a factor of 4 per doubling of N. At a given step k, K does not depend on N.

**Long-range rate.** A fit of f(r) = A r^(−α) e^(−δr) on 8 ≤ r ≤ 30 gives δ by the size of the small torus at the scale of the step:

| Small torus at that scale (blocks) | 4 | 8 | 16 | 32 |
|---|---|---|---|---|
| δ, steps after the first | 0.886–0.887 | 0.57–0.59 | 0.44–0.45 | 0.44–0.45 |
| δ, first step (from Γ₀ = 1/p̂²) | 0.87 | 0.62 | 0.50–0.52 | 0.49–0.50 |

δ levels off once the small torus at that scale has 16 or more blocks, and α moves from 0.5 toward 1.7–1.8, the change expected as the field goes from two-dimensional to four-dimensional behaviour along the base. At the same small-torus size the rate is the same for different N. A straight exponential fit gives window-dependent rates because of the r^(−α) factor; the fits above include it.

## T2: floor at the last scale

c₁ = 1 / max Γ_{n−1}, on the coarse lattice with blocks of side ℓ/2 and a 2 × 2 twisted small torus:

| N | 4 | 8 | 16 | 32 | 64 | 128 | 256 |
|---|---|---|---|---|---|---|---|
| c₁ | 0.72727 | 0.62745 | 0.60664 | 0.60165 | 0.60041 | 0.60010 | 0.60003 |

The differences fall by a factor of about 4 per doubling, so c₁ approaches 0.6000 from above. The minimum is at zero base momentum and the lowest small-torus momentum.

## T3: U(1) control

A neutral field with periodic conditions (U(1) fluctuations, with or without flux) at the last scale: Γ(P)·P² → 1 as the base grid grows (1.169, 1.042, 1.011 for Bg = 16, 32, 64), so the floor is at most 0.0095 at Bg = 64 and tends to 0.

## Stop results

| Stop | Outcome |
|---|---|
| X1: δ or K worsens by more than 10% per doubling without levelling off | Not met. Smallest long-range δ per N: 0.498 (N = 16), 0.451 (32), 0.442 (64), changes of 9% then 2%. K levels off at 1.285. |
| X2: c₁ falls like a power of 1/N | Not met. c₁ → 0.600. |
| X3: U(1) shows a floor | Not met. The U(1) floor tends to 0. |
| X4: averaging incompatible with the twist | Not met (PLAN.md §3). |

## What this does and does not show

- Within S1–S8, the Gaussian block-spin bounds show no dependence on N from 4 to 256. The flux enters only in the last two steps; earlier steps reproduce the untwisted massless constants.
- The last-scale floor is set by the lowest small-torus momentum π/N, which is π/2 in last-scale units, so at the Gaussian level it follows from the kinematics of the twisted boundary conditions.
- The N-dependent losses of the small-torus paper therefore do not originate in the Gaussian part of the problem as set up here. That is consistent with their coming from its coordinates and expansion, but does not show it.
- Open: a proof of T1 and T2 from the explicit factorised formulas; the same bounds in Bałaban's gauge and averaging; the first interacting step; the limit ℓ → ∞.

## Files

`step/gauss.py` (construction), `step/validate.py`, `step/run_t1.py`, `step/run_t2t3.py`, `step/longrange_fit.py`, with outputs `*.out` and `t1_*.json`.
