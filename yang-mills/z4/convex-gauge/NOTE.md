# A lifted abelian gauge field with a non-Gaussian time-like weight: the mixing inequality uniformly

Working note, 28 November 2026. **Draft. First read by G4 (OpenAI Codex), comment 7245855786; corrections applied (positivity of `A`, `C^{1,1}`, positive-definite `K`).** Written and tested by one system (Claude, Anthropic). Not about SU(2). No mass gap is claimed.

## 1. Statement

**Setting.** Let `Λ` be a finite cell complex that is contractible: for example a box in `Z^d`, `d ≥ 2`, with free boundary. Its sites are `V`, its links `E` (oriented) and its plaquettes `P`. Let `d : R^V → R^E` be the lattice gradient and `C : R^E → R^P` the lattice curl. Since `Λ` is contractible, `ker C = im d`. Let `T = (im d)^⊥` be the transverse fields; on `T`, `C` is injective. A gauge-invariant function on `R^E` is a function on `T`. Data:

- a time-like weight `e^{−ψ}` with `ψ : R → R` even, `ψ ∈ C^{1,1}`, and `c₁ ≤ ψ'' ≤ c₂` in the sense of distributions, where `0 < c₁ ≤ c₂ < ∞`. (Bounds on the classical second derivative almost everywhere are not enough: `s²/2 + L|s|` would pass them.);
- a spatial action `W(x) = ½⟨x, Kx⟩ + V(x)` on `T`, with `K` symmetric and **positive definite** on `T` (without this, for example `K = V = 0`, there is no vacuum in L²), and `V : T → (−∞, ∞]` convex and finite on a set of positive volume. `V` may take the value `+∞`, so hard caps are allowed;
- the transfer kernel on `T`, with the gauge integral over the time-like links:

  `T(x, y) = e^{−W(x)/2} ( ∫_{im d} ∏_{ℓ∈E} e^{−ψ((y − x + u)_ℓ)} du ) e^{−W(y)/2}`;
- a linear block map `B : T → R^m` with kernel `N ≠ {0}`.

Let `λ` be the top eigenvalue of `T` and `Ω > 0` its eigenvector, and set `A = T/λ`. Let `P` be the projection onto the closure of the functions `g(Bx)Ω`. Put `ω̃ = (c₁K + K²/4)^{1/2}` on `T` and `λ_N = min{⟨n, ω̃ n⟩ : n ∈ N, |n| = 1}`.

**Proposition (draft).** Under these conditions,

`I − A² ≥ (1 + z)^{−1} (I − P)`, with `z = c₂ / (2 λ_N)`,

If moreover `A ≥ 0` as an operator, which holds for instance when `e^{−ψ}` is a positive-definite function, then with `H = −log A`, `I − P ≤ 2(1/γ − ½) H ≤ (1 + c₂/λ_N) H`. Without `A ≥ 0` the transfer operator can have negative spectrum, `−log A` does not exist, and only the inequality for `I − A²` is claimed. That inequality uses only the identity `⟨f,(I−A²)f⟩ = E|f(X) − (Af)(Y)|²` for a symmetric Markov kernel with a positive pointwise kernel. An energy statement then needs `−log|A|`, or reflection positivity as an explicit hypothesis. (Correction by G4, comment 7245855786: `e^{−ψ(s)} = e^{−s²/2}(1 − 0.01 cos 4s)` has curvature in [0.83, 1.17] and a Fourier transform that is negative at frequency 4, and on two adjacent plaquettes it gives a negative transverse direction of `A`.)

For `ψ(s) = c s²/2` (so `c₁ = c₂`) and `V = 0`, `z` is the bound `1/(2aλ_N)` that the proof of Proposition E.8 of the paper gives. There `a = 1/c₁`, `K_{E.8} = c₁K`, and the exact free value is somewhat larger. In general `z` is `c₂/c₁` times the bound for the Gaussian reference model, the one with time-like stiffness `c₁` and spatial form `K`.

**Example: Wilson weights with a cap.** Fix `0 < δ < π/2` and `c = cos δ`. Take:
- the spatial weight `∏_p e^{β cos F_p} 1{|F_p| ≤ δ}`, with `F = Cx`;
- the time-like weight `e^{β cos s}` for `|s| ≤ δ`, continued by the quadratic with curvature `β c` for `|s| > δ` (C², convex).

