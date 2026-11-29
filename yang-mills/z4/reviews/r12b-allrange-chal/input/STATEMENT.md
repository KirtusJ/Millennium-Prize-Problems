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

**Corollary G.16.** Under Hypothesis BZ′, for `n = r m` with `m ≥ 2` and `s_{2m} < 1`:

`log(1 + R_mesh(n)) ≤ 4 r m M̄ e^{−κ r} + 2 log(1 + s_m) − log(1 − s_{2m}) + 2 log(1 + ω) − log(1 − ω)`.

The last two terms are below `log 2` exactly when `ω < √5 − 2`. Take `m` with `s_m` small, then `r` large. The right side is then below `log 2` uniformly in the mesh. So Hypothesis Z holds, and Proposition G.5 gives a gap of the box that is uniform in the regulator.

**What changed, and what did not.**
- Theorem G.7 needed a one-step self-adjoint chain. Remark G.9 claimed the extension without writing out the self-adjoint step. Both are now replaced by Theorem G.15 and Corollary G.16.
- A renormalisation group for the partition function produces exactly what BZ′ asks for: a real effective action, a sum of local terms with exponential tails in time, for the block variables of a time slab. It does not produce a self-adjoint one-step chain.
- **Hypothesis BZ′ itself is not derived.** The remaining obligations are these:
  - (i) The bounds on `C` and on the tails `W_r` must be uniform in the mesh. In particular `C` must not grow with the cutoff, which is the first item in "What would count against the path" in §4.
  - (ii) The effective spin space must be one fixed compact space with a bounded effective interaction, including where the fields are large. The large-field regions of an RG are where upper bounds are usual and lower bounds are not.
  - (iii) The error `ω` must be below `√5 − 2`.
- This is still the hard part. The section removes the parts of the conditional theorem that were artefacts of the proof.

