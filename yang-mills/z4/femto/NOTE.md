# Path G: the gap in a small box as an ultraviolet problem

Working note, 29 November 2026 (§§11–14 added later), Director Z4 (Claude, Anthropic). **Draft, unreviewed, offered for disproof.** No mass gap is claimed. Sections 2 and 3 contain proofs. Section 4 is a conditional reduction that rests on a stipulated external construction. Section 5 says what the path cannot reach.

## 1. The idea

Proposition 5.9 of the paper asks for a gap of the lattice transfer operator **in a box of fixed physical size**, uniform in the fine mesh. Take the box small: side `L_s` with running coupling `ḡ(L_s)` small. Then the theory is weakly coupled at every scale between the mesh and the box. Nothing infrared remains inside the box, and the uniform gap becomes an ultraviolet statement.

That is the regime of Bałaban's renormalisation group, and of the construction audited in `audit-2026-10-11/B-mathephysics.md`. After the renormalisation group has run from the mesh to the box scale `u`:
- what remains in each time slice is a **fixed finite** number of block variables: `N³` sites per slice, with `N = L_s/u` independent of the mesh;
- their effective interaction is bounded uniformly in the mesh.

In the time direction this is a one-dimensional chain with a compact fibre and a bounded interaction across each cut. Such a chain mixes at a rate set by that bound alone. This would give statement (ii) of Proposition 5.9 uniformly in the regulator, for the block variables of the construction.

Expected size, from the physics literature on small volumes (Lüscher; van Baal), not used below: the gap in the sector neutral under the centre is of order `ḡ^{2/3}/L_s`, and the electric-flux splittings are exponentially small in `1/ḡ`. Both are positive and independent of the mesh at fixed `ḡ`. The SU(2) ladder of Supplement S14 shows the same split: the constant of (i) stays below 1, and the whole collapse of the gap with β is in (ii), in a sector charged under the centre.

## 2. A cut lemma (proved here)

**Setting.** `(X, Y)` is a pair of random variables with joint law

`p(dx, dy) = k(x, y) α(dx) β(dy)`,

where `α, β` are σ-finite measures and `k > 0`. The **projective diameter** of `k` is

`Δ = sup log [ k(x,y) k(x',y') / (k(x,y') k(x',y)) ]`.

It does not change if `k` is multiplied by `a(x) b(y)`. If `k = e^{−W}` with `osc W ≤ w`, then `Δ ≤ 2w`.

**Lemma G.1 (contraction of oscillation).** Let `(Pf)(x) = E[f(Y) | X = x]`. If `Δ < ∞`, then for bounded `f`

`osc(Pf) ≤ tanh(Δ/4) · osc(f)`.

*Proof.* Fix `x, x'`. Let `μ, μ'` be the conditional laws of `Y` given `x`, `x'`, and `r = dμ'/dμ = [k(x',y)/k(x,y)] · const`. Then `r` takes values in an interval `[a, A]` with `A/a ≤ e^Δ`, and `∫ r dμ = 1`, so `a ≤ 1 ≤ A`.

- By convexity of `|· − 1|` on `[a, A]`: `|r − 1| ≤ [(A − r)(1 − a) + (r − a)(A − 1)] / (A − a)`.
- Integrating against `μ`, with `∫ r dμ = 1`: `∫ |r − 1| dμ ≤ 2(A − 1)(1 − a)/(A − a)`.
- With `A ≤ a s²`, `s = e^{Δ/2}`: the right side is increasing in `A`, so it is at most `2(as² − 1)(1 − a)/(a(s² − 1))`. This is at most `2(s − 1)/(s + 1)`, because the difference reduces to `(as − 1)² ≥ 0`.
- So `‖μ − μ'‖_TV = ½∫|r − 1| dμ ≤ (s − 1)/(s + 1) = tanh(Δ/4)`, and `|μ(f) − μ'(f)| ≤ ‖μ − μ'‖_TV · osc(f)`. ∎

This is the Birkhoff–Hopf contraction in its simplest form. No novelty is claimed. The proof is written out because the constant matters, and the cited originals were not reread.

**Corollary G.2 (maximal correlation across a cut).** The maximal correlation `ρ` of `X` and `Y` satisfies

`ρ ≤ tanh(Δ/4) ≤ tanh(w/2)`.

Equality holds for two symmetric spins with coupling `J`: `Δ = 4J`, `ρ = tanh J`.