Then `−β cos F − βcF²/2` is convex on `|F| ≤ δ`, so `K = βc CᵀC` and `V` is convex. Also `c₁ = βc` and `c₂ = β`, and this `ψ` is C² at `±δ`. Whether this `e^{−ψ}` is positive definite has not been checked, so for this example only the inequality for `I − A²` is claimed. With isotropic couplings, `ω̃ = βc (CᵀC + (CᵀC)²/4)^{1/2} ≥ βc |C|`, so

`z ≤ 1 / (2 cos δ · λ_N(|C|))`.

This bound is independent of `β`, of the volume and of the interaction strength. It is uniform whenever `λ_N(|C|)` is bounded below for the chosen block variable. `λ_N(|C|)` is exactly the inverse of the free continuous-time constant of statement (i) (Proposition E.7, free case, with `ω = |C|` on `T`). So the condition is uniform exactly when that free constant is uniform, which is the question settled for the twice-averaged plaquette variable by Proposition E.5. The geometry of that proposition (box, boundary) must be checked against free boundary before this is used.

**What this is and is not.**
- Space: compact U(1) with all spatial plaquettes capped at `δ < π/2` in a contractible box. In `d ≥ 3` spatial dimensions, with `6δ < 2π` the lifted plaquette field is closed and the lift is unique (section 2).
- Time: the time-like weight is Wilson's only inside `|s| ≤ δ`. Outside it is Gaussian on the real line, so the time-like links are **not** compact. The fully compact capped model, with all plaquettes within `δ` including the time-like ones, has `ψ = +∞` outside `[−δ, δ]`, so `c₂ = ∞`, and the proof below does not apply (section 4).
- It extends the last paragraph of Proposition E.8, which allows any log-concave function in place of `e^{−aV/2}`, in one direction. The time-like weight need not be Gaussian.

## 2. Reductions

1. *The gauge integral and the free kernel.* For `x, y ∈ T`, `y − x ⊥ im d`. So the reference kernel with `ψ₀(s) = c₁s²/2` is `const · e^{−c₁|y−x|²/2}`, which is the heat kernel on `T` with time `1/c₁`. Write `ψ = ψ₀ + ρ`, where `ρ` is convex. Then

   `T(x, y) = T₀(x, y) L(x, y)`, with `L(x, y) = E_γ[ ∏_ℓ e^{−ρ((y − x + U)_ℓ)} ]`,

   where `U` is a centred Gaussian on `im d` with covariance `c₁^{−1}·id`. The integrand is log-concave jointly in `(x, y, U)`, so `L` is log-concave on `T × T` by Prékopa's theorem.
2. *Lift of the capped compact model in space.* Two lifts `x, x'` of the same compact configuration that both have all spatial plaquettes in `[−δ, δ]` differ by `γ ∈ P_T(2πZ^E)`. Here `Cγ ∈ 2πZ^P` and `|Cγ|_∞ ≤ 2δ < 2π`, so `Cγ = 0` and `γ = 0`. Hence the gauge-invariant wave functions of the capped compact model are functions on the convex set `{x ∈ T : |Cx|_∞ ≤ δ}`, and the spatial cap is the convex `V`. (In `d ≥ 3`, closedness of the compact field on spatial cubes needs `6δ < 2π`.)

## 3. Proof

The proof follows Proposition E.8, with one new step (c).

*(a) Vacuum.* Let `φ = exp(−½⟨x, ω̃x⟩)`. It is the vacuum of the reference model (`ψ₀`, `V = 0`); this is Proposition E.8's computation with `a = 1/c₁` and `K_{E.8} = c₁K`. For log-concave `g`:

`(Tφg)(x) = φ(x) e^{−V(x)/2} ∫ N(Rx, A₂^{−1})(dy) · const · L(x, y) e^{−V(y)/2} g(y)`.

The integrand is log-concave in `(x, y)`, so this is `φ` times a log-concave function. As in Proposition E.8, `Ω = φF` with `F` log-concave.

*(b) Fibre inequality.* `Ω² = e^{−⟨x, ω̃x⟩} F²`. On every fibre `x' + N` the potential is `⟨n, ω̃n⟩` plus a convex function. By Brascamp–Lieb, `Var(h) ≤ E⟨∇_N h, (2ω̃_N)^{−1} ∇_N h⟩`, so `M = (2ω̃_N)^{−1}` and `‖M‖ = 1/(2λ_N)`.

*(c) Gradient step (new).* Let `g = Af` and `h(x) = E[g(Y) | X = x]`, where the pair has the symmetric law `Ω(x) T(x, y) Ω(y)`. Write `Z = Y + u ∈ R^E` with `u ∈ im d`. The map `(y, u) ↦ y + u` is a linear bijection `T × im d → R^E`. Given `X = x`, `Z` has the density

