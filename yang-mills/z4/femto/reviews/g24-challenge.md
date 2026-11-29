# Challenge: NOTE.md §19, G.23 and G.24 (29 November 2026)

This was checked by a challenger sub-agent of the same model family as the author (Claude). That reduces exposure to the author's notes. It is not an independent review. I read only §19 and the §6 definitions. I did not read Balaban.

**Control.** For T ≥ 0 trace-class, z(t) = 1 + Σ aᵢⁿ with aᵢ ∈ [0,1]. Since aᵢ²ⁿ ≤ aᵢⁿ, z(2t) ≤ z(t), and so z(t) ≤ Γ(t). Answer: true. Without T ≥ 0 (odd n, a negative eigenvalue) the inequality fails in 11,586 of 17,753 random cases (P0c).

**Step-by-step verdicts**
- G.23a: follows.
- G.23(i): follows. Unstated assumption: Z^ref = Tr(T_refⁿ) with T_ref ≥ 0.
- G.23(ii): follows. Unstated assumption: z_N at times that are not lattice times is defined spectrally and bounded by monotonicity.
- G.23(iii): follows. For open U, μ_*(U) ≤ liminf μ_N(U). For compact {0}, μ_*({0}) ≥ 1.
- Simplification (z ≤ Γ): follows, given T ≥ 0. Positivity appears only implicitly, through log λᵢ.
- G.24 step 1: follows only if the per-site coefficients do not depend on the torus. If the counterterms are localised sums over X ∋ x that include wrapping X, the coefficients differ by e^{−κu_k}. The bound survives; "exactly" does not. GAP, minor.
- G.24 step 2: does not follow as written for activities defined through kernels on the whole torus. The effective kernel A_k is computed on the whole torus. Its local entries differ between periods n and 2n (P3: 4.1e−4 at n_k = 8, 1.1e−8 at n_k = 16). The step holds only if every activity is a formal sum of walk terms whose support is carried through all scales. Separately, polymers with time extent in [n, 2n) occur only on the 2n torus and belong in step 3's bin. DEFECT, minor: the conclusion survives with the weaker hypothesis "differences ≤ e^{−κd(X)}e^{−κ′u_k}", as the toy shows.
- Steps 3 and 4: follow. Step 3 loses part of κ to polymer entropy. In step 4, Σ_j u³e^{−κu} over u = (t/ε₀)L^j converges, uniformly in ε.
- Step 5: follows, given the two-sided Theorem 1. Integrating χ e^{−O|T|} must give e^{−O|T₁^{(K)}|}. Not checked.
- Consequence: wording DEFECT, minor. μ_N has infinite mass, so it is vaguely precompact, not "tight"; e^{−tE}μ_N is tight. The bound holds only for N ∈ (L_s/ε₀)·L^ℕ and t ∈ ε₀ℕ, because sides must be multiples of L^K. It does not hold for all N.

**Hypotheses and where they are stated**
- T ≥ 0, trace-class, λ₀ top: §6 and implicitly §19. GAP, minor.
- Reference is a transfer-matrix trace: nowhere. GAP.
- Sides are multiples of L^K, so the regulators form an L-adic subsequence: surrounding text (§19 item 3). GAP.
- Balaban's constants are uniform over rectangular tori: surrounding text, flagged as unchecked. GAP.
- E^{(k)} has no term that is neither site-proportional nor localised (for example, an O(1) per scale from global zero modes or gauge-fixing counts): the G.24 statement assumes it, and the source does not state it. Such a term over K ~ log(ε₀/ε) scales would diverge if its sign were positive. GAP, moderate.
- Activities of non-wrapping polymers are identical: G.24 statement. Literally false for kernel-defined activities (see step 2).

**Computed** (`python3 g24_toy.py`, no arguments, seed 20261129; rerun in a fresh directory is byte-identical; sha256 of the script 3b90b2ba…, of the result 56695e1d…)
- P0: 20,000/20,000 qualifying cases, 0 failures.
- P1: the massive ring ratio matches the closed form to 1.1e−10.
- P2: non-wrapping closed walks cancel exactly.
- P3a: confirmed (see step 2). The P3b slope fit includes points at rounding level; only the two points above it are meaningful (slope −1.3).
- P4: the block-spin RG (L = 2, mt = 1, t/ε₀ = 4) is exact to 1.2e−10. Σ_k|δ_k| = 9.24e−3, flat for K = 1…9.
- P5: the massless ring with its zero mode removed gives −log n + log 2, which is unbounded, as predicted. Its sign is favourable, it uses fixed (not continuum) coupling, and it is not a counterexample.

No predicate failed. No counterexample to the conclusion of G.24 was found.

**Not checked**
- Balaban's text (eqs. 61–65, Sects. B–C) and how it defines activities.
- Gauge fields, torons, d = 3.
- The Lean file `Dyadic.lean`.
- The F.1 route.

Files: /tmp/claude-0/-home-user/5e792d4f-02e7-5312-b78a-1f832493d6b3/scratchpad/g24/g24_toy.py, g24_toy_result.txt (scratch, not durable).
