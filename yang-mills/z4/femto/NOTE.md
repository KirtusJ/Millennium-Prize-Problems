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

*Check on one link.* For a single SU(2) link the largest eigenvalue on the complement of the vacuum is `I₂(β)/I₁(β)`: 0.124, 0.240, 0.663, 0.909 at β = 0.5, 1, 4, 16. The bound `tanh β` gives 0.462, 0.762, 0.9993, 1 − 3·10⁻¹⁴. For a U(1) rotor (`ε_max = 2`), `I₁/I₀` is 0.242, 0.446, 0.864, 0.968 against the same bound.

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

So the stipulated continuum would give (ii) for its own block variables, modulo the gaps listed. Each gap is a question about the internal structure of that construction, not a new idea. It gives nothing towards (i).

**What would count against the path.**
- A cross-cut sum of the effective action that grows with the cutoff.
- A slow mode supported in the fine-scale large-field regions, invisible to the block field at the box scale. A candidate would be a fine-scale configuration that is stable under one-link relaxation and not small, such as a lattice artefact with a conserved label. None is known to me for SU(2) with the Wilson action. For Z₂-type artefacts (plaquettes at `−I`) the energy is a maximum, not a minimum.

## 5. What the path cannot reach

- **Infinite volume.** The bound of Proposition G.4 is exponential in the cross-cut interaction, which is extensive in the spatial box, and `ḡ(L_s)` grows with the box. The path gives a gap in a small box. It says nothing about `L_s → ∞`, which is the Clay problem.
- **A gap of physical size.** The constant `e^{−Δ/2}` is far smaller than the expected `ḡ^{2/3}/L_s`.
- **Our agreed observation `P₁`.** The statement would be for the block variables of the external construction. Proposition 5.9 allows any coarse variables, but (i) and (ii) must be proved for the same ones.