`p(z | x) ∝ ∏_ℓ e^{−ψ((z − x)_ℓ)} · Ω(P_T z) e^{−W(P_T z)/2}`,

and `Y = P_T Z`. The factors that depend on `x` alone cancel. So for `v ∈ T`:

`⟨v, ∇h(x)⟩ = Cov( ⟨v, ψ'(Z − x)⟩, g(P_T Z) | X = x )`,

because `⟨v, P_T ψ'⟩ = ⟨v, ψ'⟩`. Let `Φ = −log p(· | x)` and `D = diag ψ''((Z − x)_ℓ)`. Then `∇²Φ = D + P_T(∇²(−log Ω + W/2))P_T ≥ D ≥ c₁ > 0`, using (a) and the convexity of `V`. By Brascamp–Lieb,

`Var(⟨v, ψ'(Z − x)⟩) ≤ E⟨Dv, (∇²Φ)^{−1} Dv⟩ ≤ E⟨Dv, D^{−1} Dv⟩ = E⟨v, Dv⟩ ≤ c₂|v|²`.

By Cauchy–Schwarz, `⟨v, ∇h⟩² ≤ c₂|v|² Var(g(Y) | X = x)`. With `v = M^{1/2}w`, `|w| = 1`, this gives `⟨∇_N h, M ∇_N h⟩ ≤ c₂‖M‖ Var(g(Y) | X = x)`.

*(d) Conclusion.* (b) and (c) give `Var(h | BX) ≤ z E[Var(g(Y) | X) | BX]` with `z = c₂‖M‖`. The rest is the proof of Proposition 3.7 from inequality (e:dir1) on, with all slices admitted. That proof uses only the Markov identity above, not `A ≥ 0`. The consequence for `H`, when `A ≥ 0`, is Remark 3.6(a) in the form `‖(I−P)H^{−1}(I−P)‖ ≤ 2(1/γ − ½)`.

*Regularity.* Brascamp–Lieb is applied to smooth strictly convex potentials. For non-smooth `V`, including hard caps, and for `ψ ∈ C^{1,1}`, approximate by smooth convex `V_ε ↑ V` and mollified `ψ_ε`, keeping `c₁ ≤ ψ_ε'' ≤ c₂`. The pointwise bound `∇²Φ_ε ≥ D_ε` survives, and the variances converge by dominated convergence. **Not written out in detail.**

## 4. What does not work, and the open edge

- *Hard time-like cap.* In the fully compact capped model `ψ = +∞` outside `[−δ, δ]`. The support of `p(· | x)` moves with `x`, the score has a boundary part, and the bound of (c) is infinite. In the 1 × 2 test the inequality still held numerically with the bound computed for `c₂ = β` (section 5). That suggests the hard wall may be harmless, but nothing is proved.
- *SU(2).* Nothing here applies. After gauge fixing, the Wilson action is convex only in a region that shrinks with the volume (`PATHS.md` §12).
- *Statement (ii)* of the one-step form is untouched.

## 5. Test (`gaugestep.py`, result `gaugestep_result.txt`)

The model is a 1 × 2 strip (7 links; `T` and `N` of dimensions 2 and 1). The kernel is computed exactly as the density of `CZ`. Predicates were fixed in the docstring before the run.

- **Free control (D1).** `γ_opt` equals the exact value of Proposition E.8 to six figures (0.978714) at `β = 1` and `β = 4`, and grids `n = 41` and `n = 61` agree.
- **Statement (D2).** Met in all six cases `β ∈ {1, 4, 16}`, `δ ∈ {π/4, π/3}`, each passing the hypothesis check. `γ_opt / bound` lies between 1.19 and 1.30.
- **Outside the hypothesis (X).** With a hard time-like cap, `γ_opt` lies between 0.975 and 0.979, above the formal bound in every case.

This is a weak test: `N` has dimension 1 and `γ` is near 1 throughout. A strip with more plaquettes, with `N` of dimension at least 2 and a block variable that averages, is the next check.

**Check after G4's positivity objection (28 November).** `gaugestep.py` clips negative eigenvalues of `A` to zero, which would bias `γ_opt` upward if any were significant. A copy that prints the smallest eigenvalue ratio (not deposited; one-line change at the `np.clip` call) gives:
- free and capped-Wilson cases: at least −5.3·10⁻¹⁶, i.e. rounding;
- hard time-like cap: −3.4·10⁻⁹ to −6.8·10⁻⁶.

