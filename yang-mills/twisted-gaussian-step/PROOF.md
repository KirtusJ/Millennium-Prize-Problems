# Gaussian step for SU(2) on ℤ² × T² with one unit of 't Hooft flux: proofs

Research direction and responsibility: Kirtus Justus. Computation, proofs and Lean formalisation: Claude (Anthropic). Port Coquitlam, British Columbia, Canada; 22 December 2026, B.C. Pacific Time (PCT, UTC−07:00).

Scope: the free theory defined by stipulations S1–S8 of PLAN.md (Feynman gauge, line-and-block averaging with block factor 2, Gaussian constraint with unit coefficient, last blocks of side ℓ/2). N = 2ⁿ ≥ 4. Nothing here concerns the interacting theory.

Status labels: **Proved** (a complete argument below, no numerics), **Computer-assisted** (complete argument whose one numerical input is checked by a finite computation in floating point, without interval arithmetic), **Open**.

## Notation

Each adjoint colour is a real field with sign conditions (s₃, s₄) in the small-torus directions; every colour has at least one antiperiodic direction. Each Feynman-gauge component μ is treated separately (all operators below are diagonal in μ). Momenta on a lattice of L sites with sign s are p = (2πj + θ)/L, θ = 0 for s = +1 and θ = π for s = −1. p̂² = Σ_ν 4 sin²(p_ν/2). b_m(p) = Σ_{r<m} e^{irp}, so |b_m(p)|² = sin²(mp/2)/sin²(p/2).

Q_m is the averaging to blocks of side m: (Q_m A)_μ(y) = m⁻⁴ Σ_{x∈B_y} Σ_{i<m} A_μ(x + i e_μ). Γ_k is the covariance of the scale-k field, B_k = Q₂B_{k−1} + ξ_k with ξ_k white of variance 1, B₀ = A, Γ₀ = 1/p̂². The effective quadratic form is Δ⁽ᵏ⁾ = Γ_k⁻¹, and the fluctuation covariance of step k is C_k = (Δ⁽ᵏ⁻¹⁾ + Q₂*Q₂)⁻¹.

## Lemmas

**Lemma 1 (composition). Proved.** Q₂ applied k times equals Q_m with m = 2ᵏ.
In direction μ the fine coordinate reached after k levels is Σ_l 2^{l}(x_l + i_l) = (Σ_l 2^l x_l) + (Σ_l 2^l i_l), where x_l is the position inside the level-l block and i_l the level-l line step, each in {0, 1} with weight ½. Each sum is uniform on {0, …, m − 1}, which is the distribution of x_μ + i in Q_m. In directions ν ≠ μ only the block positions occur, giving the uniform block of side m. The weights multiply to m⁻⁴. ∎

**Lemma 2 (Bloch form). Proved; checked numerically.** For a coarse momentum P on the scale-k lattice, with aliases p_r = (P + 2πr)/m, r ∈ {0, …, m − 1}⁴,

Γ_k(P) = m⁻¹² Σ_r |b_m(p_{r,μ})|⁴ Π_{ν≠μ} |b_m(p_{r,ν})|² / p̂²(p_r) + Σ_{i=0}^{k−1} m_i⁻¹² Σ_r |b_{m_i}|⁴ Π |b_{m_i}|² (aliases of side m_i = 2^i).

The symbol of Q_m is m⁻⁴ b_m(p_μ)² Π_{ν≠μ} b_m(p_ν), and the fine-to-coarse change of measure contributes m⁻⁴. The noise of step j is averaged by Q_{2^{k−j}} (Lemma 1). Against real-space recursion the formula agrees to 2 × 10⁻¹¹ (step/validate.out).

**Lemma 3 (Fejér sums). Proved.** For every P: Σ_{r=0}^{m−1} |b_m((P + 2πr)/m)|² = m², and Σ_r |b_m|⁴ ≤ m⁴.
Expanding the square, Σ_r e^{i(j−j′)(P+2πr)/m} = m δ_{jj′}, so the first sum is m · m. The second follows from |b_m|² ≤ m². ∎

**Lemma 4 (twisted momentum floor). Proved.** If a field has an antiperiodic direction of N sites, every momentum in its Bloch decomposition has p̂² ≥ 4 sin²(π/2N).

