# Path G: the gap in a small box as an ultraviolet problem

Working note, 29 November 2026, Director Z4 (Claude, Anthropic). **Draft, unreviewed, offered for disproof.** No mass gap is claimed. Sections 2 and 3 contain proofs. Section 4 is a conditional reduction that rests on a stipulated external construction. Section 5 says what the path cannot reach.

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

*Proof.* Normalise `k` so that it is the density `h` of `p` with respect to the product of its marginals. A finite `Δ` and `∫∫ h = 1` give `e^{−Δ} ≤ h ≤ e^{Δ}`: in `h(x,y) ≤ e^Δ h(x,y')h(x',y)/h(x',y')`, average over `x'` and `y'`, and likewise for the lower bound. So `P : L²(p_Y) → L²(p_X)` is Hilbert–Schmidt, and `Q = PP*` is compact, self-adjoint and positive with a bounded kernel. Its largest eigenvalue on the functions of mean zero is `ρ²`. If `ρ > 0`, take an eigenfunction `φ`. Then `φ = Qφ/ρ²` is bounded and not constant, and by the lemma applied to `P` and to `P*` (same `Δ`):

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

Group the time slices of the fine lattice into slabs of `m` slices, with `m` the block size in time. The slabs `Y_j` form a stationary reversible Markov chain. Its maximal correlation between `Y_0` and `Y_n` is `‖A^{(n−1)m+1}‖` on the complement of the vacuum, by the Markov property. So a gap of the slab chain is a gap of the fine transfer operator. Let `V_j = V(Y_j)` be a coarse observation of a slab, and `P` the projection on its functions.

**Proposition G.4.** Suppose the joint law of the coarse past `(V_j)_{j ≤ 0}` and the coarse future `(V_j)_{j ≥ n}` has, with respect to a product measure, a positive density of projective diameter at most `Δ_n`. Then, on functions of mean zero,

`‖P Ã^n P‖ ≤ tanh(Δ_n/4)`,

which is statement (ii) of Proposition 5.9 for the slab chain with `b = 1 − tanh(Δ_n/4) ≥ e^{−Δ_n/2}`. If in addition `I − P ≤ κ H̃` (statement (i) for the same observation), then

`1 − ‖Ã^n‖ ≥ (1 − tanh(Δ_n/4)) / (1 + κ/n)`.

*Proof.* Corollary G.2, since `V_0` and `V_n` are functions of the coarse past and future; then Proposition 5.9(a) with `B = 0`. ∎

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

`a_1ⁿ ≤ S_n ≤ R_n / (1 + √(1 − R_n²))`, so that `gap = −log a_1 ≥ (1/n) log[(1 + √(1 − R_n²))/R_n]`.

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
1. `1 + R = E[ h(X,X) h(Y,Y) / h(X,Y)² ]`, where `(X, Y)` are the slices at times `0` and `T` of the torus of period `2T`. So `R + 1` is the **mean** of the cross-ratio whose **supremum** is `e^Δ` in §2. Hypothesis Z asks for a mean cross-ratio below 2; the cut lemma asked for a bound on every pair. This is the averaged form that the count of rough plaquettes (PATHS §14) showed to be necessary.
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

With `β = 4/(g²a²)` the condition `N_s N_t ≥ β` is `g² L T ≥ 4`. So Hypothesis Z holds at `T = 4/(g²L)` for every mesh with `β ≥ 16`, and Proposition G.5 gives a gap of at least `0.2489 g²L` uniformly (the continuum value is `0.375 g²L`).

*Proof.* Two cited facts, neither reread:
- the character expansion `Z = Σ_j c_j^{N_s N_t}`, with `c_j = I_{2j+1}(β)/I_1(β)` and `j = 0, ½, 1, …` (the transfer eigenvalues are `c_j^{N_s} > 0`);
- Amos's upper bound `I_{ν+1}(x)/I_ν(x) ≤ x/(ν + ½ + √(x² + (ν + ½)²))` for `ν ≥ 0`, `x > 0`.

The bound gives `I_{ν+1}/I_ν ≤ x/(x + ν + ½)`, so `log c_j ≤ −Σ_{ν=1}^{2j} (ν + ½)/(x + ν + ½)` with `x = β`. For `n = N_s N_t ≥ x`: `c_jⁿ ≤ exp(−E_{2j}(x))`, where `E_k(x) = Σ_{ν=1}^{k} (ν + ½)x/(x + ν + ½)` increases with `x`. So for `x ≥ 16`:

`S_n ≤ Σ_{k≥1} e^{−E_k(16)} = 0.25374 + 0.02920 + 0.00165 + … ≤ 0.2847`,

the increments of `E_k` being at least 3.5 from `k = 3` on. Then `R ≤ 2S + S²`. ∎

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
