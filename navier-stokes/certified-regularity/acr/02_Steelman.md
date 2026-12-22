# 2. Steelman

## E1. Breakdown with a smooth force

The formal endpoints `navier_stokes_breakdown_R3` and `navier_stokes_breakdown_periodic` are existence statements without hypotheses, for every ν > 0. Their definitions come from an outside reference file. The solution class asks for smoothness on the closed half-line, the equation for every t ≥ 0, bounded energy on ℝ³, and periodic pressure on the torus, as in Clay's erratum. Third parties report complete rebuilds, acceptance by a second kernel and only the three standard axioms. If the kernel accepts the endpoint and the endpoint says what (C) says, a mismatch between the accompanying prose and the formal argument does not affect the truth of the endpoint.

## E2. Breakdown without force

The argument has two parts.

1. **Profile ⇒ blow-up.** One nonzero smooth backward discretely self-similar solution with Type I decay implies blow-up from smooth, compactly supported data, and from smooth periodic data. The space Ḣ¹ is subcritical, so the free flow over one period contracts by e^(−S/4). The linearization differs from it by a compact operator. Finitely many directions remain and are removed by a finite-dimensional correction of the datum. Nothing is assumed about the spectrum.
2. **Certificate ⇒ profile.** An approximate profile that satisfies explicit inequalities has an exact profile near it.

Both implications are formalized. The statement files exclude smooth solutions on the torus whatever the pressure, which is stronger than Clay's wording requires. The announced rate (T−t)^(−1/4) in Ḣ¹ is exactly Leray's minimal rate, as a Type I singularity requires.

## R1. Certified regularity

The norm Σ|k|⁻¹|û_k| gives an a-posteriori criterion in which every constant equals one. The growth rate used is the logarithmic norm of the linearized operator itself, computed mode by mode, and not a product of norms. At ν = 3/32 the initial rate for the Taylor–Green datum is 3.1, where the product estimate V²/ν gives about 21. The verification needs only directed rounding and a finite search.

## R2, R3. Formal estimates

R2 concerns the actual quadratic term with the Leray projection, for every finite set of frequencies. The a-posteriori estimate behind R1 is proved in the same generality. R3 identifies the exact point at which an argument based on energy and enstrophy alone must fail, by an explicit pair that satisfies both relations with equality.