**Lemma 5 (reduction to ℤ⁴). Proved; checked numerically.** The symbol in Lemma 2, and the 16 × 16 Bloch matrix of Δ⁽ᵏ⁻¹⁾ + Q₂*Q₂, depend only on P. So on the twisted lattice Λ_N each operator is the direct sum of the corresponding translation-invariant operator on untwisted ℤ⁴, restricted to the allowed momenta P. The twist and N only select which P occur. On a twisted 4⁴ lattice, the lowest eigenvalue from a dense real-space matrix and from the Bloch matrices agree to 2 × 10⁻¹⁴ for every colour and component (proof/proof_checks.out, B1).

Consequence: at any fixed step k, every bound proved for the ℤ⁴ symbol holds on Λ_N for every N and every twist, with the same constants. Uniformity in N of the block constants is therefore the same question as uniformity in k on untwisted ℤ⁴. The twist enters only where the excluded momenta matter, which is the last scale (Theorem A).

## Theorem A (floor at the last scale). Proved.

For N = 2ⁿ ≥ 4, every colour and every component μ, the last-scale effective form Δ⁽ⁿ⁻¹⁾ (blocks of side ℓ/2) satisfies

Δ⁽ⁿ⁻¹⁾ ≥ c₁(N) := [ 1/(N² sin²(π/2N)) + (4/3)(1 − 4^{−(n−1)}) ]⁻¹ ≥ 0.5681.

*Proof.* Δ⁽ⁿ⁻¹⁾ = Γ_{n−1}⁻¹, so it suffices to bound sup_P Γ_{n−1}(P). Take m = 2ⁿ⁻¹ = N/2. In the first term of Lemma 2 bound 1/p̂² by 1/(4 sin²(π/2N)) (Lemma 4). The remaining sum factorises over directions, and Lemma 3 bounds it by m⁴ · (m²)³ = m¹⁰, so the term is at most m⁻²/(4 sin²(π/2N)) = 1/(N² sin²(π/2N)). The noise term with side m_i is at most m_i⁻² = 4^{−i} by the same factorisation, and Σ_{i=0}^{n−2} 4^{−i} = (4/3)(1 − 4^{−(n−1)}). Finally N² sin²(π/2N) = (π²/4)(sin x/x)² with x = π/2N, which increases with N, so for N ≥ 4 the first term is at most 1/(16 sin²(π/8)) = 0.42678. The bound becomes 0.42678 + 4/3 = 1.76011, and c₁ ≥ 0.56815. ∎

| N | 4 | 8 | 16 | 32 | 64 | 128 | 256 |
|---|---|---|---|---|---|---|---|
| proved c₁(N) | 0.7009 | 0.6022 | 0.5817 | 0.5768 | 0.5756 | 0.5753 | 0.5752 |
| computed 1/max Γ | 0.7273 | 0.6275 | 0.6066 | 0.6016 | 0.6004 | 0.6001 | 0.6000 |

The proof uses Lemma 4 at exactly one place. For U(1), or with no twist, P = 0 is an allowed momentum, the first term is unbounded, and no floor holds (RESULTS.md, T3).

## Theorem B (first step, decay uniform in N). Computer-assisted.

For every N ≥ 4, every twist (or none), every colour and component, the step-1 fluctuation covariance satisfies

|C₁(x, y)| ≤ 8.89 e^{−0.049 d(x, y)},

where d is the base distance in the maximum norm, in lattice units.

*Proof.* H = Δ₁ + Q₂*Q₂ is self-adjoint and has range 2.
1. *Floor.* By Lemma 5, λ_min(H on Λ_N) ≥ inf over all P of λ_min(H(P)), where H(P) = diag(p̂²(p_n)) + q q*/16 with q_n = b₂(p_{n,μ})² Π_{ν≠μ} b₂(p_{n,ν})/16 and p_n = (P + 2πn)/2, n ∈ {0,1}⁴. Each ∂H/∂P_ν has norm at most 1 + ¼: the diagonal part has derivative sin p_{n,ν}, ‖q‖ ≤ 2, and ‖∂_ν q‖ ≤ 1. So λ_min(H(P)) is Lipschitz with |Δλ| ≤ 1.25 Σ_ν |ΔP_ν|. The symbol is even in each P_ν, so P ∈ [0, π]⁴ suffices. Branch-and-bound over cells of half-width h, accepting a cell when λ_min(centre) − 5h ≥ 0.225, covers the cube with 702,752 cell evaluations for μ = 0 and for μ = 2 (the other components follow by permuting coordinates). So c := 0.225 ≤ inf λ_min. The minimum found is exactly ¼, at P = 0. The numerical Lipschitz ratio over 20,000 random pairs is at most 0.99, below 1.25.
2. *Combes–Thomas.* Let φ be a base coordinate and H_η = e^{ηφ} H e^{−ηφ}. Then ‖H_η − H‖ ≤ Σ_j S_j (e^{ηj} − 1), where S_j is the largest absolute row sum of H over entries at φ-distance j. On ℤ⁴, S₁ ≤ 2.1094 and S₂ ≤ 0.0625, and S_j = 0 for j ≥ 3. On Λ_N these sums can only be smaller, by the triangle inequality. At η = 0.049 the sum is 0.11237 ≤ c/2, so ‖H_η⁻¹‖ ≤ 2/c = 8.89. Therefore |H⁻¹(x, y)| ≤ 8.89 e^{−0.049 |φ(x) − φ(y)|}. Taking φ = x₀ or x₁, whichever difference is larger, gives the stated bound. ∎