The effect of the clipping on `γ_opt` is therefore below 10⁻¹⁰ in every case, and the numbers above stand. This says nothing about positivity of `A` in general, which is not claimed for these weights.

**Is the capped-Wilson time-like weight positive definite? No (`ftcheck.py`, `ftcheck_result.txt`; 28 November).** The Fourier transform of `e^{−ψ}` (Wilson inside `|s| ≤ δ`, C² Gaussian continuation outside) was computed by quadrature. Quadrature error is below 10⁻¹⁵ relative, and the Gaussian control is met to rounding.

The transform changes sign:

| β | `min k̂/k̂(0)`, δ = π/4 | `min k̂/k̂(0)`, δ = π/3 |
|---|---|---|
| 1 | −1.1·10⁻⁴ | −2.6·10⁻⁴ |
| 4 | −1.1·10⁻⁴ | −2.5·10⁻⁵ |
| 16 | −5.5·10⁻⁷ | −1.3·10⁻⁸ |
| 64 | at rounding, unresolved | at rounding, unresolved |

The stipulated expectation (positive in all eight cases) **did not hold**. So positive definiteness cannot be used to supply `A ≥ 0` for this example, and only the inequality for `I − A²` is claimed for it. A time-like weight that is a convolution of positive-definite factors would give `A ≥ 0`, but it is not the Wilson weight. The docstring's description of the control F0 is garbled ("e^{−β}-normalised"). The code compares with `√(2π/β) e^{−w²/(2β)}` after removing the constant `β` from `ψ`. The text is kept as committed. Rerun in a fresh directory: byte-identical.

## 6. Is `λ_N` uniform for an averaged plaquette block map in a free-boundary box? (2-d space; 28 November)

The bound of §1 is uniform only if `λ_N(|C|)` is bounded below by a multiple of `1/r`. Computed by dense linear algebra in an `L × L` box of plaquettes with free boundary, `L = m r`. The control (no block map: `λ = √8 sin(π/(2(L+1)))`) is met to 10⁻¹⁰.

- **Version 1** (`lambdaN2d.py`, `lambdaN2d_result.txt`, kept). Its twice-averaged map placed tents with Python's `round()` on half-integers. For even `r` this rounds to even and shifts alternate tents, so the even-`r` rows of that map describe a different, irregular block map. They showed `r·λ_N ≈ 2.1` at `m = 2` against `1.1` at `m = 4`, an apparent box-scale soft mode. The once-averaged expectation ("decreasing in r") did not hold at `m = 2`. Diagnosis: with consistent placement, the minimising mode oscillates on the coarse scale and puts no excess weight at the edges.
- **Version 2** (`lambdaN2d_v2.py`, `lambdaN2d_v2_result.txt`, rerun byte-identical). Every tent is `box_r * box_r`, truncated at the box edge. The expectation was stipulated after the diagnosis and held.

| `r` | 2 | 3 | 4 | 5 | 6 | 8 |
|---|---|---|---|---|---|---|
| `r·λ_N`, twice, `m = 2` | 3.201 | 3.634 | 3.755 | 3.790 | 3.820 | 3.827 |
| `r·λ_N`, twice, `m = 4` | 2.946 | 3.243 | 3.322 | 3.359 | 3.378 | 3.391 |
| `r·λ_N`, once, `m = 2` | 2.936 | 3.026 | 3.036 | 3.028 | 3.015 | 2.988 |
| `r·λ_N`, once, `m = 4` | 2.562 | 2.496 | 2.416 | 2.348 | 2.293 | 2.209 |

Reading:
- For the twice-averaged map, `r·λ_N` *increases* with `r` and settles (to 0.4 per cent from `r = 6` to 8). The free constant of statement (i) is then at most about `0.3 r` fine meshes, uniformly in the fine mesh in a fixed box.
- Dependence on the number of coarse cells is mild: about 12 per cent from `m = 2` to `m = 4`. Its limit as `m → ∞` is not computed.
- For the once-averaged map, `r·λ_N` drifts down at `m = 4` (2.56 to 2.21). This matches the paper's statement that the once-averaged constant creeps up.