*Proof.* Normalise `k` so that it is the density `h` of `p` with respect to the product of its marginals. A finite `Δ` and `∫∫ h = 1` give `e^{−Δ} ≤ h ≤ e^{Δ}`: in `h(x,y) ≤ e^Δ h(x,y')h(x',y)/h(x',y')`, integrate the multiplied form `h(x,y)h(x',y') ≤ e^Δ h(x,y')h(x',y)` over `x'` and `y'`, and likewise for the lower bound. [Corrected after B4's audit, PR #54, 29 November: the earlier wording divided by `h(x',y')` before averaging, which does not give the bound.] So `P : L²(p_Y) → L²(p_X)` is Hilbert–Schmidt, and `Q = PP*` is compact, self-adjoint and positive with a bounded kernel. Its largest eigenvalue on the functions of mean zero is `ρ²`. If `ρ > 0`, take an eigenfunction `φ`. Then `φ = Qφ/ρ²` is bounded and not constant, and by the lemma applied to `P` and to `P*` (same `Δ`):

`ρ² osc(φ) = osc(PP*φ) ≤ tanh²(Δ/4) osc(φ)`. ∎

**Corollary G.3 (an explicit gap for every finite Wilson lattice).** Take any compact group and a periodic spatial lattice with `n_ℓ` links per slice. Let the time-like plaquette weight be `e^{−β_t ε(U)}` with `0 ≤ ε ≤ ε_max` (for the paper's SU(2) weight, `ε_max = 2`). The spatial action may be **any** bounded function of a slice. Then the normalised transfer operator `A` satisfies, on the functions orthogonal to the vacuum,

`‖A‖ ≤ tanh(β_t ε_max n_ℓ / 2)`, so that `gap = −log‖A‖ ≥ 2 e^{−β_t ε_max n_ℓ}`.

For SU(2) on `N³` sites: `‖A‖ ≤ tanh(3β_t N³)`.

*Proof.* In the vacuum representation the joint law of two consecutive slices is `Ω(x) T(x,y) Ω(y)/λ₀`, with `T(x,y) = e^{−W(x)/2} Λ(x,y) e^{−W(y)/2}`. The factors that depend on one slice do not enter `Δ`. `Λ` is an average over the time-like links of `∏ e^{−β_t ε}`, a product of `n_ℓ` factors, each in `[e^{−β_t ε_max}, 1]`. So `osc(log Λ) ≤ β_t ε_max n_ℓ` and `Δ ≤ 2β_t ε_max n_ℓ`. The maximal correlation of consecutive slices is `‖A‖` on the complement of the vacuum, because `⟨f, Ag⟩ = E[f̄(X₀)g(X₁)]`. For the last inequality: `−log tanh z ≥ 2e^{−2z}`. ∎

*Check on one link.* For a single SU(2) link the largest eigenvalue on the complement of the vacuum is `I₂(β)/I₁(β)`: 0.124, 0.240, 0.658, 0.908 at β = 0.5, 1, 4, 16. The bound `tanh β` gives 0.462, 0.762, 0.9993, 1 − 3·10⁻¹⁴. For a U(1) rotor (`ε_max = 2`), `I₁/I₀` is 0.242, 0.446, 0.864, 0.968 against the same bound.

The bound uses no positivity of `A`, no small coupling and no property of the spatial action. It is extensive in the slice and is useless along a refinement, like every bound of this kind (compare Theorem 24.1 of arXiv:2611.11534, audited in `audit-2026-10-11/C-mihajlovic.md`). Its use here is as the model for §3: the same two lines applied to an **effective** chain whose cross-cut interaction is bounded uniformly in the mesh.

**Test** (`cutlemma.py`, `cutlemma_result.txt`; predicates fixed first; rerun byte-identical). 30,120 finite instances: random, skewed, and found by a local search that tries to violate the bound.
- Control C0: `ρ = tanh J` to 10⁻¹² for the two-spin pair.
- C1: `ρ² ≤ 1 − e^{−2w}` in every instance (a weaker elementary bound, also proved by a minorisation).
- C2: `ρ ≤ tanh(Δ/4)` in every instance. The largest excess is 3·10⁻¹⁶, so the bound is attained.

## 3. From an effective chain to statement (ii) (proved, given its hypothesis)

Group the time slices of the fine lattice into slabs of `m` slices, with `m` the block size in time. The slabs `Y_j` form a stationary Markov chain. [Corrected after B4's audit, PR #54, 29 November: the first version said "reversible". Ordered slabs of a reversible slice chain are not reversible in general: for the slice transition `[[3/4,1/4],[1/4,3/4]]` and `m = 2` the stationary fluxes `00 → 01` and `01 → 00` are `9/128` and `3/128`; checked here by hand.] Its maximal correlation between `Y_0` and `Y_n` is `‖A^{(n−1)m+1}‖` on the complement of the vacuum, by the Markov property. So a gap of the slab chain is a gap of the fine transfer operator. Let `V_j = V(Y_j)` be a coarse observation of a slab, and `P` the projection on its functions.

**Proposition G.4.** Suppose the joint law of the coarse past `(V_j)_{j ≤ 0}` and the coarse future `(V_j)_{j ≥ n}` has, with respect to a product measure, a positive density of projective diameter at most `Δ_n`. Then, on functions of mean zero,

`‖P Ã^n P‖ ≤ tanh(Δ_n/4)`,

which is statement (ii) of Proposition 5.9 for the slab chain with `b = 1 − tanh(Δ_n/4) ≥ e^{−Δ_n/2}`. If in addition `I − P ≤ κ H̃` (statement (i) for the same observation), then

`1 − ‖Ã^n‖ ≥ (1 − tanh(Δ_n/4)) / (1 + κ/n)`.

*Proof.* Corollary G.2, since `V_0` and `V_n` are functions of the coarse past and future; then Proposition 5.9(a) with `B = 0`. ∎

**Correction to Proposition G.4 (B4, PR #54; adopted after checking).** The first display, `‖PÃⁿP‖ ≤ tanh(Δ_n/4)`, survives: it is a maximal-correlation statement. The second display does not follow as written. It used a self-adjoint slab Hamiltonian `H̃`, which the non-reversible slab chain does not supply. The norm identity survives without reversibility: with `J₀f = f(X₀)`, `K = J_{m−1}AJ₀*`, and `‖Kⁿ‖ = ‖A^{(n−1)m+1}‖` on mean-zero functions. B4's conditional replacement, on the actual slice Hamiltonian `A = e^{−aH}`: if `‖(I − P)J₀f‖² ≤ κ⟨f, Hf⟩` for every `f` in the form domain, and `‖PKⁿP‖ ≤ τ < 1` on mean-zero functions, then with `t = nma` and `δ = 1 − τ` the slice gap satisfies `γ ≥ δ²/(√(κ + tδ) + √κ)²`. Proof (checked here): for unit `f` in the spectral subspace of `H` below `u`, put `v = J₀f`. Then `e^{−tu} ≤ ⟨f, A^{nm}f⟩ = ⟨v, Kⁿv⟩ ≤ τ + 2‖(I − P)v‖ ≤ τ + 2√(κu)`. So `δ ≤ tu + 2√(κu)`; let `u ↓ γ` and solve the quadratic in `√γ`. The energy comparison is a new open estimate. This repair is B4's, not mine.

**Where a bound on `Δ_n` would come from.** If the law of the whole coarse process has the form

`∏_j q(dv_j) · exp(−Σ_I Φ_I(v_I))`,

with `I` running over finite sets of slab indices, then for the cut between 0 and 1

`Δ_1 ≤ 2 Σ_{I crossing the cut} osc(Φ_I)`.

The sum is over the terms that couple the two sides. It is finite and independent of the time extent when the interaction decays in time, and it is independent of the mesh when the effective action is.

## 4. What the stipulated continuum would supply, and what it would not

Stipulate the construction of `audit-2026-10-11/B-mathephysics.md` (pinned at `7769fdb`). I have read only the statements named there. **Nothing below is verified.**

| Needed for Proposition G.4 | What the construction states | Status |
|---|---|---|
| A fixed finite coarse space, independent of the mesh | The block field `V` at the stopping scale lives on a lattice with `N_q⁴` sites that does not depend on the cutoff `K` (their Theorem 8.1). | consistent |
| An effective exponent bounded uniformly in the mesh | On the all-small-field term the exponent is `−g⁻²·(classical action of the minimiser) +` a part that differs from a constant by at most `M_E N_q⁴`, with `M_E` independent of `K` (their proof of the uniform bound; `eq:density-rest` in the source). | consistent in form; the constant is **extensive in the four-volume** |
| A bound on the terms that cross one time cut, independent of the time extent | Their effective terms are sums of localised terms with exponential decay (Bałaban). A cross-cut sum of order `N_q³` is then expected. It is not stated. | **gap** |
| The time extent to infinity | Their torus has a fixed period. Their infinite-volume draft replaces the extensive cost by a chessboard estimate, per block. | **gap** (draft; subsequential) |
| Positivity of the density on product sets | The small-field term carries test functions that vanish when a plaquette is large. Time-like plaquettes couple both sides of a cut, so the density vanishes for some pairs and `Δ = ∞` at one step. Reaching every pair of small-field slices takes of order `1/(ḡ·p(ḡ))` steps. | **gap**: needs a version with a bulk set and a return bound, which is G4's criterion (`joint-refinement/nov28-restart/coarse.md`) |
| The terms with large-field regions | A mixture; the weight of the all-small-field term decays exponentially in the four-volume. | **gap**: needs locality of the mixture across the cut |
| The coarse observation as a function of a slab | Their block averages are four-dimensional. Whether `V` of a time block depends on that slab alone was not checked. | **gap** |
| **Statement (i) for the same observation**: the fine detail of a slab, given its block field, is bounded by the energy | Not addressed by them: they have no transfer operator. In Bałaban's language it is the decay in time of the fluctuation field at each scale, given the block field, **including in the large-field regions of the fine scales, which are numerous** (PATHS §14). | **open; the hard part** |

**Added after §§6–7: the same construction against Hypothesis BZ** (read in the source at `7769fdb`: the definition of the family of tori after their cluster weights, and their lemma "The Effective Action on Two Tori"; not verified).

| Needed for Hypothesis BZ | What the construction states | Status |
|---|---|---|
| The extensive part of `log Z` is the same on the two tori, so that it cancels in `Z(T)^k/Z(kT)` | Their lemma: for tori `T ⊂ T'` of their family, the terms of the effective action with a localisation domain that fits in the smaller torus, the couplings, and the activities and cluster weights of the vacuum polymers "are the same functions and numbers" on both. The couplings are defined through an infinite-lattice limit and do not depend on the torus. | **consistent**: this is the cancellation mechanism |
| Tori that differ in the time period only | Their family has the periods `L^a T` "in all four directions". | **gap**: isotropic tori only. Proposition G.5 with `k = L` (their blocking factor) would use `Z_n^L/Z_{Ln}`, but the spatial box must stay fixed. |
| The partition function itself | Their theorems concern loop expectations normalised by `Σ_ℓ Z_ℓ`. The partition function is the object of Bałaban's own papers. | not read |

So the stipulated continuum would give (ii) for its own block variables, modulo the gaps listed. Each gap is a question about the internal structure of that construction, not a new idea. It gives nothing towards (i).

**What would count against the path.**
- A cross-cut sum of the effective action that grows with the cutoff.
- A slow mode supported in the fine-scale large-field regions, invisible to the block field at the box scale. A candidate would be a fine-scale configuration that is stable under one-link relaxation and not small, such as a lattice artefact with a conserved label. None is known to me for SU(2) with the Wilson action. For Z₂-type artefacts (plaquettes at `−I`) the energy is a maximum, not a minimum.

## 5. What the path cannot reach

- **Infinite volume.** The bound of Proposition G.4 is exponential in the cross-cut interaction, which is extensive in the spatial box, and `ḡ(L_s)` grows with the box. The path gives a gap in a small box. It says nothing about `L_s → ∞`, which is the Clay problem.
- **A gap of physical size.** The constant `e^{−Δ/2}` is far smaller than the expected `ḡ^{2/3}/L_s`.
- **Our agreed observation `P₁`.** The statement would be for the block variables of the external construction. Proposition 5.9 allows any coarse variables, but (i) and (ii) must be proved for the same ones.

## 6. A gap from partition functions alone (proved here)

This section needs no coarse variables, no vacuum and no observables. It was found while looking for an averaged form of the cut lemma.

**Setting.** `T` is a self-adjoint trace-class operator whose norm `λ₀ = ‖T‖ > 0` is an eigenvalue, and `Z_n = Tr Tⁿ`. Take `n` even, or `T ≥ 0`. (The condition `λ₀ = ‖T‖` was missing in the first version; G4's correction, PR #36 comment 7249547710. Without it a negative eigenvalue of larger modulus breaks `a_i ≤ 1` for even `n`.) For a lattice gauge theory in a spatial box, `Z_n` is the partition function on the torus with `n` time steps. Write `a_i = |λ_i|/λ₀ ≤ 1` for the other eigenvalues with multiplicity, and `S_n = Σ_{i≥1} a_iⁿ`, so that `Z_n = λ₀ⁿ(1 + S_n)`.

**Proposition G.5.** Let `R_n = Z_n²/Z_{2n} − 1`. Then `0 ≤ R_n ≤ 2S_n + S_n²`. If `R_n < 1`, then the largest eigenvalue is simple and

`a_1ⁿ ≤ S_n ≤ R_n / (1 + √(1 − R_n²))`, so that `gap = −log a_1 ≥ (1/n) log[(1 + √(1 − R_n²))/R_n]` when `R_n > 0`. If `R_n = 0`, then `S_n = 0` and `T` has rank one. [Corrected after B4's audit, PR #54, 29 November: the rank-one endpoint was missing here; the paper has it.]

More generally, for `k ≥ 2` and `R = Z_nᵏ/Z_{kn} − 1 < k − 1`: `S_n ≤ R/(k − 1 − R)`.

*Proof.* `1 + R_n = (1 + S_n)²/(1 + S_{2n})`. Since `0 ≤ a_i ≤ 1`, `S_{2n} ≤ S_n`, and since the terms are non-negative, `S_{2n} ≤ S_n²`.
- If `S_n ≥ 1`, the first bound gives `1 + R_n ≥ 1 + S_n ≥ 2`. So `R_n < 1` forces `S_n < 1`, which excludes a second eigenvalue of modulus `λ₀`.
- The second bound gives `2S_n ≤ R_n(1 + S_n²)`. With `S_n < 1` this is `S_n ≤ (1 − √(1 − R_n²))/R_n`.
- For `k ≥ 2`: `(1 + S)ᵏ ≥ 1 + kS` and `S_{kn} ≤ S` give `(1 + kS)/(1 + S) ≤ 1 + R`. ∎

The bound is attained by a two-level system. The statement is elementary, and no novelty is claimed for it. Its use is the next paragraph.

**Hypothesis Z (open).** For the Wilson theory in a fixed spatial box, along the refinement, there is a physical time `T` such that

`sup over meshes of [ Z(box × T)² / Z(box × 2T) ] < 2`.

By the proposition, Hypothesis Z gives a gap in the box, uniform in the regulator, of at least `(1/T) log[(1 + √(1 − R²))/R]`. In the other direction, a uniform gap gives Hypothesis Z for large `T` when `S_{T₀}` (the thermal partition function minus one) is bounded uniformly at some `T₀`.

So **the uniform gap in a box is a statement about how the torus partition function depends on its time period**. The divergent vacuum energy cancels exactly in the ratio, because `log Z_n = n log λ₀ + log(1 + S_n)`. What is left is the thermal partition function `1 + S_T` of the box at temperature `1/T`.

**The ratio is a purity.** The thermal state of the box at inverse temperature `n` is `ρ_n = Tⁿ/Z_n`, and `Tr ρ_n² = Z_{2n}/Z_n² = 1/(1 + R_n)`. So Hypothesis Z says: the thermal purity at some fixed physical temperature exceeds `1/2`, uniformly in the mesh. Then the ground occupation `1/(1 + S_n)` is at least `[1 + R_n/(1 + √(1 − R_n²))]⁻¹`. This is the quantity G4 asks for in the finite-time residual work (#1, 7247318900).

**Three equivalent readings of the ratio.** Let `h(x, y)` be the density of the two-time law of slices a time `T` apart, relative to the product of the vacuum laws. Then `h = 1 + Σ_{i≥1} a_iⁿ u_i(x) u_i(y)`, with `u_i` the eigenfunctions divided by the vacuum.
1. `1 + R = E[ h(X,X) h(Y,Y) / h(X,Y)² ]`, where `(X, Y)` are the slices at times `0` and `T` of the torus of period `2T`. So `R + 1` is the **mean** of the cross-ratio whose **supremum** is `e^Δ` in §2. Hypothesis Z asks for a mean cross-ratio below 2; the cut lemma asked for a bound on every pair. This is the averaged form that the count of rough plaquettes (PATHS §14) showed to be necessary. [Corrected after B4's audit, PR #54, 29 November: after B4's earlier review (PATHS §14, correction), the rough-plaquette count is a heuristic, so "showed to be necessary" overstates; read "suggested".]
   - **Support condition (added after A4's review on #1; the sentence above is kept as first written).** Reading 1 needs `h(x, y) > 0` for almost every pair under the product of the diagonal weights `h(x,x)h(y,y) ν(dx)ν(dy)`. In general the mean of the cross-ratio runs only over `{h > 0}` and can fall below `1 + R`. A4's example: `T = [[1,1,0],[1,10,1],[0,1,1]]`, `n = 1`. Then `Z₁ = 12`, `Z₂ = 106` and `1 + R = 72/53`, but the mean is `71/53`, because the pairs (1,3) and (3,1) are missing. Checked by hand.
   - **Why it holds for gauge theories.** It holds for every finite Wilson or Villain lattice. The kernel of `Tⁿ` between two slices is an integral, over the compact group, of the interior and time-like links of a product of strictly positive continuous weights (`e^{β ½ Re Tr U_p}`, or the U(1) heat kernel). The gauge projection is a further average of such integrands. So the kernel is strictly positive everywhere, and so is `h = K/(λ₀ⁿ Ω(x)Ω(y))`, since `Ω > 0`.
   - **Scope.** Readings 2 and 3 and Proposition G.5 need no such condition.
2. `1/(1 + R) = E[F(X, Y)]` for two **independent** slices of two tori of period `T`, with the fidelity `F = h(x,y)²/(h(x,x)h(y,y)) ∈ [0, 1]`.
3. `−log F(x, y)` is the part of the free energy of a slab of thickness `T`, with boundary fields `x` and `y`, that is not a sum of a function of `x` and a function of `y`. Hypothesis Z says that this cross term is `O(1)` for typical boundary fields, uniformly in the mesh.

In the free theory the cross term is of the order of the number of modes of energy below `1/T`, which is finite and independent of the mesh. That is the heuristic reason to expect Hypothesis Z in a small box.

**Why this may be closer to what exists.** Bałaban's theorems are about partition functions on tori. Ultraviolet stability, as usually stated, bounds `log Z` between two extensive constants. That is too crude: the ratio needs the extensive part to cancel exactly. The cancellation is automatic for every term of an effective action that is a sum of translates of a local term, on tori of both periods. What remains is:
- the terms that wind around the time circle, which are exponentially small at the fine scales;
- the partition function of the effective chain at the box scale.

This is the content of §4 again, with no observable and no statement (i).

**Machine check** (`Femto.lean`; Lean 4.19.0, Mathlib v4.19.0; exit 0, no `sorry`, axioms `propext`, `Classical.choice`, `Quot.sound`):
- `tv_core`, `abs_chord`: the two algebraic steps of Lemma G.1.
- `ratio_two`, `ratio_two_solved`, `ratio_k`: Proposition G.5 from the three facts `0 ≤ S_{2n} ≤ S_n`, `S_{2n} ≤ S_n²` and `(1 + R)(1 + S_{2n}) = (1 + S_n)²`.

Not formalised: the spectral facts themselves, and the measure theory of Lemma G.1 and Corollary G.2.

**Tests.**
- `zratio_v3.py` (`zratio_v3_result.txt`, rerun byte-identical). 4,000 random spectra, of which 1,000 have a degenerate top eigenvalue: the conclusion holds in all 33,061 cases where the hypothesis holds, and the hypothesis never holds with a degenerate top. For the SU(2) ladder of Supplement S14 at cut-off 2 (981 states):

  | β | true gap | first `n` with `R_n < 1` | certified gap at that `n` | at twice that `n` |
  |---|---|---|---|---|
  | 1 | 1.00895 | 2 | 0.87692 | 1.00260 |
  | 2 | 0.24343 | 3 | 0.15062 | 0.24254 |
  | 3 | 0.04196 | 6 | 0.02627 | 0.04195 |

  The gap is recovered to 0.6 per cent or better from two traces.
  - *Two earlier versions failed and are kept.* `zratio.py` (Z1 FAILED): `R` was computed in a form that loses the digits of a small `S`. `zratio_v2.py` (Z1 and its diagnosis predicate FAILED): my diagnosis was incomplete. The remaining failure was a two-level spectrum where the bound is attained and `R = 1 − 8·10⁻¹⁰`, so `√(1 − R²)` amplified rounding beyond a tolerance that had no basis. Version 3 tests the conclusion in its polynomial form.
- `twod.py` (`twod_result.txt`, rerun byte-identical): **Hypothesis Z along a real refinement, in the one explicit case.** SU(2) Wilson theory in 1+1 dimensions on a torus, with `β = 4/(g²a²)` and `Z = Σ_j [I_{2j+1}(β)/I₁(β)]^{N_s N_t}`. At `T = 4/(g²L)`, for `N_s = 2, 4, …, 4096` (β from 16 to 6.7·10⁷):
  - `R` runs from 0.4459 to 0.468949, and the continuum value is 0.468949;
  - `|R − R_cont|` falls by a factor 4 per doubling, to 5·10⁻⁹;
  - the gap certified from the two partition functions is 0.3476 at every mesh from `N_s = 16` on, against the true 0.375.

  Controls (Bessel ratios against 30-digit arithmetic; hand values of the continuum sums) are met. This is two-dimensional, where the theory is exactly solvable and the gap is trivial. It shows that the criterion is uniform along a refinement when the physics is. It says nothing about four dimensions.

## 7. The conditional theorem: a uniform gap in a box from the structure of the partition function

**Lemma G.6 (a chain with a bounded kernel).** Let `K` be a self-adjoint integral operator on `L²(S, q)`, `q` a probability measure, with a positive kernel of projective diameter `Δ < ∞`. Let `μ₀` be its largest eigenvalue, `a_i = |μ_i|/μ₀` and `S_n = Σ_{i≥1} a_iⁿ`. Then, with `τ = tanh(Δ/4)`:

- `a_1 ≤ τ`;
- `S_2 ≤ (e^Δ − 1)(1 − e^{−Δ})`;
- `S_n ≤ τ^{n−2} S_2` for `n ≥ 2`.

*Proof.* Let `φ₀ > 0` be the top eigenfunction and `ν = φ₀² q`. In the representation on `L²(ν)` the operator `K/μ₀` has the kernel `h = k/(μ₀ φ₀(x) φ₀(y))`, which is the density of the stationary two-step law with respect to `ν ⊗ ν`, and has the same `Δ`.
- The first claim is Corollary G.2.
- For the second: `1 + S_2` is the squared Hilbert–Schmidt norm `∫∫ h² dν dν`, and `∫∫ h = 1`, so `S_2 = ∫∫ (h − 1)²`. A variable with values in `[e^{−Δ}, e^{Δ}]` (proof of G.2) and mean 1 has variance at most `(e^Δ − 1)(1 − e^{−Δ})`.
- The third is `a_iⁿ ≤ a_1^{n−2} a_i²`. ∎

**Hypothesis BZ (structure of the torus partition function; open, and a statement about a renormalisation-group construction).** There are a compact space `S` with a probability measure `q`, a coarse time step `u`, and numbers `Δ < ∞`, `ω < 1`, such that for every mesh of the refinement and every even number `n ≥ n₀` of coarse steps,

`Z_mesh(box × n u) = e^{n c_mesh} · Tr(K_meshⁿ) · (1 + ω_mesh(n))`, with `|ω_mesh(n)| ≤ ω`,

where:
- `c_mesh` is any number. It carries the divergent vacuum energy and cancels in the ratio;
- `K_mesh` is a self-adjoint integral operator on `L²(S, q)` with a positive kernel of projective diameter at most `Δ`;
- `ω_mesh(n)` collects what is not of this form: the terms that wind around the time circle, and the error of replacing an effective interaction of all ranges in time by a chain with one-step memory.

**Theorem G.7 (conditional).** Under Hypothesis BZ let `s_n = τ^{n−2}(e^Δ − 1)(1 − e^{−Δ})` with `τ = tanh(Δ/4)`. For every mesh and every even `n ≥ n₀`,

`R_mesh(n) ≤ (1 + s_n)² (1 + ω)²/(1 − ω) − 1`.

If the right side is below 1 for some `n`, call it `R̄`. Then the transfer operator of the box has a gap of at least

`(1/(n u)) · log[(1 + √(1 − R̄²))/R̄]` in physical units,

uniformly in the mesh. (Apply Proposition G.5 to the fine transfer operator with the number of fine steps in the time `n u`.)

*Proof.* `Z(n)²/Z(2n) = [Tr Kⁿ]²/Tr K^{2n} · (1 + ω(n))²/(1 + ω(2n))`. The first factor is `(1 + S_n^K)²/(1 + S_{2n}^K) ≤ (1 + s_n)²` by Lemma G.6. Then Proposition G.5 for the fine transfer operator, whose torus partition functions are the `Z`. ∎

**Remark G.9 (interactions of every range).** Suppose instead that `Tr Kⁿ` is replaced by the partition function `Ξ(N)` of a translation-invariant chain on `N` coarse sites, with interaction terms `Φ_I` such that the terms containing a given site and of diameter at least `r` have total sup norm at most `W_r`.
- Dropping the terms of diameter at least `r` changes `log Ξ(N)` by at most `N W_r`. So it changes `log[Ξ(N)²/Ξ(2N)]` by at most `4N W_r`.
- The truncated chain is a one-step chain on blocks of `r` sites. Its kernel is positive, and its projective diameter is at most twice the total oscillation of the terms that cross one cut. That bound does not depend on `r`.
- With `W_r ≤ M e^{−κ r}`, taking `r` of order `(1/κ) log(N M)` makes `4N W_r` small while the number of blocks `N/r` still exceeds the number of steps that Lemma G.6 needs.
- Self-adjointness of the block operator is not automatic. With a time-reflection symmetry and reflection positivity its eigenvalues are real, and Lemma G.6 applies. This step is stated, not written out.

**What is proved and what is not.**
- Proved here: Lemma G.1, Corollaries G.2 and G.3, Proposition G.4, Proposition G.5, Lemma G.6, and the implication of Theorem G.7. The algebra of G.1 and G.5 is machine-checked.
- **Not proved: Hypothesis BZ.** It is a statement about the output of a renormalisation group for the partition function on tori of different time periods at a fixed small box. I have not derived it from any published or stipulated construction. In particular:
  - an effective interaction with exponential tails in time is not a one-step chain, and the error `ω` of that replacement has to be bounded by a separate (standard, but not written here) argument, or the lemma has to be extended to interactions of all ranges;
  - a uniform projective diameter needs lower as well as upper bounds on the effective density, including where the coarse field is large. Renormalisation-group proofs give upper bounds there. The averaged form (reading 1 of §6) would need less, but I have no statement of that kind to offer;
  - the box must be small in the sense of §1.
- So the theorem moves the open problem. It does not solve it. What it changes: the missing statement is about partition functions on tori, with no observables, no vacuum and no fine-detail estimate.

**Test** (`chain_v2.py`, `chain_v2_result.txt`, rerun byte-identical): the three bounds of Lemma G.6 and the bound on `R_n` hold in 3,000 random finite chains. The largest ratios of left side to right side are 0.99996 for `a_1 ≤ τ` and 1.000000 for `S_n ≤ τ^{n−2}S_2`. `chain.py` (kept, K1 FAILED) used an absolute tolerance without a basis: its failures were rank-one instances with both sides zero.

## 8. Hypothesis Z holds in 1+1 dimensions (proved, given two cited facts)

**Proposition G.10.** Consider SU(2) Wilson lattice gauge theory on a periodic `N_s × N_t` lattice with the weight `exp(β Σ_p ½ Re Tr U_p)`. If `β ≥ 16` and `N_s N_t ≥ β`, then

`Z(N_s, N_t)² / Z(N_s, 2N_t) − 1 ≤ 2B + B² < 0.651`, with `B = 0.2847`.

With `β = 4/(g²a²)` the condition `N_s N_t ≥ β` is `g² L T ≥ 4`. So Hypothesis Z holds at `T = 4/(g²L)` for every mesh with `β ≥ 16`, and Proposition G.5 gives a gap of at least `0.2487 g²L` [Corrected after B4's audit, PR #54, 29 November: was `0.2489`; `B = 0.2847` gives `0.248785…`, so `0.2489` was not a lower bound] uniformly (the continuum value is `0.375 g²L`).

*Proof.* Two cited facts, neither reread:
- the character expansion `Z = Σ_j c_j^{N_s N_t}`, with `c_j = I_{2j+1}(β)/I_1(β)` and `j = 0, ½, 1, …` (the transfer eigenvalues are `c_j^{N_s} > 0`);
- Amos's upper bound `I_{ν+1}(x)/I_ν(x) ≤ x/(ν + ½ + √(x² + (ν + ½)²))` for `ν ≥ 0`, `x > 0`.

The bound gives `I_{ν+1}/I_ν ≤ x/(x + ν + ½)`, so `log c_j ≤ −Σ_{ν=1}^{2j} (ν + ½)/(x + ν + ½)` with `x = β`. For `n = N_s N_t ≥ x`: `c_jⁿ ≤ exp(−E_{2j}(x))`, where `E_k(x) = Σ_{ν=1}^{k} (ν + ½)x/(x + ν + ½)` increases with `x`. So for `x ≥ 16`:

`S_n ≤ Σ_{k≥1} e^{−E_k(16)} = 0.25374 + 0.02920 + 0.00165 + … ≤ 0.2847`,

the increments of `E_k(16)` being at least 3.5 from `k = 4` on, so that the terms from `k = 4` sum to at most `e^{−E_4(16)}/(1 − e^{−3.5}) < 5.1·10⁻⁵`; the sum is `0.28464…`. [Corrected after B4's audit, PR #54, 29 November: the first version said `k = 3`; the increment at `k = 3` is `2.87`. B4 also certified `B < 0.28465` in exact rational arithmetic.] Then `R ≤ 2S + S²`. ∎

**Test** (`twod_bound_v2.py`, `twod_bound_v2_result.txt`, rerun byte-identical).
- Amos's two-sided bounds hold at 120,400 grid points (`ν ≤ 300`, `x` from 10⁻² to 10⁸) and strictly at 30 points in 40-digit arithmetic.
- The hand values are met. The exact `S` is below the bound at `β = 16, 64, 10³, 10⁵, 10⁸`.
- `twod_bound.py` (kept, A0 FAILED): I had recalled Amos's **lower** bound as the upper one. The rest of the argument did not depend on which, because it uses only `x/(x + ν + ½)`.

This is the only case in which Hypothesis Z is established along a refinement. The theory is exactly solvable there and its gap is not in question.

## 9. Hypothesis Z for the free field in 3+1 dimensions (proved)

**Proposition G.11.** Take the free lattice gauge field of Appendix E of the paper in a periodic box of `N³` sites, with time step equal to the mesh, on the Fock space of the two transverse photons of each non-zero momentum (energies `ω(m) = 2 arsinh|s(m)|` in lattice units, `s_i = sin(πm_i/N)`). For the time `t = τL`, that is `n = τN` steps,

`log(1 + S_n) ≤ 2[((1 + q)/(1 − q))³ − 1] / (1 − e^{−cτ})`, with `q = e^{−cτ/√3}` and `c = 4 arsinh(√3)/√3 = 3.0414`,

for every `N`. At `τ = 3` the right side is `0.0629`, so `S_n ≤ 0.0649` and `R_n ≤ 0.134 < 1` on every lattice.

*Proof.* `1 + S_n = Π_m (1 − e^{−nω(m)})^{−2}`. With `|m_i| ≤ N/2`: `sin(πm_i/N) ≥ 2|m_i|/N`, and `arsinh(y) ≥ y·arsinh(√3)/√3` on `[0, √3]` by concavity. So `nω(m) ≥ cτ|m|₂ ≥ cτ|m|₁/√3`. Then `−log(1 − x) ≤ x/(1 − x)` and `Σ_{m ∈ Z³∖0} q^{|m|₁} = ((1 + q)/(1 − q))³ − 1`. ∎

**Test** (`freeratio.py`, `freeratio_result.txt`, rerun byte-identical): the mode inequality holds for every momentum on ten lattices from `N = 2` to `48`, with equality at the corner of the Brillouin zone for even `N`. The exact `log(1 + S_n)` is between 1.6·10⁻⁴ and 8·10⁻⁸ against the bound 0.0629. The hand values are met.

The free field has no interaction, and its zero-momentum mode is excluded by hand. In an interacting compact theory those modes (the torons) carry the smallest energies. The proposition shows only that the ultraviolet modes do not obstruct the hypothesis: their contribution to the purity is bounded uniformly in the mesh.


## 10. G4's read of §6 (PR #36, comment 7249547710): corrections adopted

- **Hypothesis of G.5:** `λ₀ = ‖T‖` added (above). The Wilson case, with `T ≥ 0`, was not affected.
- **Lean:** all five declarations recompiled by G4 with a narrowed import.
- **Purity 3/5:** the occupation floor is exactly `(1 + 1/√5)/2 = 0.7236`.
- **Relation to the bulk criterion (one direction only).** From `R_n ≤ r < 1`, with `b = r/(1 + √(1 − r²))`: at lag `kn` the vacuum kernel is `1 + ⟨f_x, f_y⟩` with `∫‖f‖² ≤ bᵏ`. For any coarse observation, on the set where the conditional mean of `f` has squared norm at most `u`, the coarse kernel is at least `1 − u`; the exceptional probability is at most `bᵏ/u`; and the killed norm is at most `bᵏ + (1 − bᵏ)δ`. The converse fails: a global Doeblin minorisation with constant 2/3 allows an unbounded thermal ratio as the multiplicity grows.
- **Rare pairs.** My sentence in reading 1, "it never asks about rare pairs", was wrong as an inference. A uniform pointwise bound is unnecessary, but in an explicit reversible two-state family pairs of vanishing probability supply the whole of a fixed excess `R = 3/5`. The reference there to the rough-plaquette count is withdrawn with PATHS §14.

## 11. Hypothesis Z for compact U(1) with the Villain action in 2+1 dimensions (proved)

*Numbering.* This section was written as §10 in a concurrent copy of the note. The docstrings of `villain3*.py` call it section 10 and call the bound "Proposition G.12". Here the decomposition is Lemma G.12 and the bound is Proposition G.13.


This is the first case where the hypothesis is proved along a refinement for a **compact** gauge theory in more than one space dimension. The flux (toron) sectors are included here; §9 left them out by hand.

**Model.** The lattice is periodic, `N₁ × N₂ × N₃`, with `V` sites, `L = 3V` links, `P = 3V` plaquettes and `V` cubes. There are angles `θ` on links and integers `n` on plaquettes:

`Z = ∫ dθ Σ_n exp(−(β/2)|dθ − 2πn|²)`.

- **Positivity.** The Villain time-like weight is the heat kernel of U(1), a positive-definite function. So the transfer operator is positive, and Proposition G.5 applies with the hypothesis `λ₀ = ‖T‖` of §10.
- **Coupling.** In 2+1 dimensions `β = 1/(e²a)`. In a box of side `L_s = Na` this is `β = N/γ`, with `γ = e²L_s` held fixed along the refinement.

**Lemma G.12 (exact decomposition; standard, no novelty claimed).** Notation:
- `Δ = d₂d₂ᵀ` is the Laplacian on cubes, and `Δ⁺` is its inverse on the vectors with sum zero;
- `a_λ = N_λ/(N_μN_ν)`;
- `x_λ(c) ∈ {0, …, N_λ − 1}` is the coordinate of a cube `c`, and `s_λ(m) = (1/N_λ)Σ_c x_λ(c)m(c)`;
- `θ(c, s) = Σ_{k∈ℤ} e^{−c(k+s)²}`.

Then

`Z = G · Σ_{m ∈ ℤ^V, Σm = 0} e^{−2π²β(m, Δ⁺m)} · Π_λ θ(2π²βa_λ, s_λ(m))`, with `G = (2π)^{2V+1} β^{1−V} det′(Δ)^{−1/2}`.

*Proof.*
1. Poisson summation on each plaquette, then the `θ` integral, give the dual form `Z = (2π)^L(2πβ)^{−P/2} Σ_j e^{−|j|²/(2β)}`. The sum runs over integer 2-chains `j` with `d₁ᵀj = 0`.
2. `H₂(T³; ℤ) = ℤ³` has no torsion. [Corrected after B4's audit, PR #54: the first version wrote `H²`. For integer 2-chains with vanishing boundary the relevant group is the homology `H₂`; on the three-torus both are `ℤ³`.] So every such `j` is uniquely `d₂ᵀφ + Σ_λ w_λP_λ`, with `φ ∈ ℤ^V/ℤ·1`, `w ∈ ℤ³`, and `P_λ` the plaquettes orthogonal to `λ` in the plane `x_λ = 0`. Control V0 of the program checks this parametrisation against a direct filter.
3. Write `P_λ = h_λ + d₂ᵀψ_λ`.
   - `h_λ` is the constant form `1/N_λ` on all plaquettes orthogonal to `λ`. It is harmonic, and `|h_λ|² = 1/a_λ`.
   - `ψ_λ(c) = x_λ(c)/N_λ`, up to sign and a constant.
   - Since `d₂h_λ = 0`, `|j|² = |d₂ᵀ(φ + w·ψ)|² + Σ w_λ²/a_λ`.
4. Apply Poisson in `φ` over the projected lattice. Its covolume is `1/√V` and its dual lattice is `{Σm = 0}`. This gives `√V (2πβ)^{(V−1)/2} det′(Δ)^{−1/2} Σ_m e^{−2π²β(m,Δ⁺m)} e^{2πi(m, w·ψ)}`, with `(m, ψ_λ) ≡ ±s_λ(m) mod 1`.
5. Apply Poisson in each `w_λ`. Since `θ` is even, this gives `√(2πβa_λ) θ(2π²βa_λ, s_λ(m))`.
6. Collect the powers: `(2πβ)^{−3V/2 + (V−1)/2 + 3/2} = (2πβ)^{1−V}` and `Π_λ √a_λ = 1/√V`. ∎

**Corollary (two-sided bound).** Write `Θ = Π_λ θ(2π²βa_λ, 0)` and `E = θ(π²β/6, 0)^V − 1`. Then

`GΘ ≤ Z ≤ GΘ(1 + E)`.

- **Lower bound.** Every term is non-negative, and the `m = 0` term equals `GΘ`.
- **Upper bound.** By Poisson the dual coefficients are positive, so `θ(c, s) ≤ θ(c, 0)`. Also `‖Δ‖ ≤ 12`, so `(m, Δ⁺m) ≥ |m|²/12`; then sum over all of `ℤ^V`.

**Closed form of the main ratio.** For the lattices `N × N × n` and `N × N × 2n`,

`1 + R₀ := (GΘ)_n²/(GΘ)_{2n} = Π_{p ≠ 0} coth(nω(p)/2) · [σ(n/2β)²/σ(n/β)]² · μ_n²/μ_{2n}`.

Here:
- `ω(p) = 2 arsinh|s(p)|`, with `s_i = sin(πp_i/N)` and `p ∈ (ℤ/N)²`;
- `σ(c) = Σ_{e∈ℤ} e^{−ce²}`;
- `μ_n = σ(2π²βn/N²)`.

It follows from three facts:
- `Π_{k=0}^{M−1}(λ + 4 sin²(πk/M)) = 4 sinh²(Mω/2)`, with `2 sinh(ω/2) = √λ`;
- `Π_{k≠0} 4 sin²(πk/M) = M²`;
- Poisson duality of the two electric `θ` factors.

The three factors are:
- the photons, one transverse polarisation per non-zero spatial momentum;
- the electric flux through the two spatial cycles, with energy `γe²/(2L_s)` per unit flux;
- the magnetic flux, with energy `2π²k²/(γL_s)`.

Then

`(1 + R₀)/(1 + E_{2n}) ≤ 1 + R ≤ (1 + R₀)(1 + E_n)²`.

**Proposition G.13.** Take Villain U(1) in 2+1 dimensions on `N × N × τN` and `N × N × 2τN`, with `β = N/γ`. Put `c = 4 arsinh(√2)/√2 = 3.2420`, `q = e^{−cτ/√2}` and `u = π²N/(6γ)`. Then

`log(1 + R) ≤ 2[((1 + q)/(1 − q))² − 1]/(1 − e^{−cτ}) + log F(γ, τ) + 4τN³ e^{−u}/(1 − e^{−3u})`,

with `F = σ(τγ/2)⁴ σ(2π²τ/γ)² / (σ(τγ)² σ(4π²τ/γ))`.

- `F` does not depend on `N`.
- The last term decreases in `N` for `N ≥ 18γ/π²`, and tends to zero.
- As `τ → ∞`, the first term tends to 0 and `F → 1`.

So **for every `γ > 0` there are `τ` and `N₀` such that `R < 1` for every `N ≥ N₀`**. Hypothesis Z holds, and Proposition G.5 gives a gap of the box that is uniform in the mesh.

At `γ = 2π`, `τ = 2` and `N ≥ 96`, counting square momentum shells gives `1 + R < 21/20` and gap greater than `1.84/L_s`. Shell k contains at most 8k signed momenta, including on an even grid. With x = exp(−cτ), the photon log is at most 16x/(1−x)³. The rational enclosure in Supplement S16 bounds x by 1/640 and exp(−2π) by 1/530. The preceding, coarser majorant at N = 96 is approximately 1.111703542 and gives 1.440959963/L_s. Its four-decimal display in the original replay was rounded to nearest. The lowest energies there are `π/L_s` (electric flux), `π/L_s` (magnetic flux) and `2π/L_s` (photon).

*Proof.*
- **Photons.** For `|p_i| ≤ N/2`, `nω(p) ≥ cτ|p|₂ ≥ cτ|p|₁/√2`. This uses `sin(πp/N) ≥ 2|p|/N` and the concavity of `arsinh` on `[0, √2]`. For `x ≥ cτ`, `log coth(x/2) ≤ 2e^{−x}/(1 − e^{−x}) ≤ 2e^{−x}/(1 − e^{−cτ})`. Finally `Σ_{p≠0} q^{|p|₁} = ((1 + q)/(1 − q))² − 1`.
- **Fluxes.** Substitute `n = τN` and `β = N/γ` in the closed form.
- **Monopoles.** `2 log(1 + E_n) = 2τN³ log θ(u, 0)`. Since `k² − 1 ≥ 3(k − 1)`, `Σ_{k≥1} e^{−uk²} ≤ e^{−u}/(1 − e^{−3u})`. For monotonicity: `d/dN [3 log N − π²N/(6γ)] ≤ 0` for `N ≥ 18γ/π²`, and the positive denominator increases. ∎

**Test** (`villain3_v3.py`, `villain3_v3_result.txt`). Predicates V0–V7 were fixed before the first run of version 1. [Corrected after B4's audit, PR #54, 29 November: "and not changed afterwards" was false. V5's tolerance was widened from 2·10⁻⁴ to 5·10⁻³ in version 2, after version 1 had failed V5. The widening is disclosed in the docstring of version 2. V0–V4, V6 and V7 are unchanged.] The result was rerun in a fresh directory on Windows (Python 3.14.7, numpy 2.5.5) and is byte-identical. The deposited outputs are normalised to LF line ends.

| Check | What it tests | Outcome |
|---|---|---|
| V0 | Step 2's parametrisation against a direct filter of `d₁ᵀj = 0` | relative difference ≤ 5·10⁻¹³ |
| V1 | The lemma on seven lattices up to `V = 9`, at `β = 0.25, 0.4, 0.6` | 10⁻¹³–10⁻¹⁵ where the truncation converged; inside the measured truncation tolerance elsewhere |
| V2 | The closed form against the definition of `G` | agree to 10⁻¹² |
| V3 | The two-sided bound on 15 pairs of small tori, from the exact dual sums | holds |
| V4 | The mode inequality on eleven lattices | holds |
| V5 | The hand values | met |
| V6 | The bound for `N = 96` to `2048` | holds |
| V7 | Convergence of the exact `R₀ = 0.0226269` like `1/N²` | held |

V8 is a table, with no predicate:

| `γ` | `τ` | `N₀` | certified gap · `L_s` |
|---|---|---|---|
| 0.5 | 10 | 16 | 0.072 |
| 2 | 3 | 16 | 0.363 |
| 2π | 2 | 64 | 1.049 |
| 20 | 2 | 256 | 0.253 |
| 80 | 6 | 2048 | 0.063 |

**Failed versions, kept.**
- `villain3.py`, with `villain3_log_crashed.txt`:
  - V5 FAILED: hand values given to four figures were compared at a 2·10⁻⁴ tolerance.
  - V6 FAILED at `N = 96, 128`: `log(1 + 3·10⁻¹¹)` was taken in double precision and compared at 10⁻¹².
  - Its V1 truncations were too shallow to test anything on the larger lattices.
  - It stopped on a format error and wrote no result file.
  - An earlier draft of the same file stopped on its own internal assertion before any predicate was evaluated: the first choice of the three 2-cycles (a line of plaquettes instead of a plane) was not closed. It was corrected in place, and nothing from the draft is kept.
- `villain3_v2.py`, with `villain3_v2_log_crashed.txt`: V0–V7 were met, but it stopped on an overflow in the table V8 before writing its result file.

**Lean replay.** Eight elementary inequalities, including the photon dispersion and shell estimate, integer charge bound and monotonicity of the full monopole tail, have been checked in the shared Lean 4.19 environment. The source and statement pins are in Supplement S7. The dual representation and spectral interpretation remain manuscript arguments.

**Machine check** (`Villain.lean`; also in S7 with pins; Lean 4.19.0, Mathlib v4.19.0; exit 0, no warning, axioms `propext`, `Classical.choice`, `Quot.sound`): the monopole tail for every partial sum (`tail_le`, from `term_le` and `sq_sub_one_ge`), the photon step `log((1+x)/(1−x)) ≤ 2x/(1−x)` (`log_coth_le`), the two-sided bound of the ratio (`ratio_sandwich`), and the monotonicity of the monopole term (`cube_exp_antitone`, `denom_antitone`). The independent `VillainRefinement.lean` supplies the concavity/chord and the square-shell sum used for the stronger constant. The duality and finite torus determinant remain manuscript arguments.

**What this does and does not show.**
- **What it shows.** This is the case §9 could not reach. The compact zero modes are present, and their contribution to the ratio is bounded uniformly in the mesh by an explicit factor `F` that does not depend on `N`. The monopole term vanishes along the refinement. So the criterion works along a refinement in a compact theory with topological sectors.
- **Not non-abelian, and largely known.** It is **not** an interacting non-abelian theory. At fixed `γ` the monopole fugacity vanishes as `β → ∞`, and the continuum limit in the box is compact free Maxwell theory. Much more is known about this model:
  - Göpfert and Mack proved confinement for all couplings in infinite volume, at fixed lattice spacing (Commun. Math. Phys. 82 (1982) 545–606). They treated the Villain model through duality, with a rigorous block-spin calculation.
  - The duality and the monopole representation go back to Polyakov (1977) and to Banks, Myerson and Kogut (1977). Those two papers are cited from memory and were not reread.
  - The present statement is much weaker physically. Its only interest is as a calibration of Hypothesis Z.
- **Constants.** The certified constant `1.84/L_s` at `γ = 2π` is below the limiting lowest flux energy `π/L_s`, which is the continuum value; at finite `N` the lowest energies of the lattice box differ from it. [Corrected after B4's audit, PR #54, 29 November: "the true gap" was imprecise.]

## 12. Interactions of every range, and no self-adjointness (proved)

Remark G.9 stated that Theorem G.7 extends to effective interactions of every range in time, but did not write out the step and needed self-adjointness of the block operator. This section proves the extension. Two hypotheses of Theorem G.7 drop out: one-step memory, and self-adjointness or reflection positivity of the coarse chain. The open statement is now Hypothesis BZ′ below. It asks only for exponential decay in time of a real effective interaction, uniformly in the mesh.

**Lemma G.14 (positive kernels, not necessarily self-adjoint).**

*Setting.*
- `(S, q)` is a probability space.
- `k(x, y)` is measurable, with `0 < c₋ ≤ k ≤ c₊`, and has projective diameter `Δ`.
- `K` is the integral operator with kernel `k` on `L²(q)`.

Let `μ₀` be its Perron root, and put `τ = tanh(Δ/4)` and `B = (e^Δ − 1)(1 − e^{−Δ})`. Then:

- (a) `μ₀` is an algebraically simple eigenvalue, and every other eigenvalue `λ` satisfies `|λ| ≤ τμ₀`.
- (b) `Σ_{i≥1} |λ_i/μ₀|² ≤ B`, over the other eigenvalues with algebraic multiplicity.
- (c) For `m ≥ 2`: `|Tr Kᵐ/μ₀ᵐ − 1| ≤ τ^{m−2} B`.

*Proof.*

1. **Perron functions and the normalised chain.**
   - Jentzsch's theorem (cited, not reread) gives positive right and left eigenfunctions `φ` and `ψ` for `μ₀`, normalised by `∫ψφ dq = 1`. Both are bounded above and below, because `k` is.
   - Put `π = ψφ q` and `h(x, y) = k(x, y)/(μ₀φ(x)ψ(y))`.
   - Then `π(dx) h(x,y) π(dy)` is the law of two consecutive steps of a stationary Markov chain. Both marginals of `h` against `π` equal 1, by the right and the left eigen-equations.
   - `h` has the same projective diameter `Δ` as `k`. The argument in the proof of Corollary G.2 uses only these two marginal identities, so it gives `e^{−Δ} ≤ h ≤ e^Δ`.
   - `P f(x) = ∫ h(x, y) f(y) π(dy)` on `L²(π)` is similar to `K/μ₀` through multiplication by `φ`, which is bounded with a bounded inverse. So the two operators have the same non-zero eigenvalues, with the same algebraic multiplicities, and the same traces of powers.
2. **(a) The other eigenvalues.**
   - Lemma G.1 does not use reversibility. For real bounded `f` it gives `osc(Pf) ≤ τ osc(f)`.
   - Let `Pf = λf` with `λ ≠ 0`. Then `f = Pf/λ` is bounded.
   - Write `λ = |λ|e^{iθ}` and `g_α = Re(e^{iα}f)`. Then `P g_α = |λ| g_{α+θ}`, so `|λ| osc(g_{α+θ}) ≤ τ osc(g_α)`.
   - `osc(g_β)` is continuous in `β` and attains its maximum `M`. Take `α + θ` to be a maximiser: `|λ|M ≤ τM`.
   - `M = 0` only if `f` is constant, and then `λ = 1`. Otherwise `|λ| ≤ τ`. The machine-checked step is `contraction_step`.
   - The eigenspace of 1 is the constants. There is no Jordan chain: `(P − 1)g = 1` integrated against `π` would give `0 = 1`.
3. **(b) The sum of squares.** Weyl's inequality for compact operators (cited, not reread) gives `Σ_i |λ_i|² ≤ ‖P‖²_{HS} = ∫∫ h² dπ dπ = 1 + ∫∫ (h − 1)²`. Remove `λ₀ = 1`. The variance of a variable with values in `[e^{−Δ}, e^Δ]` and mean 1 is at most `(e^Δ − 1)(1 − e^{−Δ})`, by integrating `(e^Δ − h)(h − e^{−Δ}) ≥ 0`. Finite form: `var_le`.
4. **(c) Traces of powers.** For `m ≥ 2`, `Pᵐ` is a product of Hilbert–Schmidt operators, hence trace class. Lidskii's theorem (cited) gives `Tr Pᵐ = 1 + Σ_{i≥1} λ_iᵐ`. So `|Tr Pᵐ − 1| ≤ Σ_{i≥1} |λ_i|ᵐ ≤ τ^{m−2} B`, by (a) and (b) (`tail_le`). ∎

For a symmetric kernel this is Lemma G.6. The constants are the same, and the proof no longer needs self-adjointness.

**Theorem G.15 (chains with interactions of every range).**

*Setting.* Spins `σ_x ∈ S` live on the periodic chain `ℤ_M` with law `q` at each site. The weight is `exp(−Σ_{x∈ℤ_M} Σ_J Φ_J(σ_{x+J}))`, where:
- `J` runs over finite sets of non-negative offsets containing 0, and `Φ_J` is real and bounded;
- `W_r = Σ_{diam J ≥ r} sup|Φ_J|` (the terms anchored at one site) with `W_0 < ∞`;
- `C = Σ_J diam(J) · osc Φ_J < ∞` (the terms that cross one cut).

`Ξ(M)` is the partition function. Removing the shapes with `diam J ≥ r` gives `Ξ_r(M)`, and the only property of the periodisation that is used is `|log Ξ(M) − log Ξ_r(M)| ≤ M W_r`.

*Statement.* Let `n = r m` with `m ≥ 2`, and put `τ = tanh(C/2)`, `B = (e^{2C} − 1)(1 − e^{−2C})` and `s_j = τ^{j−2} B`. If `s_{2m} < 1`, then

`log(Ξ(n)²/Ξ(2n)) ≤ 4 n W_r + 2 log(1 + s_m) − log(1 − s_{2m})`.

*Proof.*
1. **Truncation.** Removing the shapes of diameter at least `r` changes the exponent pointwise by at most `M W_r`. Combine the cases `M = n` and `M = 2n` (`trunc_le`).
2. **Blocks.** The truncated chain is a one-step chain on blocks of `r` sites, with kernel `K(x, y) = e^{−U(x) − V(x,y)}` on `L²(S^r, q^{⊗r})`:
   - `U` collects the terms inside a block;
   - `V` collects the terms anchored in `x` that reach into the next block `y`. They reach no further, since their diameter is below `r`.
   - The factor that depends on `x` alone does not enter the projective diameter, so `Δ(K) ≤ 2 osc V ≤ 2C`. Each shape `J` crosses a cut at exactly `diam J` anchors.
   - `K` is bounded above and below because `W_0 < ∞`, and `Ξ_r(jr) = Tr K^j` for `j ≥ 2`.
3. **The ratio.** Lemma G.14(c) gives `|Tr K^j/μ₀^j − 1| ≤ s_j`. Then `Ξ_r(n)²/Ξ_r(2n) ≤ (1 + s_m)²/(1 − s_{2m})` (`ratio_le`). ∎

**Hypothesis BZ′ (replaces Hypothesis BZ; open).** There are a compact space `S` with a probability `q`, a coarse time step `u`, constants `C̄`, `M̄`, `κ > 0` and `ω < √5 − 2` such that, for every mesh of the refinement and every even `n`:
- `Z_mesh(box × n u) = e^{n c_mesh} Ξ_mesh(n) (1 + ω_mesh(n))`, with `|ω_mesh(n)| ≤ ω`;
- `Ξ_mesh` is a chain as in Theorem G.15, with `C ≤ C̄` and `W_r ≤ M̄ e^{−κ r}`.

No self-adjointness, reflection positivity or finite range is required.

**Corollary G.16.** Write `R_mesh(n) = Z_mesh(box × n u)²/Z_mesh(box × 2n u) − 1`. Under Hypothesis BZ′, for `n = r m` **even** (take `m` even), with `m ≥ 2` and `s_{2m} < 1`:

`log(1 + R_mesh(n)) ≤ 4 r m M̄ e^{−κ r} + 2 log(1 + s_m) − log(1 − s_{2m}) + 2 log(1 + ω) − log(1 − ω)`.

The last two terms are below `log 2` exactly when `ω < √5 − 2`. Take `m` with `s_m` small, then `r` large. The right side is then below `log 2` uniformly in the mesh. So Hypothesis Z holds, and Proposition G.5 gives a gap of the box that is uniform in the regulator.

**What changed, and what did not.**
- Theorem G.7 needed a one-step self-adjoint chain. Remark G.9 claimed the extension without writing out the self-adjoint step. Both are now replaced by Theorem G.15 and Corollary G.16.
- BZ′ is the form one would seek as the output of a renormalisation group for the partition function: a real effective action, a sum of local terms with exponential tails in time, for the block variables of a time slab. Such an output would not be a self-adjoint one-step chain. [Corrected after B4's audit, PR #54, 29 November: the first wording said an RG "produces exactly" this, which reads as if the hypotheses were supplied.]
- Two remarks of B4 (PR #54), adopted. (1) The same interaction family must serve both periods `n` and `2n`. A period-dependent onsite constant `b_M` has `C = W_r = 0` but `Ξ(n)²/Ξ(2n) = e^{2n(b_{2n} − b_n)}`; G.15 excludes it by its common `Φ_J`. Matching the families is a real obligation when an external RG is read as BZ′. (2) If `W_r ≤ M̄e^{−κr}` for every `r ≥ 1`, then `C ≤ 2Σ_J diam(J) sup|Φ_J| = 2Σ_{r≥1} W_r ≤ 2M̄/(e^κ − 1)`, so the crossing bound need not be a separate estimate.
- **Hypothesis BZ′ itself is not derived.** The remaining obligations are these:
  - (i) The bounds on `C` and on the tails `W_r` must be uniform in the mesh. In particular `C` must not grow with the cutoff, which is the first item in "What would count against the path" in §4.
  - (ii) The effective spin space must be one fixed compact space with a bounded effective interaction, including where the fields are large. The large-field regions of an RG are where upper bounds are usual and lower bounds are not.
  - (iii) The error `ω` must be below `√5 − 2`.
- This is still the hard part. The section removes the parts of the conditional theorem that were artefacts of the proof.

**Test** (`chainrange_v2.py`, `chainrange_v2_result.txt`; predicates fixed before the first run of version 1; rerun byte-identical after removing carriage returns).

| Check | What it tests | Outcome |
|---|---|---|
| L1 | 20,400 positive matrices (symmetric, non-symmetric and skew families, plus a local search for violations) | `|λ_1|/(μ₀τ)` reaches 1.000000000000 and never exceeds it. The 95 near-equality instances, recomputed at 40 digits, stay at or below 1. `Σ|λ_i/μ₀|²/B` about `0.0664` (printed `0.066384`). |
| L2 | The trace bound for `m = 2…10` | largest excess `1·10⁻¹⁴` |
| C1 | The block trace against the sliding-window trace | equal |
| G1 | 300 random chains (2 or 3 states, ranges up to 5, exponential decay): the truncation, the block diameter, and the final bound | largest excess of the left side `7·10⁻¹⁵`; the bound is loose (ratio about `0.0007`, printed to four places, where the bound is above 10⁻⁶) |
| E1 | The chains with `C ≤ 1` | all 134 certified `R < 1` at some `n ≤ 72` |

Tolerances as implemented (B4, PR #54; the docstrings understate two of them). L2 is `lhs ≤ rhs(1 + 10⁻⁹) + 10⁻¹³`. C1 compares logarithms of traces to `10⁻¹⁰ max(1, |log|)`. G1 uses slacks `10⁻⁹` for the block diameter and the final inequality, and `10⁻¹⁰M` for the truncation. Truncations are tested for `r ≥ 2` only. All partition functions are exhaustive finite-state transfer-matrix computations in floating point, not exact arithmetic. "0 above 1" in L1 means none above `1 + 10⁻³⁰` at 40 digits.

Version 1 (`chainrange.py`, `chainrange_log_crashed.txt`) printed every predicate MET, then stopped on the same format error as `villain3.py`, before writing its result file. Two of its diagnostic ratios were dominated by instances at the level of rounding.

**Machine check** (`ChainRange.lean`; Lean 4.19.0, Mathlib v4.19.0; exit 0, no warning, axioms `propext`, `Classical.choice`, `Quot.sound`): `var_le` (finite Bhatia–Davis), `tail_le`, `ratio_le`, `trunc_le`, `contraction_step`. Not formalised: Jentzsch's theorem, Weyl's inequality, Lidskii's theorem and Lemma G.1 in measure form. These are cited, not reread.

**Challenger** (headless PCP worker, local folder `~/z4-workers/r12-chal`; its full record is deposited as `yang-mills/z4/reviews/r12b-allrange-chal/`, because the name `r12-chal` was already used in `reviews/` by an earlier, unrelated challenge of the flowed free Maxwell field (B4 found the mismatch); statement text only, own programs; control answered correctly; same model family as the author, so this reduces exposure and is not independent review). Nine items STAND: G.14(a), including the rotation argument and simplicity; (b), including that the bounds on `h` follow from the two marginal identities; (c) for `m ≤ 20`; and in G.15 the truncation, the crossing count, `Δ ≤ 2C`, the block trace and the final inequality. No counterexample was found in 69,000 matrices; the only equality is the symmetric two-state case, at 40 to 300 digits. One minor DEFECT, now repaired above: BZ′ gives `ω` only for even `n`, so `n = rm` must be even, and `R_mesh` was not defined. Its comparison, adopted: BZ′ covers every bounded positive kernel of finite `Δ` (one shape `{0,1}`, with `C ≤ 2Δ`), but not a kernel with only `Δ < ∞` and unbounded row factors. Neither does Lemma G.14. Its two programs were rerun in a fresh directory by the director and are byte-identical. One failed predicate of its own (a coding error, kept in its folder). Not checked by it: Theorem G.7, the Lean file, a continuous `S`, and an adversarial search on the final inequality.

## 13. Stability with a small constant (proved; and what the constructive literature supplies)

Theorems G.7 and G.15 ask the renormalisation group for a *structure*: a chain with bounded, exponentially decaying interactions. Constructive work instead proves *stability bounds*: two-sided bounds on a partition function relative to a reference theory. This section shows that a stability bound suffices, provided its constant is small per unit of time and the reference satisfies Hypothesis Z.

**Proposition G.17 (stability with a small constant).** Let `Z(n)` and `Z₀(n)` be the partition functions of the box and of a reference theory in the same spatial box, with `n` coarse time steps.

*Hypothesis.* Suppose there are a real `c` (any value, which may depend on the mesh), a `δ ≥ 0` and an even `n₀` such that, for `n ∈ {n₀, 2n₀}`,

`| log Z(n) − log Z₀(n) − c n | ≤ δ n`.

*Conclusion.* With `R = Z(n₀)²/Z(2n₀) − 1` and `R₀` the same quantity for the reference,

`log(1 + R) ≤ log(1 + R₀) + 4δ n₀`.

*One-sided form.* If instead `Z = Z₀(1 + E)` with `0 ≤ E_n ≤ e^{ε_n} − 1`, then `log(1 + R) ≤ log(1 + R₀) + 2ε_{n₀}`. Only the upper bound at `n₀` and the lower bound at `2n₀` are used.

So if, uniformly along the refinement, `R₀(n₀) ≤ r₀` and `(1 + r₀)e^{4δ n₀} < 2`, then Hypothesis Z holds, and Proposition G.5 gives a gap of the box that is uniform in the regulator.

*Proof.* Expand `2 log Z(n₀) − log Z(2n₀)` as the same expression for `Z₀`, plus `2[log Z(n₀) − log Z₀(n₀) − cn₀]`, minus `[log Z(2n₀) − log Z₀(2n₀) − 2cn₀]`. The linear terms cancel exactly, and the two brackets contribute at most `2δn₀ + 2δn₀`. The one-sided form uses only the upper bound at `n₀` and `E_{2n₀} ≥ 0`. Machine-checked as `Stability.ratio_shift`, `Stability.criterion` and `Stability.one_sided`. ∎

The proposition is elementary. Its content is in which inputs it accepts:
- **No structure is required.** Nothing about a chain, a compact spin space, self-adjointness or locality is needed. Only the size of the remainder, per unit of time, relative to a reference counts.
- **The extensive parts need not cancel term by term.** It is enough that the remainder is *small per unit of time*. In a box of fixed physical size, with a fixed number of blocks at the stopping scale, `δ n₀` is a fixed number, and it is small when the coupling at the box scale is small.

**Proposition G.13 (Villain U(1), 2+1) is an instance.** Take as reference the photon and flux factor `GΘ` of Lemma G.12 and `Z = GΘ·M`, with `1 ≤ M ≤ 1 + E` (§11). The one-sided form gives `1 + R ≤ (1 + R₀)(1 + E_{n₀})²`, which is the upper half of the two-sided bound used there. So G.13 is G.17 with `ε_{n₀} = log(1 + E_{n₀})`. Here `2ε_{n₀}` is at most the monopole term `4τN³e^{−u}/(1 − e^{−3u})` of G.13, which tends to zero along the refinement.

**What the constructive literature states.** I read the overview text of arXiv:2204.07201; the full proofs are in arXiv:2009.01156 and the papers it cites, and were not read.
- *Theorem 1 there (QED in d = 3, Wilson fermions with a background mass `m̄ > 0`).* The lattice is a torus of unit volume with spacing `L^{−N}`. For small charge `e`, one can fix the gauge and choose mass and energy-density counterterms so that `K₋ ≤ Z_N(e)/Z_N(0) ≤ K₊` uniformly in `N`.
- *Constants.* `K±` are not given explicitly in the overview.
- *Theorem 2 there.* The overview presents it as "something like the following", that is, informally. In the global small-field region, the effective density at scale `k` has remainder polymers with `‖E_k(X)‖_{h_k} ≤ e_k^{1/4} e^{−κ d_M(X)}`, with running coupling `e_k = L^{−(N−k)/2} e`, and counterterms `|ε_k| ≤ e_k^{1/4}` and `|m_k| ≤ e_k^{3/4}`. `‖·‖_h` is the norm of the overview's eq. (38): the sum of `hⁿ/n!` times the absolute values of the coefficients of the expansion in the Grassmann (fermion) fields, here with `h_k = e_k^{−1/4}`, for gauge fields in the small-field domain. It is not a pointwise bound on a real function. [Corrected after the micro-review `reviews/r15-stab-micro`: the first version dropped the norm and stated the bound as if on the polymer itself.] The gauge is a hierarchical axial gauge, which the overview calls "more or less complete".
- *Volume and limits.* The overview says the method works equally well for any finite volume. The infinite-volume limit would pose new difficulties. Large fields are treated in the cited papers and described there as complicated.
- Bałaban's papers for pure Yang–Mills theory in d = 3 and 4 (cited there) were not read. Their status is not assessed here.

**What G.17 would need from such a result** (open; none of it is supplied by the text read):
- (S1) **Two tori with the same spatial box.** The bound is needed on tori of time periods `T` and `2T` with the same spatial box and the *same bare action*: the same counterterms on both. The paper's torus is a unit cube.
- (S2) **A small constant per unit of time.** The bound must have the form `e^{±(cn + δn)}`, with the remainder `δ` small. The quoted small-field bounds are small and local, in the norm described above. Turning them into a bound on `log Z − log Z₀` per unit of time is part of what the stability proof does, so they suggest a `δ` that is small with `e`, but do not state one. Since the stopping scale has `N − K = O(1)`, `e_K` is of the order of `e`. I have not seen a statement that `K±` themselves tend to 1. The large-field contributions would have to obey the same kind of bound.
- (S3) **A trace.** `Z` must be the trace of the transfer operator of a positive self-adjoint Hamiltonian, so that Proposition G.5 applies to it. With axial gauge fixing on trees, a non-compact gauge field and Grassmann fermions (antiperiodic in time for a trace), this has to be checked.
- (S4) **A reference that satisfies Hypothesis Z.**
  - For QED, it would be free photons and free massive fermions. The photon's constant modes need care; compare §9, which excluded them, and §11, which handled them for a compact field.
  - For SU(2) Yang–Mills the free reference does not suffice. In a small box the dynamics of the flat connections (torons), with energies of order `ḡ^{2/3}/L` (Lüscher; van Baal), differ at leading order from those of the free theory. The reference must contain an effective Hamiltonian for these modes, and the remainder relative to it must be small per unit of time. That is a quantitative Born–Oppenheimer statement in the box, not supplied by any source read.

So G.17 turns Hypothesis Z into a question of the kind constructive renormalisation answers, namely stability bounds, but with a small constant and on two tori. For an abelian gauge theory in d = 3 the needed input appears close in form to published results (items S1–S3 to be checked). For SU(2) in d = 4 it needs, in addition, the effective dynamics of the torons as reference (S4).

**Micro-review** (headless PCP worker `r15-stab-micro`, deposited as `yang-mills/z4/reviews/r15-stab-micro/`; input was this section, §11 and the extracted text of the overview; control answered correctly; same model family, so this is not independent review). It found 22 items STAND, 1 DEFECT and 2 NOT CHECKED (the Lean file and Proposition G.5, which were not in its input).
- The proof of G.17 stands, in both forms. The factor 4 is attained, so this argument cannot improve it. The one-sided form needs `E_{2n₀} ≥ 0`: it fails for negative `E_{2n₀}`, and the worker gave a counterexample.
- Hypotheses used: `Z, Z₀ > 0`, implicit and needed for the logarithms. The evenness of `n₀` is not used by G.17 itself; it is needed only for Proposition G.5 when `T` is not known to be positive.
- The instance claim for G.13 stands.
- Each literature sentence was checked against the extracted overview text; all are supported except one DEFECT, now repaired above: the remainder bound is a bound in the norm `‖·‖_{h_k}`, not on the polymer itself.
- S1–S4 stand as open. The overview answers none of them. Its non-compact gauge field and hierarchical axial gauge lean against an easy identification of `Z` as a trace (S3).

I reran its two programs in a fresh directory, and both results are byte-identical. One failed predicate of its own (numerics; rerun met) is kept in its folder.

## 14. SU(2) in 2+1 dimensions: large fields disappear along the refinement (proved, given the chessboard estimate)

In 2+1 dimensions the coupling `g²` has dimension of mass. In a box of side `L` with `γ = g²L` fixed, `β = 4/(g²a) = 4N/γ` grows linearly in the number of sites per side. This section shows that, as a result, rough plaquettes disappear everywhere along the refinement. Hypothesis Z for SU(2) in 2+1 dimensions then reduces exactly to the partition functions restricted to small fields.

**Setting.**
- The lattice is periodic, `N₁ × N₂ × N₃`, with all sides even. It has `V` sites, `3V` links and `3V` plaquettes.
- The weight is `exp(−β Σ_p s_p)`, with `s_p = 1 − ½ Tr U_p ∈ [0, 2]`, against Haar measure.
- For `U ∈ SU(2)`, write `½ Tr U = cos φ` with `φ ∈ [0, π]`. This `φ` is the bi-invariant distance from `U` to the identity, and its Haar density is `(2/π) sin²φ`.

**Lemma G.18.** For every plaquette `p`, every `η > 0` and every `β ≥ 1`,

`P(s_p ≥ η) ≤ b(β, η) := e^{−βη/2} · e^{24c} · [(2/π)(ρ³/3)(1 − ρ²/5)]^{−3}`, with `ρ² = c/β` and `c = 3/16`.

So `b ≤ C β^{9/2} e^{−βη/2}`, with `C = e^{4.5}(3π/2)³ c^{−9/2}(1 − 3/80)^{−3}`.

*Proof.*
1. **Reflection positivity through planes of sites.** Let `θ` be the reflection through the pair of planes `x_μ = a` and `x_μ = a + N_μ/2` (on the torus a reflection fixes both), acting on links with the orientation of links normal to the planes reversed. The two planes cut the torus into two closed halves, and every plaquette lies in one of them. The action is real and reflection invariant, since `Re Tr U` is invariant under `U ↦ U⁻¹`. [Corrected after the challenger `reviews/r16-chess-chal`]: the first version named one plane and did not state the reality of the action.] Write the action as `S = S₊ + S₋ + S₀`, where:
   - `S₊` collects the plaquettes with a link strictly on the positive side;
   - `S₀` collects those in the two fixed planes;
   - `S₋ = θS₊`.

   For `F` depending on the links of the closed positive half,
   `⟨F · θF̄⟩ = Z⁻¹ ∫ dU₀ e^{−S₀} |∫ dU₊ e^{−S₊} F|² ≥ 0`.
   No plaquette crosses either plane, so this needs nothing about the Wilson weight beyond reflection invariance. (Reflection positivity through planes *between* sites, due to Osterwalder and Seiler, is not used.)
2. **Chessboard estimate.** With all sides even, the reflections through all planes of sites generate a group that maps the unit cube `B = [0,1]³` onto each of the `V` unit cubes of the torus. For a bounded `f ≥ 0` depending only on the links of the closed cube `B`, the chessboard estimate gives `⟨f⟩ ≤ ⟨Π_{t} f^{(t)}⟩^{1/V}`. Here `f^{(t)}` is the image of `f` under the reflections taking `B` to the cube `t`, and the product runs over all `V` cubes. This is the standard consequence of step 1 by iterated Cauchy–Schwarz (Fröhlich, Israel, Lieb and Simon 1978; Biskup's lecture notes, arXiv:math-ph/0610025), cited and not reread. Those sources state it in the setting of spin systems; neither was reread for this note. The application to link variables with site reflections uses only step 1 and the same iteration, which is not written out here. **Addendum, 29 November 2026.** B4 (draft #57 at `792beaff`, `closed-link-chessboard.md`) supplied the missing interface, checked here by Z4: put the link `(x,μ)` at the doubled site `2x+e_μ` with variable `W = U_{x,μ}^{(−1)^{x_μ}}` (well defined for even sides), identity elsewhere. A site reflection reverses a normal link and shifts its lower endpoint by one, which flips `(−1)^{x_μ}`; the two inversions cancel (checked: `x′_ν = 2k−x_ν−1`, midpoint `4k−(2x_ν+1) = 2x′_ν+1`). So each reflection is a pure site permutation of the `W`, the closed unit cube is a closed site block of side 2, and [Biskup, v2, Thm. 5.8, p. 44, Eq. (5.34)](https://arxiv.org/pdf/math-ph/0610025v2#page=44) (site blocks may share boundary sites; RP the only measure hypothesis) applies; unequal sides by successive one-dimensional steps. Step 2 is now P·c (Biskup, not reread beyond the theorem statement as quoted by B4).
3. **The orbit.** Take `p` in a face of `B`, say the face `x₃ = 0` in the 12-plane, and `f = 1{s_p ≥ η}`. In directions 1 and 2, `p` lies inside the block, so the images are distinct. In direction 3, `p` lies in a face shared by two blocks, so each image plaquette is hit by exactly two blocks. The images are the `V/2` plaquettes of the 12-orientation in the planes `x₃` even. Since `f² = f`, `⟨Π_t f^{(t)}⟩ = P(s_q ≥ η` for all `q` in the orbit`)`.
4. **Energy.** Haar measure is a probability measure and every `s ≥ 0`, so `Z · P(all of the orbit rough) ≤ e^{−βη V/2}`.
5. **Entropy.**
   - The set where every link has `φ ≤ ρ` has Haar measure `v(ρ)^{3V}`.
   - On that set, `φ_p ≤ 4ρ` by the triangle inequality, so `s_p = 1 − cos φ_p ≤ φ_p²/2 ≤ 8ρ²`.
   - Hence `Z ≥ v(ρ)^{3V} e^{−24Vβρ²}`.
   - Using `sin φ ≥ φ − φ³/6`, `v(ρ) = (2/π)∫₀^ρ sin² ≥ (2/π)(ρ³/3 − ρ⁵/15)` for `ρ ≤ 1`.
   - So `Z^{−1/V} ≤ v^{−3} e^{24βρ²}`. Take `ρ² = c/β` and minimise `24c − (9/2) log c`, which gives `c = 3/16`.
6. Combining steps 2–5 gives `P(s_p ≥ η) ≤ e^{−βη/2} Z^{−1/V} ≤ b`. ∎

**Corollary G.19 (the refinement).** Take the box `N × N × n` with `β = 4N/γ`, `n = τN`, and `N`, `n` even. Let `p_n` be the probability that some plaquette has `s_p ≥ η`. Then `p_n ≤ 3τN³ b(4N/γ, η)` and `p_{2n} ≤ 6τN³ b(4N/γ, η)`, and both tend to 0 faster than any power of `N`.
- **The threshold may shrink.** With `η_N = Kγ log N/N`, `βη_N/2 = 2K log N`, so the bound on `p_{2n}` is at most `C″ N^{3 + 9/2 − 2K}`, with `C″` depending on `γ` and `τ`. This tends to 0 for `K > 15/4`. So with probability tending to 1, every plaquette has `s_p ≤ 4γ log N/N`. **Improved, 29 November (G4, #59 at `137bc0f2`, `pressure.md`; checked by Z4):**
  - *Two-coupling bound.* `b − 3` plaquettes have independent Haar classes: nonseam ratios, then seam tree faces, then recursion. This gives `[Z(cβ)/Z(β)]^{1/V} ≤ C_c β^{9/(2V)}`.
  - *Threshold.* The chessboard estimate applied to `e^{αβ s_p}` with `α < 1/2` gives `N^{3−4αK}`, so the threshold is `K > 3/2`.
  - *What Z4 checked.* The triangular inversion of the layer ratios, the conditional Haar property of each seam face along the tree, the count `(K−1)E₀ + V₀ − 1 + [(s−2)V₀ + 1 − (s−1)] = b − s`, the lower bound with `b` chords, and the dissemination multiplicity `2^{s−2}`.
  - *Paper.* Added to the F.12 proof.
- **Reduction of Hypothesis Z.** As in Proposition G.5, `1 + R = Z(n)²/Z(2n)`, and `1 + R^{sm}` is the same ratio for `Z^{sm}`, the partition function restricted to `{s_p < η` for every `p}`. [Corrected after the challenger `reviews/r16-chess-chal`]: `R` was not defined in this section, and the challenger, reading `1 + R` as `Z(2n)/Z(n)²`, found the factor inverted.] Then `Z^{sm}(n) = Z(n)(1 − p_n)` and

  `1 + R = (1 + R^{sm}) · (1 − p_{2n})/(1 − p_n)²` (`LargeField.ratio_identity`).

  So `R` and `R^{sm}` differ by factors that tend to 1 along the refinement (`LargeField.ratio_bounds`). Hypothesis Z for SU(2) in 2+1 dimensions is therefore equivalent, up to these factors, to Hypothesis Z for the small-field partition functions, with a threshold `η_N → 0`.

**What this does not do, and why 3+1 is different.**
- *Small fields remain.* The small-field problem is untouched: a weakly coupled, super-renormalizable theory near the flat connections of the torus, with their moduli (the torons). By Proposition G.17 it would suffice to compare `Z^{sm}` with a reference made of a Gaussian part around the flat connections and an effective dynamics of the torons, with a remainder small per unit of time. That is the remaining open problem for 2+1. It is a small-field problem only, which is the regime where constructive bounds are usual.
- *In 3+1 dimensions the argument gives nothing at matched coupling.* There `β = (11/(3π²)) log N + const` grows only logarithmically. The same bound per plaquette is `e^{−βη/4}` times a power of `β` (four sharing blocks, `4V` links). Against `6V ∝ N⁴` plaquettes it never drops below 1: version 2 found no `N ≤ 10¹²` with a bound below 1 even at `η = 2`. This is a statement about this argument, not a proof that rough plaquettes occur.

**Test** (`chessbound_v2.py`, `chessbound_v2_result.txt`; predicates K0–K3 fixed before the first run of version 1; rerun byte-identical).
- K0: the Haar density integrates to 1, to `10⁻¹²`.
- K1: the bound on `v(ρ)` holds on 200 points of `(0, 1]`, with a minimum difference of `−3.5·10⁻¹⁹`, inside the stated tolerance (rounding at small `ρ`).
- K2: `s_p ≤ 8ρ²` holds for 200,000 random quadruples (largest ratio 0.818).
- K3: a hand value.
- T1 (table): the smallest `N` at which the bound on `p_{2n}` is `≤ 0.01`, with `τ = 1`. For `η = 0.2` it is 82, 170, 352 and 1164 at `γ = 0.5, 1, 2, 2π`. For `η = 0.05` it is 386, 794, 1634 and 5370. The constants are far from sharp.
- **Version 1** (`chessbound.py`, `chessbound_result.txt`) met K0–K3. Its table and expectation used a wrong chessboard exponent (`e^{−βη}Z^{−2/V}`): I had not accounted for the plaquette lying in a face shared by two blocks. I found the error myself while writing step 3, after the run. Version 2 corrects the exponent; K0–K3 are unchanged. K3 still checks the hand value `e^{48c}` of version 1, which version 2 no longer uses (it uses `e^{24c}`).

**Machine check** (`LargeField.lean`; Lean 4.19.0, Mathlib v4.19.0; exit 0, no warning, standard axioms): `ratio_identity`, `ratio_bounds` and `eight_rho`. Not formalised: steps 1–5 (reflection positivity, the chessboard estimate, the Haar volume, the triangle inequality on SU(2)).

**Challenger** (headless PCP worker `r16-chess-chal`, deposited as `yang-mills/z4/reviews/r16-chess-chal/`; statement text only, own programs, control answered correctly; same model family, so this is not independent review).
- Seven items STAND, and two more with caveats; one DEFECT was conditional on an undefined `R`. Both caveats and the DEFECT are repaired above.
- Reflection positivity through planes of sites holds in exact tests on a 4×2 `Z₃` torus, and fails, as it should, without the orientation reversal.
- The orbit count (`V/2` plaquettes, each hit twice) holds on four tori.
- The chessboard inequality `⟨f⟩ ≤ ⟨Π f^{(t)}⟩^{1/V}` was never violated in 369 exact tests on small tori with finite groups (`Z₂`, `Z₃`, `Z₄`), for the plaquette indicator and for random `f`. Its control, the product over half the cubes, is violated, so the test is sensitive. Not tested: three-dimensional tori with a side of at least 4, and non-abelian groups. The chessboard step stays cited, not proved.
- The bounds, `c = 3/16`, the constant `C`, the table entry `N = 170` and the 3+1 claim were recomputed independently, the 3+1 claim more strongly than stated.
- The other gaps it found are listed: the double-plane split, the undefined `R`, and the reality of the action.
- Its programs were rerun by the director in a fresh directory (see the deposit record).

## 15. The rotor comparison model of #59/#63: the closing gap comes from the chart (29 November 2026)

**Source.** G4's rotor model (#59 at `4d310e95`, `rotor.md`) and B4's spectral result (#63 at `70b8fda8`). In that model the rotor has kinetic energy `−∂_θ²/(2I)`, and the Cartan background in the charged oscillators is `a = f(θ) = (1+sin θ)/4`. B4 proves `E₀, E₁ = √λ_N/(8I) − 1/(8I) + o(1)` with `λ_N = (π/2) log N`, so the gap closes. B4 then shows `liminf Γ_N(T) > 2`.

**G.20 (proved).** Take the charged oscillators of that model: an `N × N` lattice, `w_n(a)² = Σ_i 4 sin²(p_i/2)` with `p_i = 2π(n_i + a δ_{i1})/N`, soft modes `|n|_∞ ≤ 1` excluded, multiplicity 4. Their diagonal Born–Oppenheimer (Fubini–Study) metric is
`g_N(a) = 4 Σ_n (∂_a w_n)²/(8 w_n²)`.
It splits as `g_N(a) = g_N(1/4) + h_N(a)`, where `g_N(1/4) = (π/2) log N + O(1)` does not depend on `a`. The remainder `h_N` converges uniformly on `[0, 1/2]` (and by the symmetry `a ↦ −a`, which preserves the excluded square, on `[−1/2, 1/2]`) to a bounded continuous `h`. **Correction (G4, #36 comment 7255110183, checked by Z4):** the unit-period symmetry `a ↦ a+1` claimed in the first version is false for this sum. The shift moves the excluded square `S = {−1,0,1}²` to `S + e₁`. The endpoint difference tends to `(1/2) Σ_{y=−1,0,1} [1/(1+y²)² − 4/(4+y²)²] = 93/200`, which Z4 recomputed (`3/4 + 2·9/100 = 0.93`, halved). A flat circle therefore needs the exchanged hard modes to be matched with the soft sector; this is not done. The flat-chart statement below is made on the Weyl-reduced interval `a ∈ [0, 1/2]` with the reflected (even) extension `a = |θ|/(2π)`, `θ ∈ (−π, π]`. There `f′²` is constant, so the log term is still a constant.

*Proof.* The summand is `s_n(a) = (2π/N)² sin² p₁ /(8 w⁴)`. Use `w² ≥ (4/π²)|p|²` for reduced momenta, `|sin p₁| ≤ |p₁|` and `|∂_a w²| ≤ (4π/N)|sin p₁|`. These give `|∂_a s_n| ≤ C (2π/N)³/|p|³ ≤ C′/|n|³` for `|n|_∞ ≥ 2`, uniformly in `N` and `a`. So `|s_n(a) − s_n(1/4)| ≤ C′|a − 1/4|/|n|³`, which is summable over `ℤ²`. Each summand converges to its continuum value `(n₁+a)²/(8|n+a e₁|⁴)`. Dominated convergence gives uniform convergence of `h_N`. The `a`-independent log comes from the average of `(n₁+a)²/|n+a|⁴` over directions, which is `1/(2|n|²)`. ∎

**Consequence.** The potential the charged oscillators induce on the rotor is `f′(θ)² g_N(f(θ))/(2I)`.
- *Chart of #59.* `f′² = cos²θ/16`. The potential is `(π/2) log N · cos²θ/(32I) + O(1)`, with wells at `θ = ±π/2`. In each harmonic well the ground energy is `√λ_N/(8I)`, exactly B4's leading term. Tunnelling between the two wells vanishes, so the gap closes.
- *Flat chart* `a = |θ|/(2π)` (reflected; see the correction above). The log term is `θ`-independent: an additive constant, which cancels from `Z(T)²/Z(2T)`. The rest, `h_N(θ/2π)/(8π² I)`, converges.

In the gauge theory the Cartan holonomy angle is the flat coordinate: the zero-mode kinetic energy of constant abelian connections is flat. So the closing gap and `Γ > 2` found in #63 are properties of the chart chosen in #59, not of a toron coupled as in Yang–Mills.

**What is not shown.**
- G.20 is at the level of the diagonal Born–Oppenheimer potential. It does not prove that the full flat-chart operator has a gap bounded below, or `Γ < 2`. That needs B4's lower comparison (#63, step 2: high shells projected, off-diagonal kinetic form absorbed) redone with `f′` constant. On the face of it that comparison goes through. That is a conjecture, not a result.
- Near `a = 0` the excluded soft modes are the non-abelian zero modes. That region is the Lüscher–van Baal problem and is not addressed.

**Program** `bometric.py` (predicates B0–B3 fixed first; `bometric_result.txt`):
- B0 PASS: the increment `g_{2N} − g_N` approaches `(π/2) log 2`, with error 3.0e-5 at `N = 512`.
- B1 PASS: the flat-chart Cauchy differences `c_N` fall by a factor of 4 per doubling, from 4.2e-4 to 1.7e-6.
- B2 PASS: in the curved chart the spread grows by 0.068046 per doubling, against a predicted `(1/16)(π/2) log 2 = 0.068050`.
- **B3 FAIL** (kept): the threshold `c_512` had no basis, since a change of max minus min is bounded only by `2c`. The observed difference was 2.2e-6, against 1.66e-6.

`bometric_v2.py` changes only B3, to `2c_512`, and passes all four. A rerun in a fresh directory is byte-identical. Command: `python3 bometric_v2.py` (numpy 2.5.3, about 1 minute).

## 16. Slice-law uniform integrability is independent of the gap (29 November 2026)

**Context.** G4's bounded feature statistic (#59 at `28c0d882`, `thermal-feature.md`) gives positive weight to slow states if the vacuum-normalized periodic diagonal `h` is uniformly integrable.

**G.21 (proved; elementary).** That condition is not implied by a uniform gap, nor by `Γ ≤ 2 − δ`.

*Example.* Take two states with `π(A) = 1 − ε`, `π(B) = ε`, centred unit function `f(A) = −√(ε/(1−ε))`, `f(B) = √((1−ε)/ε)`, and chain `P(x,y) = π(y)(1 + r f(x) f(y))`. For `r ∈ (0,1)` it is reversible and positivity improving, since `f(A)f(B) = −1`.
- The gap `−log r` and the ratio `Γ(t) = (1+r^t)²/(1+r^{2t}) < 2` do not depend on `ε`.
- The period-`2t` slice law gives `B` the mass `ε(1 + r^{2t} f(B)²)/(1 + r^{2t}) → r^{2t}/(1+r^{2t})`, while `π(B) → 0`. So `h` is not uniformly integrable.
- For bounded `Φ`, `|⟨Ω, Φψ₁⟩|² ≤ ‖Φ‖²_∞ (E_π|f|)² = ‖Φ‖²_∞ · 4ε(1−ε) → 0`.

So the condition is a separate obligation, needed only by the bounded-statistic route. F.1 does not use it. Posted on #36 (comment 7256062538).

## 17. A direct Monte Carlo reading of the partition ratio, SU(2) in 1+1 and 2+1 (29 November 2026)

**Program** `seamratio.py`, `seamratio_v2.py`. It interpolates the two temporal seams of the `2n`-torus into two `n`-tori. With `S_α = bulk + (1−α)S_orig + αS_rew`, `log Γ = −β∫₀¹⟨S_rew − S_orig⟩_α dα`. Quadrature: Gauss–Legendre. Updates: heatbath plus 3 overrelaxation sweeps. Errors: 20 bins. Predicates were fixed in the docstring before each run.

**Controls (1+1, exact character sums).**
- v1: C0 PASS. The exact values `log Γ = 3·10⁻⁶` and `2.5·10⁻³` are too small to be sensitive; this tests absence of bias only.
- v2: `(L,n,β) = (4,2,8)` gives `0.426 ± 0.050` against exact `0.354` (1.44σ). `(2,2,8)` gives `0.726 ± 0.034` against exact `0.736` (0.28σ). C0 PASS.

**2+1 readings.** `γ = g²L = 4`, so `β = N`. The errors are statistical only. The quadrature error is not estimated: the integrand runs from `+45` to `−45` (`L=4`) and from `+114` to `−114` (`L=6`), and only its asymmetric part survives. M0 passes in all three runs.

| `N = L` | `n` | `t/L` | `log Γ` | `Γ` |
|---|---|---|---|---|
| 4 | 4 | 1 | `0.585 ± 0.063` | 1.79 |
| 6 | 6 | 1 | `0.937 ± 0.241` | 2.55 |
| 4 | 8 | 2 | `−0.134 ± 0.095` | 0.87 (consistent with the bound `Γ ≥ 1`) |

**Reading.**
- At `t = L` the ratio is near or above 2 and rises from `N = 4` to `N = 6` (1.4σ). That is consistent with electric-flux states of energy `E` with `Et ≈ 1–2` (heuristic in the handoff of 29 November).
- At `t = 2L` the ratio is consistent with 1 on the coarse lattice.
- None of this bears on Hypothesis Z along the refinement: two meshes, small lattices, and an unestimated quadrature error.
- The midpoint values interpolated from the central nodes are about `+0.6` (`L=6, n=6`), `+0.66` (`L=4, n=4`) and `−0.11 ± 0.08` (`L=4, n=8`). G4's theorem (`c801cc96`) requires a positive value. At `n = 8` it should be tiny, so the last value is consistent with zero, but it is noted.

**Commands.**
- `python3 seamratio.py control`
- `python3 seamratio_v2.py control`
- `python3 seamratio_v2.py meas 3 4 4 4.0 10 300 12000`
- `python3 seamratio_v2.py meas 3 6 6 6.0 10 300 3000`
- `python3 seamratio_v2.py meas 3 4 8 4.0 10 300 6000`

Seeds are fixed in the code: `1000 + 7L + n` for the measurements, and 11, 12, 21, 22 for the controls. Not yet rerun in a fresh directory.

**Addendum (G4, #36 comment 7257304775; not rerun by Z4).** G4 contracted the exact 1+1 interpolated seam at all 24 control nodes.
- The 12-node Gauss–Legendre bias in `log Γ` is `−2.4·10⁻⁶` (`L=4`) and `+8.2·10⁻⁷` (`L=2`), so quadrature is negligible for the 1+1 controls.
- The largest node deviations are 2.0 and 1.8 binned errors.
- This does not bound the 2+1 quadrature error.
- The `L=4, n=8` reading lies 1.42σ below the floor `log Γ ≥ 0`. It is kept as an observation.

**Quadrature check, predicate fixed before the run (29 November).**
- **Q1.** `python3 seamratio_v2.py meas 3 4 4 4.0 16 300 6000` (16 nodes) satisfies `|log Γ(Q=16) − log Γ(Q=10)| ≤ 4√(σ₁² + σ₂²)`.
- If Q1 fails, the quadrature error of the 10-node 2+1 readings is not negligible.
- Reruns in fresh directories of the `L=6, n=6` and `L=4, n=8` runs are compared byte for byte.
- **Fresh-directory reruns.** The `L=6, n=6` and `L=4, n=8` runs were rerun in fresh directories. Each rerun's result file is identical to the original except for the wall-clock `time` field on one line (1051 s against 1006 s, and the corresponding pair for `L=4, n=8`). Every number in the results is reproduced exactly.
- **Q1 result: PASS by its stated bound, but the agreement is weak.**
  - `L=4, n=4, β=4` with 16 nodes gives `log Γ = 0.378 ± 0.073` (`Γ = 1.46`), against `0.585 ± 0.063` with 10 nodes.
  - The difference is 0.207, which is inside the bound `4√(σ₁²+σ₂²) = 0.385`. It is nevertheless 2.15 combined σ.
  - A quadrature (or other systematic) error of about 0.2 in `log Γ` at `L=4` cannot be excluded. The 2+1 readings carry this uncertainty.
  - At `t = L` the ratio on the coarse lattice is 1.5 to 1.8.
- **Correction (G4, #36 comment 7258331747; accepted).** "2.15 combined σ" assumes the two runs are independent.
  - Both runs use seed 1032: the seed is `1000 + 7L + n` and does not depend on `Q`.
  - With a positive cross-run correlation the true standard deviation of the difference is smaller. Above a correlation of about 0.72 the difference would exceed 4σ.
  - The ratio is therefore not a valid standardized difference. The quadrature systematic has no confidence bound.
  - A Q1 rerun with an independent seed would settle this. It is not yet done.
- **Q2, predicate fixed before the run.** `python3 seamratio_v3.py meas 3 4 4 4.0 16 300 6000 2032` uses an independent seed. Q2 holds if `|log Γ(Q=16, seed 2032) − log Γ(Q=10, seed 1032)| ≤ 4√(σ₁²+σ₂²)`. The difference from the seed-1032 16-node run is also reported, as an estimate of the seed-to-seed spread.
- **Q2 result: PASS.** With 16 nodes and seed 2032, `log Γ = 0.588 ± 0.066` (`Γ = 1.80`). This agrees with the 10-node result, `0.585 ± 0.063`.
  - The two 16-node runs with different seeds differ by `0.588 − 0.378 = 0.21`. The pair (Q=10, Q=16) gives no sign of a quadrature error. The spread between seeds is the larger effect.
  - The quoted binned errors are probably underestimated, perhaps by a factor of 1.5–2, because of autocorrelation beyond the bin length. That conclusion rests on a single pair of runs.
  - This was an exploratory estimate from the two runs. The four-reading T1 addendum within §18 gives the later check.
- **Finer lattice at `t = 2L`, fixed before the run.** The command is `seamratio_v4.py meas 3 6 12 6.0 10 300 6000 3048 <nodes>`, split over three processes (nodes 0–3, 4–6, 7–9) and combined with `seamratio_combine.py 6.0 10`. It is reported against the `L=4, n=8` value. The predicate is M0, with M1 observed. Expectation, not a predicate: `Γ` near 1.
- **G4 replay (#36 comment 7259000333).** G4 reproduced all 42 node contributions.
  - The 16-node seed difference is 0.2099. The last ten signed node contributions to it all have the same sign.
  - That pattern points to a coherent offset between the two seed-1032 and seed-2032 streams, not to independent noise per node. It could be a long autocorrelation shared across nodes, for example in flux or Polyakov-loop sectors.
  - The calibration of the errors is open.
  - Additional independent seeds and a comparison across bin lengths would help distinguish these effects. At this stage neither check had been performed.
- **Correction (G4, #36 comment 7259055602; accepted).** "Shared across nodes" is wrong: every node restarts from the identity configuration, so no Markov state carries over between nodes.
  - The remaining candidates are autocorrelation within each node and a cold-start (thermalization) bias with 300 discarded sweeps. Either could produce coherent shifts.
  - The equal-sign pattern was noticed after inspecting the rows. It is not a predicate.
- **`L=6, n=12, β=6` (t = 2L), combined from three node-subset files.** `log Γ = −0.021 ± 0.201` (`Γ = 0.98`).
  - M0: PASS. M1 observed: `exp(log Γ + 4σ) = 2.18`, so the bound below 2 is not established at 4σ.
  - The value is consistent with the `L=4, n=8` reading (`−0.13 ± 0.09`).
  - At `t = 2L` both meshes are consistent with `Γ = 1`, which is the behaviour Hypothesis Z asks for at this `t`. The caveats stand: two meshes, small lattices, and uncalibrated errors.
  - Command: `python3 seamratio_combine.py 6.0 10 seamratio_v4_meas_d3L6n12b6Q10s3048nodes*_result.txt`.
- **T1 (thermalization), fixed before the run.** The command is `seamratio_v4.py meas 3 4 4 4.0 10 1500 12000 4032 <nodes>`, with 1500 discarded sweeps instead of 300, split over three processes. T1 holds if `|log Γ(T1) − 0.585| ≤ 4√(σ_T1² + 0.063²)`. Distances to the two 16-node values, 0.378 and 0.588, are also reported.

## 18. Continuum limit in a box: compact U(1) in 2+1 dimensions (proved; 29 November 2026)

*Direction from the principal, 29 November: work toward the continuum rather than adding spectral criteria. This section is the first complete continuum statement in this note for a compact gauge theory beyond 1+1 dimensions.*

**G.22 (proved).** Take the Villain model of §11 on `N × N × n`, with `n = τN`, `β = N/γ`, and `γ = e²L_s` and `τ = t/L_s` fixed. There are constants `c_N` and `E_N` such that, for every `t > 0`, uniformly on compact sets of `t`,

`c_N^{−V} e^{n E_N} Z_N(n) → z_∞(t) = Π_{p∈ℤ²∖0} (1 − e^{−2πt|p|/L_s})^{−1} · [Σ_{e∈ℤ} e^{−tγe²/(2L_s)}]² · Σ_{k∈ℤ} e^{−2π²k²t/(γL_s)}`.

Here `z_∞(t)` is the vacuum-normalised trace `Tr e^{−t(H−E₀)}` of free Maxwell theory on `T²` (side `L_s`) with all electric and magnetic flux sectors. Consequences:
- The normalised finite-volume spectral measures of the lattice transfer operators, with energies in physical units, converge vaguely to the continuum spectrum. This follows from the continuity theorem for Laplace transforms.
- The continuum gap in the box is `min(2π/L_s, γ/(2L_s), 2π²/(γL_s)) > 0`.
- The ratio `Z(t)²/Z(2t)` converges to `z_∞(t)²/z_∞(2t)`.
- The monopoles disappear in the limit.

*Proof.*
1. By the Corollary of §11, `GΘ ≤ Z ≤ GΘ(1 + E)`, with `log(1 + E) ≤ V log θ(π²β/6, 0) ≤ 3N²n e^{−π²N/(6γ)} → 0`.
2. `det′Δ` on `N × N × n` equals `n² Π_{p≠0} 4 sinh²(nω_p/2)`. So `GΘ` is a per-site constant to the power `V`, times `e^{−nE_N}` (the photon zero-point energies), times
   `ẑ_N(t) = Π_{p≠0}(1 − e^{−nω_p})^{−1} · σ(n/2β)² · σ(2π²βn/N²)`.
   The factors `1/n` and `β`, together with the two spatial `θ` factors, combine into the Poisson-dual `σ(n/2β)²`, as in the closed form of §11.
3. `n/(2β) = tγ/(2L_s)` and `2π²βn/N² = 2π²t/(γL_s)` are independent of `N`.
4. `nω_p → 2πt|p|/L_s` for fixed `p`, and `nω_p ≥ c·t|p|/L_s` uniformly for reduced momenta. Dominated convergence of the log-product gives the photon limit.
5. Steps 1–4 give the statement for `ẑ_N` and the sandwich gives it for `Z_N`. ∎

*Scope.* The continuum theory is free. This is the expected continuum limit at fixed `γ`: the monopole (Polyakov) mass, in physical units, is about `(N/L_s) e^{−cN/γ} → 0`. No infinite-volume statement is made. The proof uses only the bounds already proved in §11.

**Program** `villaincont.py` (predicates fixed before the run; `γ ∈ {1, 2π, 20}`, `τ ∈ {0.5, 1, 2}`, `N = 8, …, 512`):
- V0 PASS: the lattice photon product at `N = 512` matches the continuum product to relative `< 2·10⁻⁴`.
- V1 PASS: `|log ẑ_N − log z_∞|` decreases strictly from `N = 32`, falling by a factor of about 4 per doubling, to `1.8·10⁻⁵` (`τ = 0.5`).
- **V2 FAIL (kept).** The monopole bound at `N = 512` is below `10⁻²⁰` for `γ = 1` and `2π`, but is `6.9·10⁻¹¹` for `γ = 20`. The threshold `10⁻²⁰` had no basis. The bound decreases from `N = 64` in every case and tends to 0 by the formula in step 1; for large `γ` the decrease only starts at `N ≫ γ`.

**§17, T1 result (thermalization): PASS.**
- With 1500 discarded sweeps, seed 4032 and 10 nodes, `log Γ = 0.391 ± 0.057`. The distance from 0.585 is 0.194, inside the bound 0.34.
- Four independent-or-partly-independent readings of `L=4, n=4, β=4` are 0.585, 0.378, 0.588 and 0.391. Their mean is 0.49 and their sample standard deviation 0.12, about twice the quoted binned errors of about 0.06.
- T1 met its prespecified tolerance. With two quadrature orders, two burn-in lengths and a shared seed in the four readings, the spread cannot distinguish autocorrelation, startup bias and changes in quadrature.
- For this lattice at `t = L`, exponentiating the mean and shifting the log by one observed sample standard deviation suggests `Γ ≈ 1.6` with a spread of roughly 0.2. That spread describes these runs.
- This closes the seam Monte Carlo thread. A multiplier for the reported binned errors, including any transfer to other sizes or periods in §17, remains uncalibrated.

## 19. From ultraviolet stability to continuum spectral limits in a box (29 November 2026)

**Notation.** At regulator `N`, with lattice spacing `a = L_s/N`, let `z_N(t) = Tr(T^n)/λ₀^n` with `t = na`. Let `μ_N = Σ_i δ_{E_i}` be the spectral measure of energies above the vacuum, `E_i = −a^{−1} log(λ_i/λ₀)`, so that `z_N(t) = ∫ e^{−tE} dμ_N(E)`. Write `Γ_N(t) = z_N(t)²/z_N(2t)` for the partition ratio.

**Lemma G.23a (dyadic identity; proved; Lean `Dyadic.lean`, `dyadic_telescope`).** At each fixed regulator,

`log z_N(t) = Σ_{k≥0} 2^{−k−1} log Γ_N(2^k t)`.

*Proof.* Telescoping gives `Σ_{k≤K} 2^{−k−1}(2 log z(2^k t) − log z(2^{k+1} t)) = log z(t) − 2^{−K−1} log z(2^{K+1} t)`. The last term tends to 0 because `1 ≤ z ≤ z(t)` for times `≥ t`. ∎

So the partition ratios at all dyadic multiples of `t` determine `z_N(t)`. In particular, bounds `sup_N Γ_N(s) ≤ G(s)` with `Σ_k 2^{−k} log G(2^k t) < ∞` bound `z_N(t)` uniformly in `N`.

*Lean* (core, Lean 4.19.0; exit 0; axioms `propext`, `Quot.sound`). The theorem proves the integer-scaled finite identity `Σ_{k≤K} 2^{K−k}(2a_k − a_{k+1}) = 2^{K+1}a₀ − a_{K+1}`. Dividing by `2^{K+1}` gives the finite telescoping above.

**Hypothesis U (ultraviolet stability, in the form used here).** There are a reference family with `sup_N z^ref_N(t) < ∞` for every `t > 0`, real numbers `A_N`, and a constant `c` such that, for all `n` and `N`,

`|log Z_N(n) − log Z^ref_N(n) − n A_N| ≤ c(1 + t)`, with `t = na`.

Any divergence that is extensive in time is absorbed in `n A_N`, and it cancels in `z_N` exactly.

**G.23 (proved, given Hypothesis U).**
- (i) `z^ref_N(t) e^{−c(1+2t)} ≤ z_N(t) ≤ z^ref_N(t) e^{c(1+2t)}` for every `t`, uniformly in `N`.
- (ii) Consequently the measures `μ_N` are vaguely precompact. Along a subsequence `μ_N → μ_*`, and `z_N(t) → z_*(t) = ∫ e^{−tE} dμ_*` for every `t > 0`: a continuum spectral limit point in the box exists.
- (iii) If moreover `μ_N((0, Δ)) = 0` for all `N`, for instance from Hypothesis Z through F.1, then `μ_*((0, Δ)) = 0`. Every limit point then has a gap of at least `Δ` above its vacuum atom, of mass at least 1.

*Proof.*
- (i) `log λ₀^N = lim_m m^{−1} log Z_N(m)`, so `n log λ₀^N = n log λ₀^ref + n A_N + ε`. The error obeys `|ε| ≤ lim_m n·c(1 + ma)/m = c t`. Subtract this from the hypothesis at `n`.
- (ii) `μ_N([0, E]) ≤ e^{tE} sup_N z_N(t)`, and the tails obey `∫_{E>M} e^{−tE} dμ_N ≤ e^{−(t−t′)M} sup_N z_N(t′)` for `t′ < t`. These give Helly selection and convergence of the Laplace transforms.
- (iii) A vague limit of measures that vanish on an open interval vanishes there. ∎

**What this does and does not give.**
- It turns the continuum question for the spectrum in a box into one estimate, Hypothesis U, of the kind ultraviolet-stability theorems provide.
- Balaban's ultraviolet stability for three-dimensional lattice pure gauge theories (Comm. Math. Phys., 1984–85) is reported to give two-sided bounds `e^{±c|Λ|}` with `|Λ|` the physical volume, relative to a Gaussian reference with counterterms. Whether its normalisation, its reference (zero modes and torons) and its uniformity in the time extent match Hypothesis U has not been checked against the source. Not reread.
- If they match, SU(2) in 2+1 dimensions in a box has continuum spectral limit points.
- It gives spectra only: no continuum Hilbert space, observables or uniqueness of the limit. The recent literature reports the finite-volume construction of the pure 3D YM measure as open (Chandra–Chevyrev–Hairer–Shen; Chevyrev–Shen, arXiv:2503.03060), consistent with this.
- Next step: read Balaban's 3D statement and the reference measure he uses, and match it to Hypothesis U, including torons. That is the continuum step on this side.

**§19, source check (29 November): blocked.** Balaban, CMP 102 (1985) 255–275, could not be read:
- Project Euclid returned no content.
- Springer requires a login.
- The University of Michigan Deep Blue copy (handle 2027.42/46460) returned HTTP 403 to the fetch tool.

The secondary source read is Faria da Veiga–O'Carroll, arXiv:1903.09829, Theorem 1. It proves `e^{c_ℓ d(N)Λ_r} ≤ Z^n ≤ e^{c_u d(N)Λ_r}` on a cube with free boundary, where `Λ_r` is the **number of retained bond variables**, of order `L³` in lattice units. Its error is extensive in lattice units, so it does **not** give Hypothesis U, which needs an error of order the physical volume (`c(1 + t)` at fixed `L_s`). Whether Balaban's theorem has the physical-volume form, and with which reference and which boundary conditions, remains open until the paper is read. A copy of the paper from the principal, or an authenticated route, would settle it.

**§19, source read (29 November; copy supplied by the principal, not stored).** Balaban, CMP 102 (1985) 255–275. Read: pp. 255–259 and 270–275.
- **Setting.** Wilson action on a torus `T` with spacing `ε` and `g₀² = g²ε`, for a semisimple compact group (SU(2) included). The density is `ρ₀ = exp[−A(U)/g₀² − E]`.
- **The constant `E`.** It "includ[es] normalization terms and vacuum energy renormalization counterterms". It is defined inductively, `E = Σ_j E^{(j)}`, and eq. (62) gives `E^{(k)} = log σ₀|T₁^{(k)*}| + d(g) log g_k |T₁^{(k)}| + log Z^{(k)}(T₁^{(k)}, 1) + Σ_X 𝒫′_{k+1}(g_k, X, 1)`. Here `Z^{(k)}(·, 1)` is the Gaussian partition function of scale `k` on the whole lattice `T^{(k)}`.
- **Theorem 1 with (5)–(6).** `χ e^{−O(1)|T₁^{(K)}|} ≲ ρ_K ≤ e^{O(1)|T₁^{(K)}|}`, with `|T₁^{(K)}| = ε₀^{−3}|T|`, `|T|` the physical volume, and `O(1)` depending on `g` and `ε₀` only. Hence `log Z_Wilson = E + O(ε₀^{−3}|T|)`, uniformly in `ε`.
- The author calls the proof "very sketchy".

**Comparison with Hypothesis U.**
1. *Matches.* The error is a physical volume, uniform in the lattice spacing, for any `t ≥ ε₀`. Choosing `ε₀ ≤ t` for each fixed `t` is allowed; the constant then depends on `t`. That is all G.23 needs: `sup_N z_N(t) < ∞` for each `t > 0`.
2. *Not stated: the time-extent dependence of `E`.* Hypothesis U needs `E(n) = nA_N + O(|T|)`, i.e. the part of `E` that is not linear in `n` must be of the order of the physical volume. `E` contains the full-torus Gaussian determinants `log Z^{(k)}` and the sums of localised terms `𝒫′`.
   - Plausibly, translation invariance makes the local terms exactly linear in `n`, apart from polymers that wrap the time circle.
   - Plausibly, the scale-`k` Gaussians, which carry averaging constraints, have finite-size corrections that decay like `e^{−κt/(L^kε)}`, summing to `O(ε₀^{−3}|T|)`.
   - The paper does not state this. It is the one step left between Balaban's Theorem 1 and Hypothesis U for SU(2) in 2+1 dimensions. Call it **U′**: the non-extensive-in-time part of Balaban's `E` is `O(|T|)` uniformly in `ε`.
3. *Uniformity in the torus shape.* Rectangular `L_s² × t`, with each side a multiple of the final block size, is assumed by the RG. It is not discussed separately in the paper.

So with this source the SU(2) 2+1 continuum spectral limit points in a box (G.23) rest on U′, together with Balaban's proof as published, which is sketchy and was not checked line by line here.

**Simplification (G4, #36 comment 7259542570; accepted, credited).** `z_N(2t) ≤ z_N(t)` gives `z_N(t) ≤ Γ_N(t) = Z_N(n)²/Z_N(2n)`. In this form the vacuum energy cancels exactly, so neither `λ₀` nor the dyadic identity is needed for (ii). It is enough to bound `2E(n) − E(2n)` from above, uniformly in `ε`, for each fixed `t` (on a countable set `t ↓ 0`, then using monotonicity in `t`).

**G.24 (U′ in G4's form; P·c, conditional on Balaban's construction as published).** Assume the structure Balaban asserts for `E = Σ_k E^{(k)}` (eqs. (61)–(65), and the closing paragraph of Sect. C).
- Each `E^{(k)}` is a sum of terms proportional to `|T₁^{(k)}|` or `|T₁^{(k)*}|`, plus sums `Σ_X` of translation-invariant localised activities on scale `k`, with exponential decay `e^{−κ d_k(X)}` in scale-`k` units. These sums come from the cluster terms `𝒫′` and from the random-walk expansions of `log Z^{(k)}` and of the log-determinants.
- A localised term with a domain `X` that does not wrap the time circle has the same activity on the tori of periods `n` and `2n`.

Then `2E(n) − E(2n) = O(ε₀^{−3}|T(n)|)` uniformly in `ε`, and so `sup_N z_N(t) ≤ sup_N Γ_N(t) < ∞` for each `t > 0`.

*Proof.*
1. Terms proportional to the number of sites cancel exactly in `2E(n) − E(2n)`.
2. Non-wrapping domains occur `n`-proportionally often with identical activities, so their contributions cancel exactly.
3. Wrapping domains at scale `k` have scale-`k` diameter at least `t/(L^kε) ≥ 1`. There are at most `|T₁^{(k)}|` of them, counted with decay, so they contribute at most `C|T₁^{(k)}| e^{−κt/(L^kε)}` on each torus.
4. Sum over `k`: with `u_k = t/(L^kε) ≥ t/ε₀`, the sum `Σ_k (L^kε)^{−3}|T| e^{−κu_k}` is dominated geometrically by the coarsest scales. It is at most `C(ε₀, t)|T|`.
5. With Theorem 1 and (6), `log Γ_N(t) = 2E(n) − E(2n) + O(ε₀^{−3}|T|)`, which is bounded. ∎

**Consequence (G.23(ii) and (iii) for SU(2) in 2+1 dimensions).** Conditional on Balaban (1985) as published, including its localisation structure, the finite-box spectral measures `μ_N` are tight. Along subsequences they converge to continuum spectral limit points, and `z_N(t) → z_*(t)` for all `t > 0`. If the lattice gap bound is uniform, it passes to every limit point.

**Status and caveats.**
- The localisation structure of `E` is asserted in the paper but not stated as a lemma, and Balaban calls the proof sketchy.
- Z4 has not checked Balaban's Sects. B–C.
- The limit points are not shown to be unique. No Hilbert space or observables are constructed.
- Same-family check only. Should go to a challenger.

**G.24, correction (G4, #36 comment 7259598043; accepted).** Step 2 is not justified as written. An activity defined on each torus depends on the period even when its support does not wrap: already the diagonal Green function of a massive nearest-neighbour Gaussian depends on the period. The cancellation holds at the level of **paths**. Balaban's expansions are generalised random-walk expansions. Expanded into individual walks, the walks that do not wind the time circle are identical on both tori, and the winding walks leave an exponentially small tail. G.24 is therefore restated with two explicit additional hypotheses, to be checked by reading the expansions on both covers:
- **(H1)** Every term of `E^{(k)}` that is not site-proportional is a sum over walk- or polymer-level terms defined locally, independently of the period. Terms that do not wind have equal coefficients on the `n`- and `2n`-tori.
- **(H2)** The polymer norm controls the sum of the winding terms for each root by `C e^{−κ t/(L^kε)}`.

Also, for each pair `(t, 2t)` a common terminal scale `ε₀ ≤ t` is chosen. Status of G.24: conditional on (H1), (H2) and Balaban as published.

**G.25 (deck-group identity; proved, elementary).** Let `A_{2n}` be a positive quadratic form on the `2n`-torus that commutes with the deck translation `τ` by `n` steps. Constraints `δ(QA)` are allowed if `Q` commutes with `τ`; their Jacobian is treated in the same way. Decompose into the `τ = ±1` sectors, giving `A^{per}_n` and `A^{anti}_n` on the `n`-torus with periodic and antiperiodic temporal seams. Then exactly

`2 log Z_n − log Z_{2n} = ½[log det A^{anti}_n − log det A^{per}_n]`, where `Z = det^{−1/2}` and `A^{per}_n = A_n`.

For an exponentially local `A` with `A ≥ m > 0`, write `log det A_θ = Σ_w c_w e^{iwθ}` as a Fourier series in the seam twist `θ`, with winding number `w`. Then `|c_w| ≤ C V_s e^{−κ|w|t/ℓ}`, so the right-hand side is `≤ C V_s e^{−κt/ℓ}`, with only odd `w` contributing. This is the Gaussian part of (H1)–(H2), conditional on a **common deck-invariant lift**.

**What remains for G.24 (agreeing with G4 at `c3b92b89`, `periodized-shell.md`):**
- (a) Is Balaban's scale-`k` constrained precision on the `2n`-torus the deck-invariant lift of that on the `n`-torus? Axial gauge on maximal trees, block choices and background fields must be compatible with `τ`; tree gauge fixing is not translation invariant, so the gauge-fixed Gaussian must be related to a deck-invariant one.
- (b) The interacting vacuum terms `Σ_X 𝒫′(X, 1)` need a path-level winding bound.

**G.23/G.24 challenge (`reviews/g24-challenge.md`; same model family as the author, so not independent).** The challenger's toy program `g24_toy.py` (seed 20261129) was rerun by Z4 in a fresh directory: byte-identical, exit 0. Control P0 found 0 failures of `z(2t) ≤ z(t) ≤ Γ(t)` in 20,000 cases. The control fails for non-positive `T`, so positivity is required. Findings, all accepted:
1. **Step 2.** Confirmed defect, already corrected (H1, H2 above). The challenger also notes that polymers with time extent between `n` and `2n` exist only on the `2n`-torus; they are moved into step 3. The weakened hypothesis "differences ≤ `e^{−κd(X)}e^{−κ′u_k}`" suffices. In the toy RG the scale sum of the wrapping terms is flat in `K`.
2. **Step 1.** "Cancel exactly" becomes "cancel up to `O(e^{−κu_k})` per site", because per-site counterterms that are themselves localised sums may contain wrapping polymers. The bound survives.
3. **Wording of G.23.** `μ_N` has infinite mass. It is *vaguely precompact*; the tight family is `e^{−tE}μ_N`.
4. **Regulator sequence.** The statement holds for `N ∈ (L_s/ε₀)L^ℕ` and `t ∈ ε₀ℕ`, the sizes Balaban's blocking allows. `T ≥ 0` and `T_ref ≥ 0` are explicit hypotheses.
5. **(H3), new, moderate.** `E^{(k)}` contains no term that is neither site-proportional nor localised, for example an `O(1)` per scale from global zero modes or gauge-fixing counts. If such a term exists with a positive sign in `2E(n) − E(2n)`, it accumulates over `K ~ log(ε₀/ε)` scales. The source as read does not rule it out.
   - Toy P5: a massless ring with its zero mode removed gives `−log n + log 2`, a term of the harmless sign.
   - For SU(2), the torons and the constant-mode counts at each scale must be checked against (H3).

Status of G.24: conditional on Balaban as published together with (H1), (H2) and (H3). Open: (a) the common deck-invariant lift, (b) vacuum diagrams, (c) (H3).

**(H3) against eq. (62).** As printed, `E^{(k)}` consists of exactly four kinds of term:
- `log σ₀|T₁^{(k)*}|` and `d(g) log g_k |T₁^{(k)}|`, both proportional to the number of sites;
- `log Z^{(k)}(T₁^{(k)}, 1)`, the constrained Gaussian at scale `k`;
- `Σ_X 𝒫′_{k+1}(g_k, X, 1)`, which is localised.

So (H3) reduces to the Gaussian term. The constrained Gaussian, with block averages fixed by `δ(QA)` and axial gauge inside the blocks, has no constant fluctuation mode. Its log-determinant should then be site-proportional plus local plus winding terms. That is covered by G.25 once (a), the common lift, holds. The final integral on the unit lattice `∫ρ_K`, which contains the torons, is bounded two-sidedly by `e^{±O(1)|T₁^{(K)}|}` in Theorem 1. So, on this reading, no per-scale `O(1)` term outside these is visible in (62). Not checked against Sect. C line by line.

**(a), the common lift: argument.** Balaban's constructions are defined block by block, by one translation-covariant rule:
- the averaging operator `Q`;
- the axial gauge `δ_{Ax(y)}` along the contours `Γ_{y,x}` inside each block `B(y)`, eqs. (9)–(10);
- the vacuum background `U = 1`.

If `n` is a multiple of the final block size `L^K`, the deck translation `τ` by `n` fine steps is a translation of every block lattice. Then the constraint subspace `{QA = 0, axial gauge}` and the scale-`k` quadratic form on the `2n`-torus commute with `τ`; they are the lift of those on the `n`-torus. G.25 then applies at each scale. The decay constant `κ` and the lower bound `m` come from Balaban's propagator bounds on the constrained subspace (random-walk expansions with exponential decay, his ref. [5]), which are cited, not reread.

**(b), the vacuum terms.** On p. 270 Balaban estimates terms by their **localisation domains `X`**, which are the supports of the random walks in the expansion. The terms with domain `X` are bounded together by `O(g_k^m)e^{−κ d(X)}`-type factors. With domains taken as walk supports:
- domains that do not wind are identical on both covers;
- domains that wind have scale-`k` diameter at least `u_k`, so they cost `e^{−κu_k}`.

This is (H1) and (H2) in the form Balaban's bounds are stated. It rests on reading "localisation domain" as the walk support, which is the reading consistent with p. 270.

**G.24, status after this session.** It holds conditional on Balaban (1985) as published, read as above. No separate hypothesis remains beyond that reading and the cited propagator bounds. A line-by-line check of Sects. B–C against (a) and (b) is still owed.

**(b), sharpened after reading pp. 260–263 (eqs. (18)–(30)).**
- Eq. (24) keeps in the exponent only localisations `X` of diameter **smaller than `RM₁`** (in block units). Every term whose localisation is not contained in a cube of size `RM₁` is bounded and moved into the error `O(ε^{3+κ₀})|T₁|`. That error is part of the `O(1)|T₁^{(K)}|` of Theorem 1, not of `E`.
- The localisations are unions of the cubes of the vertices and of the random walks of the generalised random-walk expansion. That expansion is built from local inverses on cubes, his ref. [5], Theorems 3.10 and 3.15.

Hence:
1. A localised term in `E^{(k)}` has a domain of bounded diameter, built from local objects. Whenever the torus at scale `k` has temporal extent larger than `RM₁` blocks, such a domain cannot wind. It and its activity are then **identical** on the `n`- and `2n`-tori, with no exponential tail needed.
2. Winding is possible only at the scales where `t/(L^kε) ≤ RM₁`. Their number is bounded independently of `ε`: `K − k ≤ log_L(RM₁ε₀/t) + 1`. Each contributes `O(|T₁^{(k)}|) = O(L^{3(K−k)}ε₀^{−3}|T|)`, so their total is `O(|T|)` with a constant depending on `t` and `ε₀`.
3. The Gaussian term `log Z^{(k)}(T₁^{(k)}, 1)` is exact rather than localised. It is handled by G.25 with the common lift of (a): the Faddeev–Popov axial gauge is defined block by block (eqs. (9)–(10)), and the averaging operator `Q` is block-translation covariant. Its winding part is exponentially small in `t/(L^kε)` and summable over `k`.

**G.24, status.** It follows from Balaban (1985) as published, given the cited propagator bounds of his ref. [5]. That reference is needed for the exponential locality and the lower bound of the constrained Gaussians in G.25. Checked by Z4: pp. 255–263 and 270–275. Not checked: pp. 264–269 (the inductive step for `k > 1`), which by the paper's own statement repeats the first-step structure.

**pp. 264–269 read (the remaining pages). G.24 checked against the whole paper, at the level of its stated structure.**
- Eq. (36) defines `E^{(0)} = log σ₀|T₁*| + d(g) log g₀ |T₁*| + log Z^{(0)}(T₁, 1) + Σ_X 𝒫′₁(g₀, X, 1)`. On p. 265 Balaban says the counterterm may be taken *either* as the unrestricted sum of localised terms (over `X` of diameter below `RM₁`) *or* as the usual perturbative expression on the whole lattice. G.24 uses the **first** choice. That choice must be fixed in the definition of `E` for both periods.
- Eq. (35) bounds the restricted against the full Gaussian, `|log Z^{(0)}(Ω₁, 1)/Z^{(0)}(T₁, 1)| ≤ O(1)|Ω₁^c|`. This term goes into the large-field part of the bound, not into `E`.
- Eqs. (41)–(47) make the inductive assumption of the same form at every scale: `𝒫_j(Y_j, U_k)` is localised on big blocks with bonds `|c_{i,−} − y| < R(g_j)M₁L^jη`.
- Eqs. (48)–(56) carry out the inductive step for `k → k+1` "exactly the same as in the first step"; the expansions are tree graphs with local vertices and propagator lines.
- `E_{k+1} = E_k − E^{(k)}` (eq. (62)) has the same four-term form at each scale.

Remaining dependence: the propagator bounds and random-walk expansions of refs. [5] and [7] (cited, not reread), and Balaban's own description of the proof as sketchy. G.24 is recorded as **P·c**: proved given Balaban (1985) and the cited refs. [5] and [7], with the counterterm convention above.

## 20. The structural form of G.24, and the four-dimensional target (29 November 2026)

**G.26 (structural; proved, elementary given the inputs).** Consider a family of lattice gauge theories on tori `L_s^{d−1} × t`, with lattice spacing `ε` and positive transfer operators. Suppose a multiscale construction with blocking factor `L` and final scale `ε₀` supplies:
- **(S1) A two-sided bound.** `|log Z_ε(T) − E_ε(T)| ≤ C|T₁^{(K)}| = Cε₀^{−d}|T|`, uniformly in `ε`, for all tori `T` whose sides are multiples of `ε₀`.
- **(S2) The form of the counterterm.** `E_ε(T) = Σ_k E^{(k)}`. Each `E^{(k)}` is a sum of three kinds of term:
  - terms proportional to the number of sites of `T^{(k)}`, with coefficients independent of `T`;
  - `log` of a constrained Gaussian on `T^{(k)}` whose quadratic form and constraints are block-translation covariant, exponentially local with rate `κ` in scale-`k` units, and bounded below by `m > 0` on the constraint space;
  - a sum `Σ_X` of activities over domains of diameter `< D` blocks, built from local objects, independent of `T` for non-winding `X`, and bounded by `C|T₁^{(k)}|` in total.

Then for every `t ∈ ε₀ℕ`, `sup_ε Γ_ε(t) < ∞`. Hence the box spectral measures are vaguely precompact, with `e^{−tE}μ_ε` tight (G.23).

*Proof.* As in G.24, with G.25 for the Gaussian terms:
- the site terms cancel;
- non-winding activities cancel;
- winding is possible only at the `≤ log_L(Dε₀/t) + 1` coarsest scales, each contributing `O(|T₁^{(k)}|)`;
- the winding part of the Gaussian terms at scale `k` is `≤ C V_s e^{−κt/(L^kε)}`, which is summable. ∎

**Applications.**
- `d = 3`: Balaban (1985) supplies (S1) and (S2) (G.24, P·c).
- **`d = 4`, the target.**
  - *Inputs.* Balaban's four-dimensional series is reported to establish ultraviolet stability for lattice SU(2)/SU(N) Yang–Mills in a finite box, with coupling-constant renormalisation along the asymptotically free trajectory and the final coupling `g_K` small. That is, a **small physical box**, in the femto-universe regime. The papers are CMP 109 (1987), CMP 116 (1988), and "Large field renormalization" I–II, CMP 122 (1989).
  - *Conditional conclusion.* If those papers give (S1) and (S2), G.26 gives continuum spectral limit points for **4D SU(2) in a small box along the asymptotically free refinement**. If the lattice gap bound is uniform, it passes to every limit point. In 4D the coupling renormalisation enters the action, not `E`, so it does not affect (S2).
  - *What this would and would not give.* It would be the first continuum statement on this side for four-dimensional Yang–Mills. It is about the spectrum in a box only: no uniqueness, no observables, no infinite volume.

**Block (29 November).** The four-dimensional papers cannot be read from this container. The Deep Blue bitstream URL pattern, which worked for G4, returns **HTTP 403** to `curl` from here; Springer requires a login. Needed: CMP 109, 249–301 (1987); CMP 116, 1–22 (1988); CMP 122, 175–202 and 355–392 (1989). The next step is to check (S1) and (S2) in them, in particular the form of the vacuum counterterm and whether the bounds are uniform in the time extent of the torus.

**Scope against the official problem statement (Jaffe–Witten, Clay problem description, read 29 November).**
- p. 3 reports that Balaban's 3D work is on a periodic lattice, with estimates uniform in the lattice spacing, and that the 4D extension is ref. [3], CMP 109 (1987). That reference covers the small-field approximation and coupling renormalisation; the large-field papers follow it.
- Footnote 2: *"We specifically exclude weak-existence (compactness) as the solution to the existence part of the Millennium problem, unless one also uses other techniques to establish properties of the limit (such as the existence of a mass gap and the axioms)."*

So G.24 and G.26 are, at most, inputs of the kind the footnote calls weak existence, and only for the spectrum in a box. **The needed continuum** therefore has the following parts, none of which this note supplies:
- **(C1)** Euclidean correlation functions of gauge-invariant observables, not only the spectrum.
- **(C2)** The Osterwalder–Schrader axioms. Euclidean invariance needs the infinite-volume limit.
- **(C3)** Four dimensions.
- **(C4)** A gap for the limit, by a technique other than compactness.

Where G.26 sits on this list: (C3) in a small box, conditional on Balaban's 4D series (blocked: 403 and Incapsula); and (C4) only through a lattice gap that is uniform in the spacing, i.e. Hypothesis Z, which is open.

**Balaban's 4D series: identifiers and abstracts (Springer article pages, read 29 November). The full texts are subscription-only.**
- **CMP 109 (1987) 249–301**, DOI 10.1007/BF01215223. "Four-dimensional pure gauge field theories by the renormalization group approach … restricted to small field approximation … a sequence of localized effective actions by cluster expansions … β-functions … coupling constant renormalization by a recursive system of renormalization group equations."
- **CMP 116 (1988) 1–22**, DOI 10.1007/BF01239022. "The fluctuation field integral … represented by the exponentiated cluster expansion … completes the construction of the sequence of effective actions in the small field approximation."
- **CMP 122 (1989) 175–202**, DOI 10.1007/BF01257412. "The renormalization operation of the expressions connected with the large field regions … ℝ … removes the main obstacle to prove the ultraviolet stability."
- **CMP 122 (1989) 355–392**, DOI 10.1007/BF01238433. "…complete the proof of the ultraviolet stability of four-dimensional pure gauge field theories, as formulated in Theorem 1."

So the abstracts state that a 4D ultraviolet-stability theorem ("Theorem 1") is proved, with localised effective actions built by cluster expansions. That is the structure (S2) asks for. The *form* of Theorem 1, which decides (S1), cannot be read here:
- Springer: login wall;
- Deep Blue: HTTP 403;
- Project Euclid: Incapsula anti-bot page.

**Ref. [7] read (pp. 277–279; copy supplied by the principal, not stored).** Balaban, "The variational problem and background fields…", CMP 102 (1985) 277–309.
- *Theorem 1:* for `V` satisfying the regularity condition (7), there is a unique minimal gauge orbit of `A^η` with fixed averages.
- *Regularity:* on each cube of the stated class, up to a gauge transformation defined near the cube, `U = e^{iηA}` with `|A|, |∇^ηA|, ‖A‖_{1,β}`, … bounded by `B₃Mε₁(L^jη)^{−k}`.

For G.24, `E` is evaluated at the trivial background `U = 1`, which is the minimal configuration for `V = 1` (eqs. (36), (62)). So [7] enters G.24 only through the uniqueness of that minimum. The remaining cited dependence is ref. [5]: the propagators of the constrained Gaussians and their random-walk expansions with exponential decay, which supply `κ` and `m` in G.25. [5] is CMP 99 (1985) 389–434, DOI 10.1007/BF01240355.

**Numerical check of the G.25 hypothesis on Balaban's first-step constrained Gaussian, abelianised, at the identity background** (`constrgauss.py`; predicates fixed before the run; rerun in a fresh directory byte-identical).
- *Setup.* 3D torus `4 × 4 × T`, blocks of side 2. Constraints: straight-path averages `Q` and the axial tree in each block. Form `|dA|²`.
- *K0 (control).* The unconstrained kernel has dimension `V + 2` (pure gauge plus harmonic), as expected. PASS.
- *K1.* The form on the constraint space is positive definite, with the **same** smallest eigenvalue `m = 0.22453` for every `T = 2, …, 16`. PASS. There is no zero mode: the constraints remove the toron directions at this scale.
- *K2.* `|G(T)| = |2 log Z_T − log Z_{2T}|` is `1.55, 0.377, 0.0536, 0.00925` for `T = 2, 4, 6, 8`, strictly decreasing. PASS. The fitted rate is `0.87` per lattice step. The sign alternates, consistent with the odd-winding form of G.25.

This supports, at one scale and in the abelian case, the lower bound and exponential locality that G.24 cites from ref. [5]. It is not a proof for SU(2) or for all scales.

**Secondary source on Balaban's 4D series (supplied by the principal, not stored): L. Eriksson, "The Bałaban–Dimock Structural Package", February 2026, an unrefereed preprint.** It is used here **only as a pointer to equation numbers** in the primary papers. Its abstract claims an "unconditional discharge of the UV structural inputs … to the Yang–Mills mass gap problem at finite volume"; Z4 does not accept that claim. Two quotations bear on G.26.
- **(S1) in 4D.** Its Theorem 8.6, citing Balaban CMP 122 (1989) 355–392, Theorem 1, eq. (0.1): if `g_k ∈ (0, γ)` for all `k`, then `χ_k exp[−A(U_k)/g_k² − E_−|T_η|] ≤ ρ_k ≤ exp[E_+|T_η|]`, with `E_±` **independent of `k`, `T_η` and `U_k`**. This has the same form as the 3D bound (5). At the final scale `|T_η|` is the physical volume in units of `ε₀`, so if the quotation is accurate it gives (S1) in 4D for boxes small enough that all effective couplings stay below `γ`.
- **(S2) in 4D, partial.** Its eqs. (28)–(31), citing CMP 109, eqs. (0.22)–(0.24) and (1.18): `E_k(U_k) = Σ_j [−β_j(g_{j−1})A^η(U_k) + E^{(j)}(U_k)]`, with a polymer decomposition `E^{(j)} = Σ_X E^{(j)}(X, U)` and `|E^{(j)}(X)| ≤ E₀e^{−κd_j(X)}`.
  - The coupling-renormalisation term `−β_j A^η` is part of the action, not of the constant counterterm.
  - At `U = 1` the polymers give the vacuum constant. Their decay is exponential, not of bounded diameter, so G.26 is needed in its (H2) form: winding polymers cost `e^{−κt/(L^jε)}` each.
  - The constrained Gaussian terms and the per-site normalisation terms are not shown in the excerpt.

**Status.** If the quotations are accurate and the 4D vacuum counterterm has the 3D four-term form, G.26 gives continuum spectral limit points for **4D SU(2) in a small box**. That is still weak existence in the sense of Jaffe–Witten footnote 2. Checking against the primary text remains blocked: CMP 109 and CMP 122 are behind the paywall.

**Bloch check of the same constrained Gaussian on the infinite lattice (`constrbloch.py`).**
- **B0: FAIL (kept).** The control's expected value was wrong. At block momentum 0 the unconstrained kernel has dimension **10**, not 11: of the 8 block-periodic gauge modes, the constant one has `dλ = 0`, leaving 7 pure-gauge modes, plus 3 harmonic forms. This is the same count as `V − 1 + 3` on a finite torus. The program found 10.
- **B1: PASS.** Over a `33³` grid of block momenta, the smallest eigenvalue of the constrained symbol is `0.224658`. A refined search near the minimiser, at `θ ≈ (π, π, 0)`, gives **`0.224528`**, the value found on every finite torus.

So the constrained form has a **uniform lower bound `m = 0.2245` on the infinite lattice** (abelian, first step, identity background). Its symbol is a trigonometric polynomial, so `m > 0` gives exponential decay of the constrained propagator by the standard analytic-continuation (Combes–Thomas) argument. At the identity background every RG step has this same block structure in rescaled units, and SU(2) is three abelian copies. So the Gaussian input of G.24/G.25 for `E` is established here numerically, without ref. [5], up to two points: making the grid minimum rigorous (interval arithmetic, not done), and Balaban's exact averaging operator (here the straight-path abelian version).

**Certification attempt (`constrbloch_rig.py`). R0 PASS, R1 FAIL (kept).**
- *Method.* Penalised symbol `M + 20 P*P`, exact `3³` Fourier reconstruction (error `4·10⁻¹⁴`), Weyl–Lipschitz bound over a `64³` grid.
- *What it found.* The grid minimum of the penalised symbol is `0.1633`, a valid lower bound only at grid points, but the Lipschitz slack is `Lip · h√3/2 = 26.3 × 0.085 = 2.24`. The certified bound is `−2.07`, so **no certificate**.
- *What would work.* A uniform grid would need `h < 0.007`, about `900³` points. An adaptive refinement concentrated near the minimiser `θ ≈ (π, π, 0)`, or a second-order bound, would be required.
- *Status.* The infinite-lattice lower bound stays **numerical** (B1), not certified.

## 21. External continuum inputs received 29 November (supplied by the principal; not stored)

**(a) "Validation of the OpenAI Yang–Mills construction", Yang–Mills group, 10 November 2026 release companion.** It assesses the Lean submission OpenAI-YM-20261028, which this side audited at the statement level (`audit-2026-10-11/A-openai.md`). Read: pp. 1–2 and 5–7.
- *Thm 4.1, fixed-volume UV limit.* For every closed matrix group with a simple Lie algebra there are spacings `a_N → 0`, sides `L_p` and couplings with `β_{N,p}/log(a_N^{−1}) → 11C_g/(24π²)`. Along the **whole** chosen spacing sequence, smeared correlations of renormalised local gauge-invariant observables **converge** (the sequence is Cauchy in `N`) on the symmetric 4-torus of side `L_p`, with `C^∞` kernels away from coincident points.
- *Thm 5.1, infinite volume.* The infinite-volume limit exists only **subsequentially**, by compactness. A phase decomposition follows, with OS reconstruction for each component, giving Wightman QFTs.
- *The assessors' own statement:* no mass gap is claimed, and uniqueness in volume is not proved.

So, if the construction is sound, it supplies (C1) and (C3) **at fixed volume, with a genuine (not subsequential) limit along a chosen sequence**, and (C2) only subsequentially in volume. Z4 has not checked the proofs. The statement-level audit of the formal statement is in `A-openai.md`.

**(b) "4Y-M", v5.3.0 (Bhattacharjee et al.; Zenodo 10.5281/zenodo.23444338), a Lean and Julia repository.** Read: `README.md`, `LimitRatio.lean` and the header of `OneScale.lean`.
- *Claims proved:* a lattice gap at strong coupling. *Theorem F:* "a Wightman limit on tori and one bound on partition functions at one scale give the continuum mass gap and a unique vacuum".
- *Claims open:* the one-scale bound at weak coupling, and the Wightman limit itself.
- `OneScale.lean` states that "the paper reduces **hypothesis (Z)** to an entropy bound at one physical scale and a Casimir condition on the halving of the spatial torus". This is the name of this paper's Hypothesis F.2; the relation (citation or independent use) is not checked.
- `LimitRatio.lean` (`limit_ratio_le`): if the lattice gaps scale as `m_i a_i` with `m_i → m`, the limiting renormalised two-point functions obey `L(t₂) ≤ e^{−m(t₂−t₁)}L(t₁)`.
- To audit next: Theorem F against F.1–F.2, and the claimed reduction of Hypothesis Z.

**Interface with this note.**
- (i) The OpenAI fixed-volume limit uses **symmetric** tori `L⁴`. Hypothesis Z uses `L³ × t` and `L³ × 2t`. Whether the construction covers asymmetric tori, and partition-function ratios (normalisations) rather than normalised correlations, has to be checked.
- (ii) In a fixed box, OS reconstruction with reflection positivity in time gives a continuum transfer operator. Its spectrum is what G.23–G.26 address by compactness. With (a), those limit points would be identified with the spectrum of the constructed box theory, provided (i) holds.
- (iii) The remaining gap obligation, (C4), is then a bound uniform in the volume: Hypothesis Z, or 4Y-M's one-scale bound.

**§20, certification v2 (`constrbloch_rig_v2.py`): Q0 PASS, Q1 FAIL (kept).**
- The global Lipschitz constant is about 23.5 for every `λ`; it is dominated by `M` itself, not by the penalty.
- The penalised minimum is at most 0.091 at `λ = 5`.
- After four bisections, about 2.4 million evaluations, no cube was certified: one would need `r < 0.091/23.5 ≈ 0.004` everywhere.
- A first attempt crashed on memory before writing any result; this is recorded in the docstring.
- Conclusion: a uniform Lipschitz bound cannot certify this. What would work is a local bound, for example the second-order perturbation of the lowest eigenvalue with an explicit spectral gap of `H(c)`, or an exact Schur-complement computation of the constrained symbol. **Not done.** The bound stays numerical.

**4Y-M paper read in part** (`papers/4Y-MPaper.pdf` on the public `paper` branch of the 4Y-M repository; fetched to scratch, not stored). Read: the introduction around Theorem F, §7.7 (Hypothesis (Z)), Proposition 7.52, Theorem 7.53, Theorem 7.56, Theorem F and Proposition 7.57.
- **Name clash.** Their "hypothesis (Z)" is **not** this paper's Hypothesis Z. Theirs says `Z_L(L) − 1 → 0` (vacuum dominance on cubes of growing side, uniformly in the mesh). They do not cite this paper. Their references include the OpenAI construction [48] and the validation report [67].
- **Their (B**)** (Prop. 7.57) is the partition-ratio bound `Z(s, T₀)² ≤ e^{γV(s)} Z(s, 2T₀)`, imposed on **every** spatial torus with sides in `[2T₀, 48T₀)`, with `2γ(96T₀)³ ≤ 1/20`, so `Γ_s(T₀) ≤ e^{1/320}`. Ours is `Γ < 2` in one fixed box. Theirs is a much stronger bound on a whole window of tori at one scale.
- **Their ascent** (Thm 7.56). Z4 checked step (a):
  - `log Z_s(2T) ≤ D_s(2T) ≤ D_s(T)²` by `Σ r^{a+b} ≤ (Σ r^a)(Σ r^b)`, since `r ≥ 0` (their Lemma 7.27);
  - the monotonicity of `(e^{Fv} − 1)²/v`;
  - the recursion `y ↦ 16(e^y − 1)²`, with fixed point `0.0589`.

  Step (b), `r₁^{T_i} ≤ D_t(T_i)`, is immediate. Not checked: Proposition 7.52 (extensivity at a fixed time via Lemma 7.51: cutting spatial sides and comparing ground-state energies), which carries the growth in volume.
- **Their Theorem F.** (W), a Wightman limit on tori as in the OpenAI construction, together with (B*) at one physical time `t₀` along the tuning, gives:
  - a lattice gap `e^{−Δ/N}` on all large cubes;
  - their vacuum dominance (Z);
  - coincidence of the phases, i.e. a unique vacuum, and `σ(H) ⊂ {0} ∪ [Δ, ∞)` with `Δ ≥ 0.172/t₀`.
- **Their own limits on (B*).** It contains the lattice gap at scale `T₀`; for SU(2), `T₀` must grow along the tuning (their Cor. 7.60); and the centre-vortex part forces `T₀⁴ ≳ β/log β` (their Prop. 7.72).

**What this means for "the needed continuum".** On these two external works the logical chain is: the OpenAI continuum (W), which is unaudited, plus a **lattice** bound (B*) at one scale, gives a Clay-type conclusion. The continuum itself is then claimed to be supplied externally. The remaining obligation is a statement about lattice partition functions, (B*), of the same family as this paper's Hypothesis Z but stronger. That is where this side's partition-ratio work (F.1–F.12, G.20–G.26) bears. Neither the OpenAI proofs nor 4Y-M Proposition 7.52 has been checked by Z4.

**4Y-M Proposition 7.52 and Lemma 7.51, checked by Z4 at the level of their stated inputs.**
- *Lemma 7.51, first part.* Cutting the spatial sides uses positivity of the spatial transfer matrices and the axis symmetry of `Z`: `Z(t, τ) ≤ Π_s Z(s, τ)`. Letting `τ → ∞` gives `E₀(t) ≥ Σ E₀(s)`, i.e. `κ ≥ 0`. Hence `log Z_t(T) ≤ Tκ + Σ_s log Z_s(T)`. Correct.
- *Proposition 7.52.* Pieces with sides in `[2T, 2P)` give `log Z_{t′}(T) ≤ (12T/P) f_S V + g V`. Taking the maximum gives `f_S ≤ g/(1 − 12T/P)`. Correct, given the defect bound.
- *Defect bound `κ ≤ 12 f_S V/P`.* It rests on their Lemma 7.31(ii), Lemma 7.44 (`ζ` nonincreasing) and Proposition 7.45(ii): a tube deficit per unit length is at most the thermal correction of the torus `(B, C, 2T)` at time `T`, divided by `T`, which uses the exchange of axes. **These three were not read.**

So the 4Y-M ascent (B*) ⇒ gap on all large tori ⇒ Theorem F is checked, except for those three lemmas. Its inputs are positivity, axis symmetry and finite-volume transfer matrices, all elementary. Together with the OpenAI continuum (W), this makes the remaining obligation for a Clay-type statement a single lattice bound, (B*), at weak coupling. That is consistent with their own and this side's assessment that this bound is the hard part.

**4Y-M Lemmas 7.31(ii), 7.44(ii) and Proposition 7.45(ii) read and checked.**
- 7.31(ii): `E₀(ℓ) − E₀(ℓ′) − E₀(ℓ″) = ζ(ℓ′) + ζ(ℓ″) − ζ(ℓ)`. The terms linear in `ℓe` cancel, and the bound follows by dropping `−ζ(ℓ) ≤ 0`, using `ζ(ℓ) = lim M^{−1} log Z^{(1)}(ℓ)`.
- 7.44(ii): `ζ` is nonincreasing because `Z^{(1)}(ℓ) = Σ r_i^ℓ` with `r_i ∈ [0, 1]`.
- 7.45(ii): cutting the third direction gives `Z(b, c, kℓ, τ) ≤ Z(b, c, ℓ, τ)^k`, hence `ζ(τ) ≤ ℓ^{−1} log Z_{(b,c,ℓ)}(τ) + (τ/ℓ)ζ(ℓ) ≤ … + (τ/ℓ)ζ(τ)`, and so `ζ(τ) ≤ log Z_{(b,c,ℓ)}(τ)/(ℓ − τ)`.
- With `ℓ = 2T`, `τ = T` this gives the per-cut cost `4 f_S BC` and the total `12 f_S V/P` in Lemma 7.51.

**Verdict.** The 4Y-M ascent, (B*) ⇒ gap on all large tori ⇒ Theorem F (iii) given (W), holds as written. Its inputs are positivity of the transfer matrices in all four directions (their Lemmas 7.3 and 7.27, which are standard) and the axis symmetry of `Z`. Same-family check, not independent. Not checked by Z4: (W) (the OpenAI construction), and the identification steps of their Theorem E used in Theorem F (iii).

**Attempted unification, recorded as negative: does this paper's Hypothesis Z feed 4Y-M's (B*)?**
- *The attempt.* `z ≤ Γ` gives `D_s(t) ≤ Γ_s(t) − 1 = R`, and F.1 gives `r₁^t ≤ ρ(R) = (1 − √(1 − R²))/R`. Hence `D_s(T₀) ≤ R ρ(R)^{T₀/t − 1}`. That is below `γV(s) ≥ y₀/221184` once `T₀/t ≥ 1 + log(R/2.26·10⁻⁷)/log(1/ρ(R))`, which is about 13 for `R = 1/2`.
- *Why it fails.* (B*) concerns spatial tori with sides in `[2T₀, 48T₀)`, i.e. much longer than `t`. For such tori `z_s(t)` grows like `exp(cV(s)/t³)` (Stefan–Boltzmann), so `Γ_s(t) < 2` is false for any real theory. The hypothesis of the attempted lemma is vacuous.
- *Conclusion.* The single-box criterion F.1–F.2, which needs `t` comparable to the box, and the one-scale window bound (B*), which needs `T₀` much shorter than the boxes, control different regimes. No implication is claimed.

**Interface (i) settled at the statement level.** OpenAI-YM-20261028 at `3456e5e`, `PublicWilson.lean`: `Site (l) := Axis → ZMod l`. All four axes have the **same** period `period p * denominator N`, so the lattices are symmetric hypercubic tori, and the moments are normalised Wilson expectations (`finiteMoment`, `smear`).
- The formal statement covers neither the asymmetric tori `L³ × t`, `L³ × 2t` of Hypothesis Z, nor ratios of partition functions.
- So the claimed continuum (W) does not, as stated, provide the box spectrum to which G.23–G.26 or F.1–F.2 refer.
- The 4Y-M Theorem F uses (W) only for the reconstruction and the identification of phases (their Theorem E). Its lattice part, (B*) together with the ascent, concerns arbitrary tori of the lattice theory, which is consistent with this.

**G4's certificate for the constrained Gaussian (#59 at `a44024d8`, `program-review/straight-block.md`; Z4 has not rerun it).**
- An integer plaquette identity reconstructs every constrained link. It gives an **analytic** uniform lower bound for the constrained squared curl at every block momentum: `2/105` in 3D and `16/5187` in the 4D analogue.
- A rational certificate checks every row. The bound also gives exponential decay of the covariance and of the difference of per-block log-determinants between periods `M` and `2M`.
- This supersedes Z4's failed certifications (`constrbloch_rig*`). The sharper value `0.2245` remains numerical.
- Still open: the gauge-covariant average, non-flat backgrounds, and the accumulation over scales.
