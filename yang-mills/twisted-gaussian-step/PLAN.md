# Gaussian step for SU(2) on ℤ² × T² with one unit of 't Hooft flux: plan

Research direction and responsibility: Kirtus Justus. Computation, proofs and Lean formalisation: Claude (Anthropic). Port Coquitlam, British Columbia, Canada; 22 December 2026, B.C. Pacific Time (PCT, UTC−07:00).

Scope: a construction with stated stipulations and a fixed geometry. It is not a derivation of a mass gap, and no result below is claimed for the interacting theory.

## 1. What the step is

The free (Gaussian) theory obtained from the SU(2) Wilson action by keeping its quadratic part at the twisted flat connection, on ℤ² × (ℤ/N)², decomposed into block-spin scales from the lattice spacing a up to blocks of fixed physical size. The step asks whether the bounds that an interacting renormalisation step would need (block covariances, and the lower bound at the last scale) hold with constants independent of N.

The unblocked free propagator is explicit by Fourier transform, so the content of the step is the scale-by-scale structure, not the free propagator itself.

## 2. Stipulations

Each item is adopted, not derived.

- **S1 (model).** Gauge group SU(2), Wilson plaquette action with twist factors z_p, β = 4/g₀².
- **S2 (geometry).** Λ_N = ℤ² × (ℤ/N)², spacing a, small-torus side ℓ = Na held fixed, N = 2ⁿ with n = 2, …, 6 (N = 4 to 64). Finite-volume runs use a periodic base (ℤ/MN)² with M = 4, i.e. base side 4ℓ; infinite-base statements use the base-momentum integral.
- **S3 (flux).** One unit of 't Hooft flux in the small-torus plane (n₃₄ = 1), none elsewhere.
- **S4 (expansion point).** The flat twisted connection given by twist-eater links P = iσ₃ on one column and Q = iσ₁ on one row of each small torus. On a finite periodic base there are four such flat classes, differing by centre holonomies in the base; they are images of each other under the base centre symmetry of the twisted action, and the step uses one.
- **S5 (Gaussian truncation).** The action is replaced by its quadratic part at S4. Nothing about higher-order terms is asserted.
- **S6 (gauge treatment).** Feynman gauge for the fluctuation field: quadratic form Δ₁ = d*d + dd* on adjoint-valued 1-forms with the twisted boundary conditions. In the free theory the Faddeev–Popov determinant does not depend on the field, so gauge-invariant correlations are those of the unfixed Gaussian measure.
- **S7 (averaging).** Block factor L = 2. Scalars: block average Q₀. 1-forms: (QA)_μ(y) = L⁻⁴ Σ_{x∈B_y} Σ_{j=0}^{L−1} A_μ(x + j e_μ), so that Q d = d Q₀ (gauge covariance at linear order). Constraint by the Gaussian weight exp(−½‖B − QA‖²) with unit coefficient.
- **S8 (last scale).** Stop after n − 1 blockings, so the final blocks have side ℓ/2 in all four directions and the coarse small torus is 2 × 2 (the twist remains representable on it).

## 3. Already checked (baseline, not the step)

Scripts and outputs: `checks/free_twisted.py`, `checks/controls.py`, `checks/averaging.py`, with `.out` files.

| Check | Result |
|---|---|
| Lowest eigenvalue of the adjoint Laplacian on the twisted N × N torus | 4 sin²(π/2N) to 12 digits, N = 2 to 16; 0 without the twist |
| Wilson-action Hessian on the twisted small torus (β = 1) | Zero modes are exactly the gauge directions (N = 2 to 5); smallest eigenvalue off them is sin²(π/2N), i.e. β sin²(π/2N) ≈ β π²/(4N²) |
| Same without the twist | 6 extra zero modes (constant flat moduli) |
| U(1) with one unit of flux | 2 extra zero modes for N = 3, 4, 6, 8: the flux does not gap the neutral U(1) field |
| Free transverse mass m(N) = 2 arcsinh(sin(π/2N)) | m·N rises from 2.634 (N = 2) to π; in physical units m ≥ 2.63/ℓ for every N ≥ 2 |
| Averaging S7 with periodic or antiperiodic conditions, N = 4, 8, 16 | Q d λ = d Q₀ λ to 4 × 10⁻¹⁶ for all four sign patterns, so X4 is not triggered |
| Complete axial (comb) gauge, Euclidean norm on the remaining link coordinates | Smallest nonzero eigenvalue ≈ 0.29/N times the gauge-invariant bound (N = 4 to 6) |

The last row shows that the lower bound depends on the coordinates chosen. It is consistent with, but does not show, the reading that part of the N⁻⁴ loss in the small-torus paper's Lemma 1 comes from its coordinates; its coordinates were not reproduced here.

## 4. Targets (all in units where the scale-k block lattice has spacing 1)

- **T1 (block covariances).** For every k ≤ n − 1, the fluctuation covariance C_k = (Δ₁⁽ᵏ⁾ + Q*Q)⁻¹ obeys |C_k(x, y)| ≤ K e^{−δ|x−y|} with K and δ independent of k, n and M.
- **T2 (last scale, where the twist acts).** The effective quadratic form Δ₁⁽ⁿ⁻¹⁾ on ℤ² × (ℤ/2)² with the twist has lowest eigenvalue c₁ > 0 independent of n; equivalently the coarse covariance decays in the base directions at a rate δ₁ independent of n. The block-averaged two-point function must decay at exactly m(N)·N/2 per coarse step, which is a test of the code.
- **T3 (control).** The same construction for U(1), with or without flux, gives c₁ = 0.

Hypotheses (testable): **H1** T1 holds for the averaging S7, as in the untwisted massless case treated in the block-spin literature (Bałaban 1984 for lattice gauge fields; not re-read here). **H2** T2 holds, because every fibre momentum is at least π/N, which is π/2 in last-scale units.

Speculation (not tested by this step): that bounds of this form survive the first interacting renormalisation step.

## 5. Method

Each adjoint colour component of the linearised field is a real abelian field with periodic or antiperiodic conditions in each small-torus direction (checked in §3 through the spectrum). The base is translation invariant, so every quantity reduces to finite matrices per base momentum. Compute C_k, Δ₁⁽ᵏ⁾ and c₁ exactly for n = 2 to 6, fit K_k, δ_k, c₁(n), and in parallel attempt the analytic bound from the explicit Fourier symbols of Q and Δ₁.

## 6. Results that stop the step

- **X1.** δ_k falls, or K_k grows, by more than 10% per doubling of N with no sign of levelling off by n = 6.
- **X2.** c₁(n) decreases with n like a power of 1/N.
- **X3.** The U(1) control gives c₁ > 0 (a bug, or a mechanism that does not distinguish SU(2) from U(1)).
- **X4.** Q fails Q d = d Q₀ at the twist boundary, i.e. the averaging is not compatible with the twisted conditions.

Success would give uniform Gaussian bounds only. The interacting step, and the limit ℓ → ∞, stay open.