The measured decay of C₁ is much faster (rate 0.44–0.89 per block, RESULTS.md). Theorem B gives a rigorous but weak rate, as Combes–Thomas bounds usually do.

## Lean formalisation of Theorem A

`lean/GaussFloor.lean` checks with Lean 4.19.0 and Mathlib v4.19.0 (commit c44e0c8). It has no `sorry`, and both main theorems depend only on Lean's standard axioms `propext`, `Classical.choice` and `Quot.sound` (`lean/GaussFloor.check.out`).

- **Formalised:** Lemma 3, both the Fejér identity and the fourth-power bound (`fejer_alias_sum`, `fejer_alias_sum_sq`). Lemma 4 (`sin_sq_odd`, `phat2_ge`). The factorisation over the four directions, and Theorem A in the form Γ_{n−1}(P) ≤ 1/(N² sin²(π/2N)) + 4/3 for every N = 2ⁿ ≥ 4, component μ and allowed momentum (`gamma_last_le`). The numerical form Γ_{n−1} ≤ 1.775, i.e. Δ⁽ⁿ⁻¹⁾ ≥ 0.563 (`gamma_last_le_const`). That constant is slightly weaker than the 0.568 above, because it uses Mathlib's bound sin x > x − x³/4 in place of the exact value of sin(π/8).
- **Not formalised:** Lemmas 1, 2 and 5, which connect the alias-sum expression to the lattice Gaussian measure. In the Lean file Γ_{n−1} is defined by that expression. Evaluated directly, the definition agrees with the independent code in `step/gauss.py` to 2 × 10⁻¹¹ for N = 4 and 8, every colour and component (`lean/crosscheck_definition.out`).
- The check ran Lean's own kernel through `lean`. It was not rerun under a second checker such as lean4checker.

## What remains for the later steps. Open.

By Lemma 5, T1 for every step k is the following statement about untwisted ℤ⁴, with constants independent of k:
1. **Floor:** inf_P λ_min(H_k(P)) ≥ c > 0, where H_k(P) = diag(Γ_{k−1}(p_n)⁻¹) + q q*/16.
2. **Range:** the kernel of Δ⁽ᵏ⁻¹⁾ = Γ_{k−1}⁻¹ has weighted row sums Σ_y |Δ⁽ᵏ⁻¹⁾(x, y)| e^{η|φ(x)−φ(y)|} bounded uniformly in k for some η > 0. Equivalently, the symbol Γ_{k−1}⁻¹ is analytic and bounded in a strip of fixed width.

Given 1 and 2, step 2 of the proof of Theorem B applies unchanged. For item 1, sampling 4,001 momenta at k = 1 to 7 gives a minimum of ¼ at P = 0 each time. That is evidence, not a proof. Item 2 is the classical decay of the effective action in the massless Gaussian block-spin renormalisation group. It is treated in the block-spin literature (Bałaban's lattice gauge papers for gauge fields), and it is not re-derived or checked here.

## Files

`proof/proof_checks.py` (Lemmas 3 and 5, Theorem A against computed values, Lipschitz check), `proof/certify.py` (branch-and-bound for Theorem B), `proof/combes_thomas.py` (row sums and η), `proof/later_steps.py` (sampled floors, k = 1 to 7), `lean/GaussFloor.lean` and `lean/crosscheck_definition.py`, with `.out` files.
