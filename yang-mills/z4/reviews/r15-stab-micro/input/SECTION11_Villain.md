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
2. `H²(T³; ℤ) = ℤ³` has no torsion. So every such `j` is uniquely `d₂ᵀφ + Σ_λ w_λP_λ`, with `φ ∈ ℤ^V/ℤ·1`, `w ∈ ℤ³`, and `P_λ` the plaquettes orthogonal to `λ` in the plane `x_λ = 0`. Control V0 of the program checks this parametrisation against a direct filter.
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