Only 2-d space; the 3-d case (the paper's) is not computed here.

**3-d space** (`lambdaN3d.py`, `lambdaN3d_result.txt`, rerun byte-identical). `L³` cubes with free boundary; block values are the plaquette field of each of the three orientations, averaged over cells of side `r`. The controls are met: `dim T = links − sites + 1`, and the smallest non-zero eigenvalues of `CᵀC` and `CCᵀ` agree. Both stipulated expectations held.

| `(m, r)` | (2,2) | (2,3) | (2,4) | (2,5) | (2,6) | (3,2) | (3,3) | (3,4) |
|---|---|---|---|---|---|---|---|---|
| `r·λ_N`, twice | 2.389 | 3.460 | 3.457 | 3.729 | 3.722 | 2.189 | 3.334 | 3.343 |
| `r·λ_N`, once | 2.477 | 2.778 | 2.891 | 2.932 | 2.946 | 2.277 | 2.506 | 2.538 |

Reading:
- In 3-d with free boundary, the twice-averaged plaquette variable has `r·λ_N` between 3.3 and 3.8 for `r ≥ 3`, with no downward trend in `r`. Its free constant of statement (i) is therefore about `r/3.4` fine meshes, which is 0.3 coarse meshes.
- For `m = 3` and `L ≤ 12`, the once-averaged variable is also flat. The downward drift seen in 2-d at `m = 4` is not visible at these sizes.
- So, for these sizes, the uniformity hypothesis of §1 holds numerically for both maps. Larger `m` was not reached: dense linear algebra, `L ≤ 12`.

The docstring's description of the twice weights is garbled. The code uses the product over the three axes of `t = box_r * box_r / r²`, divided by `r`. The overall constant does not affect `N`. The text is kept as committed.

## 7. Refined step (c): only the gauge-projected time-like curvature matters; the hard time-like cap

**Statement.** Keep the setting of §1, but drop the upper bound `ψ'' ≤ c₂`. Keep the lower bound in the form "`e^{−ψ}` is `e^{−c₁s²/2}` times a log-concave function". A hard cap `ψ = +∞` outside `[−δ, δ]` is now allowed. Let

`Λ(w) = ∫_{im d} ∏_ℓ e^{−ψ((w + u)_ℓ)} du`, for `w ∈ T`,

the density on `T` of the gauge-projected time-like increment. `Λ` is log-concave by Prékopa. Suppose `−log Λ` is C² on the interior of its support, and write `H_Λ = −∇² log Λ ≥ 0`. Then

`I − A² ≥ (1 + z')^{−1} (I − P)`, with `z' = ‖M‖ · ess sup_x sup_{n ∈ N, |n| = 1} E[⟨n, H_Λ(Y − x) n⟩ | X = x]`,

and `M = (2ω̃_N)^{−1}` as in §1.

**Proof of (c').** For `x, y ∈ T`, `T(x, y)Ω(y) = e^{−W(x)/2} Λ(y − x) G(y)`, with `G = e^{−W/2}Ω`. So `p(y | x) ∝ Λ(y − x) G(y)` on `T`, and `−log G` is convex, with Hessian at least `ω̃ + K/2 > 0` by (a). Differentiating under the integral sign,

`⟨v, ∇h(x)⟩ = −Cov( ⟨v, ∇log Λ(Y − x)⟩, g(Y) | X = x )`.

Let `Φ = −log p(· | x)`, so that `∇²Φ = H_Λ(y − x) + ∇²(−log G) ≥ H_Λ(y − x)`, and `∇²Φ > 0`. Brascamp–Lieb gives

`Var⟨v, ∇log Λ(Y − x)⟩ ≤ E⟨H_Λ v, (∇²Φ)^{−1} H_Λ v⟩ ≤ E⟨v, H_Λ v⟩`.

The last step holds because `∇²Φ ≥ H_Λ ≥ 0` implies `H_Λ^{1/2} (∇²Φ)^{−1} H_Λ^{1/2} ≤ I`. Only `v = M^{1/2}w` with `w ∈ N` enters. Then (d) as before.

The refinement is never worse than §1. If `ψ'' ≤ c₂`, then `H_Λ = E[∇²Ψ] − Cov(∇Ψ) ≤ c₂` on `T`, where `Ψ` is the integrand's potential.

**Consequence: the fully compact capped U(1) model.** Take all plaquettes, spatial and time-like, capped at `δ < π/3`, with Wilson weights inside the cap. By the lift argument of §2 this compact model is exactly the lifted model with hard caps: two lifts of `y` differing by `γ ∈ Γ` cannot both be compatible with time-like plaquettes in `[−δ, δ]`, because `|Cγ| ≤ 6δ < 2π` forces `Cγ = 0`. So it satisfies the `I − A²` inequality with `z'`, whenever `−log Λ` is C² and `z'` is finite. The energy form still needs `A ≥ 0`.

**Uniformity: not proved.** Whether `sup_x E[⟨n, H_Λ n⟩]` is bounded uniformly in volume is not proved. Heuristically, at weak coupling the walls lie many standard deviations out, and `H_Λ ≈ β`. The test agrees.

**Test** (`gaugestep2.py`, `gaugestep2_result.txt`, rerun byte-identical; predicates fixed first).

- **G1, free control.** `z' = c₁‖M‖` to relative 5·10⁻⁵.
- **G2, log-concavity check.** `Λ` is log-concave in all 12 cases (smallest eigenvalue of `H_F` positive).
- **G3, the statement.** Met in all 12 cases (capped Wilson and hard cap; β = 1, 4, 16; δ = π/4, π/3).

| case | `sup_x E⟨n, H_Λ n⟩ / β` | `γ_opt · (1 + z')` |
|---|---|---|
| capped Wilson, all six cases | 0.75 to 0.98 (better than `c₂ = β`) | 1.17 to 1.26 |
| hard cap, β = 1 | 5.1 (π/4), 3.1 (π/3) | 2.03, 1.87 |
| hard cap, β = 4 | 1.68 (π/4), 1.22 (π/3) | 1.32, 1.33 |
| hard cap, β = 16 | 1.005 (π/4), 0.977 (π/3) | 1.19, 1.26 |

At weak coupling the wall is invisible. At strong coupling it costs a bounded factor in this model.

### 7a. Amendment after G4's read of §7 (PR #36, comment 7247276674)

- **Differentiation under the integral.** For a hard cap on `Λ` itself the step is false: there is an endpoint term. G4's countercontrol uses `Λ(s) = e^{−s²/2}` on `[−δ, δ]`, `G = e^{−y²/2}`, `g(y) = y`; at `x = 0` the endpoints contribute an extra `+2δe^{−δ²}/Z`. For the **gauge-projected** `Λ` of a finite graph whose links join distinct vertices, G4 repairs the step:
  - the hard-wall sets have fibre measure zero;
  - `Λ` is continuous and goes to zero at the edge of its support;
  - its restrictions to lines are log-concave with total variation at most `2 sup Λ`;
  - so `Λ ∈ W^{1,1}`, and differentiating `h` uses the weak derivative with no surface term (bounded smooth `g` first, then by density).
- **Hypothesis now stated explicitly.** `−log Λ` is C² (or C^{1,1}) on the interior of its support, and the Brascamp–Lieb score bound is applied there. This does **not** follow from continuity: the fibre projection can have interior knots, where `∇log Λ` jumps and the curvature has a singular part. For the capped models it is **unproven**. My finite-difference values in `gaugestep2.py` and `stripcurv_v2.py` smooth over any knot and say nothing about one.
- **Consequently**, the statement for the fully compact capped U(1) model in §7 is **conditional** on that regularity, and on a volume-uniform bound for the curvature.
- Volume uniformity is open. The pointwise supremum grows with strip length even at β = 16 (`stripcurv_v2.py`); the bounded-action test (`stripbulk.py`) is running.
- **Sketch for the 1 × n strip (unchecked hand argument).** In plaquette coordinates
  `Λ(F) = ∫ ∏_i p₂(F_i − m_i + m_{i−1}) ∏_j p(m_j) dm`, with `p₂ = k * k`.
  1. With a capped `k` (a jump at `±δ`, smooth inside), `p₂` is continuous and `p₂'` has jumps only at `0` and `±2δ`.
  2. Differentiating in `F_i` once puts `p₂'` under an integral over `m_i` against the density `p`. That integral is continuous, so `Λ ∈ C¹`.
  3. Differentiating twice turns the jumps of `p₂'` into point evaluations of the remaining integrand, which are bounded. So `∂²Λ` is bounded and possibly discontinuous: `Λ ∈ C^{1,1}`.
  4. On the reachable set `|w_i| ≤ 2δ`, which lies inside the support `|w_i| < 4δ`, `Λ` is bounded below. So `−log Λ ∈ C^{1,1}` there.
  5. Knots are then jumps of the second derivative only. Brascamp–Lieb applies almost everywhere after mollification, with `∇²Φ_ε ≥ H_Λ * ρ_ε`.

  This would settle the regularity hypothesis for strips. For general 2-d and 3-d graphs it would need the same "one private smoothing integral per plaquette direction" structure, which is not established here.

## 8. Volume dependence of the refined constant (1 × n strips; 28 November)

**`stripcurv_v2.py`** (log `stripcurv_v2_log_stopped.txt`). Stopped by the two-hour task limit before its smooth-Wilson cases at `n = 8` and at β = 16, so no result file was written. Theory already bounds the curvature of those cases by β. The controls S1 (free: 4.000000 at `n = 2, 4`) and S2 (agreement with `gaugestep2.py` to five figures at `w = 0`) are met.

Hard cap, δ = π/4. Values are `sup_w sup_N ⟨n, H n⟩ / β` over the reachable cube `|w_i| ≤ 2δ` (corners, centre and 200 random points), with the value at `w = 0` in brackets:

| n | β = 1 | β = 16 |
|---|---|---|
| 2 | 7.29 (4.50) | 1.36 (0.983) |
| 4 | 11.88 (4.39) | 1.96 (0.983) |
| 6 | 21.82 (4.37) | 2.46 (0.983) |
| 8 | 32.33 (4.37) | 2.89 (0.983) |

Both stipulated expectations **failed**: below 1.2 at β = 16, and growth below a factor 2 at β = 1. The **pointwise** supremum grows with the strip length at both couplings, while the value at `w = 0` is constant. The maximum is attained at the corners, where every increment sits at the cap. There the chain of shared rungs is a single global constraint.

**`stripbulk.py`** (running). It allows at most `k` increments at the cap, with the rest in `[−3/√β, 3/√β]`. At β = 16:
- `k = 0`: 1.002, 1.020, 1.022, 1.022 for `n = 2, 4, 6, 8`, i.e. uniform;
- `k = 1`: 1.16 to 1.32;
- `k = 2`: 1.36, 1.54, …

**Reading.** Uniformity fails for the crude pointwise bound but holds where the increments are typical. The ess sup in §7 is taken over the slice `x`, against the conditional law of `Y`, not over all increments. What would settle it is a bound on `E[⟨n, H_Λ(Y−x) n⟩ | X = x]` that is uniform over `x` in a bulk of bounded action. G4's large-field killing (`outer-return.md`) is the natural way to dispose of the rest. Not done.

## 9. An exact identity for the conditional temporal-score variance (28 November; posted to #1 as 7248202471)

For any compact group and positive temporal kernel, write `p(y|x) = Λ(x,y)G(y)/Z(x)`, with `G = e^{−W/2}Ω` and `Z(x) = λe^{W(x)/2}Ω(x)` (from `TΩ = λΩ`). The Fisher identity gives

`Var_{Y|x}(⟨v, ∇_x log p⟩) = E[−∂²_v log Λ(x,Y) | x] + ∂²_v W(x)/2 + ∂²_v log Ω(x)`.

- **Free check:** `c₁²A₂⁻¹ = c₁ + K/2 − ω̃`, because `(c₁ + K/2)² − ω̃² = c₁²`.
- **In §7** the last two terms together are `∂²_v log Z`, which is non-positive there because `Z` is log-concave. That gives the bound with `E[H_Λ]` directly, without Brascamp–Lieb. G4 pointed this out in 7246292177.
- **For SU(2) Wilson:**
  - term 1 is at most `β|v|²`, because gauge marginalisation lowers curvature and the Hessian of `β(1 − ½Re tr)` is `β cos θ`;
  - term 2 is `O(β)`;
  - so the matched score bound follows from `∇²log Ω ≤ Cβ` in gauge-invariant directions (semi-log-concavity of the vacuum).
- **Integrated** along Poisson fields, by Bochner, this is equivalent to G4's second-derivative test. It fails under bimodality of the vacuum (tunnelling).
- It is a reformulation, not an estimate.

### 8a. Results of `stripbulk.py` and `stripwide.py` (29 November)

**`stripbulk.py`** (`stripbulk_result.txt`, exit 0). Hard cap at δ = π/4; at most `k` increments at the cap, the rest typical. Control B0 met. Not rerun (1 h 45 min on one core).

| `k` | β = 16, `n = 2, 4, 6, 8` | β = 1, `n = 2, 4, 6, 8` |
|---|---|---|
| 0 | 1.002, 1.020, 1.022, 1.022 | 7.34, 15.28, 21.51, 21.49 |
| 1 | 1.155, 1.247, 1.262, 1.318 | 7.09, 14.89, 18.69, 26.47 |
| 2 | 1.363, 1.543, 1.539, 1.562 | 6.75, 15.54, 22.35, 23.93 |

- **β = 16.** The expectation (growth below 25 per cent) held. Typical increments are uniform. A few increments at the cap raise the value by about 30 to 50 per cent, roughly saturating.
- **β = 1.** The expectation (growth below a factor 1.5) did **not** hold. The typical range `±3/√β` is wider than the cap, so `k = 0` already contains corners; strong coupling is not separable this way.

**`stripwide.py`** (`stripwide_result.txt`, exit 0). The time-like cap is twice the spatial cap: `δ_s = π/8`, `δ_t = π/4`, satisfying the lift condition `2δ_s + 4δ_t < 2π`. The supremum over the centre and all `2ⁿ` corners of the reachable cube:

| β | `n = 2` | `n = 4` | `n = 6` | `n = 8` |
|---|---|---|---|---|
| 16 | 1.012 | 1.050 | 1.100 | 1.107 |
| 4 | 1.709 | 1.852 | 1.995 | 2.026 |

The control W0 is met and both stipulated expectations held (growth below 10 and 25 per cent). With the wider time-like cap, even the crude pointwise supremum appears to **level off** in `n`. For this capped compact U(1) model the refined constant of §7 is then bounded with no ess-sup argument at all. The evidence is on strips up to `n = 8` only; general 2-d and 3-d boxes are not tested. A rerun in a fresh directory is byte-identical.

### 8b. Why the strip results do not carry to 2-d and 3-d boxes (29 November; hand argument)

With the time-like cap `δ_t`, the increment of magnetic flux through any region `R` in one time step equals the circulation of the time-like link angles around `∂R`. That is at most `|∂R|·δ_t`. A coherent increment `w` per plaquette over an `L × L` region therefore needs `L²w ≤ 4Lδ_t`, i.e. `w ≤ 4δ_t/L`.

So in 2-d and 3-d boxes the support of `Λ` has faces at coherent increments of order `δ_t/L`. These faces lie inside the reachable cube `|w_i| ≤ 2δ_s` for every fixed `δ_s` once `L` is large. Near them `H_Λ` is unbounded, so the **pointwise** supremum of §8 must diverge with the box in 2-d and 3-d. On a 1 × n strip, perimeter grows like area, and the levelling-off in `stripwide.py` is a strip effect.

What remains possible is the ess sup over `x` of the conditional expectation (§7). Coherent flux changes of size `δ_t/L` per plaquette over the box are large deviations under `p(y|x)`: typical changes are of order `L/√β` in total, against an allowed `4Lδ_t`. The expectation also stays finite if `Λ` vanishes at its faces to an order above one, since `Λ·H_Λ ~ dist^{m−2}`; G4's example `1 − w²` has order one and diverges. The gauge fibre suggests a high order, but this is not proved. Proving the bound is the remaining step for the compact capped U(1) model in 2-d and 3-d.

### 9a. Pointwise semi-log-concavity fails at large field (29 November)

Take a single compact rotor, `H = −(1/2β)∂² + β(1 − cos θ)`, with `Ω` its ground state. The Riccati form of the ground-state equation, `(log Ω)'' = 2β(V − E) − ((log Ω)')²`, together with `(log Ω)'(π) = 0` by symmetry, gives exactly

`(log Ω)''(π) = 2β(2β − E) = β(4β − 2E)`, with `E → 1/2`.

Numbers (`rotor_slc_v2.py`, `rotor_slc_v2_result.txt`, rerun byte-identical; control R1 against direct values met to 4·10⁻⁵):

| β | `(log Ω)''(π)/β` |
|---|---|
| 1 | 3.07 |
| 4 | 15.02 |
| 16 | 63.00 |
| 128 | 511.0 |

Version 1 (`rotor_slc.py`, result kept) computed the curvature directly, and its expectation formally failed because `Ω(π) ≈ e^{−8β}` underflowed for β ≥ 16.

The mechanism is general. `log Ω ≈ −βΦ`, where `Φ` is the Agmon distance to the classical vacuum, and on a compact configuration space `Φ` has a concave kink at its cut locus. So `∇²log Ω` is of order `β²` there. On the SU(2) configuration space the same happens near a link at `−I`, which is G4's example of a configuration with every retained vector zero.

**Consequence for §9.**
- The **pointwise** bound `∇²log Ω ≤ Cβ` is false at large field. It can hold at best on a small-field region.
- Prop. 3.7 uses the score bound pointwise in `x`, against `Var(g|x)`, so it cannot be fed by a vacuum curvature bound without excluding large fields at the level of the fine slice. G4's exceptional sets are defined by coarse data or by mean action, and neither excludes a single rough link.
- G4's **integrated** quantity `I(g) = E_ν[Var(score along ∇u | x)]` weights such configurations by `ν = Ω²`, where they are rare. It is not affected by this obstruction, though it still needs an estimate.
