# B. MathePhysics, *4D_Wilson_Loop_RG*: audit notes

Pinned at commit `7769fdb3d080bc65e392ffd315bf9f4726ec1c7a` (27 November 2026). Main manuscript: *The Continuum Limit of the Correlation Functions of Wilson Loops in Four-Dimensional Lattice Yang–Mills Theory*, 295 pages.

**Read so far:** §1 (all statements); §8.1 (Theorem 8.1); §11 up to Proposition 11.5 (exponent difference, classical depth, direct bounds, frozen differences); §12.5 (non-vanishing); §14 (notes on Bałaban's papers); the README and the infinite-volume draft's §1.
**Read later the same day:** §§12.1–12.4 (lattice reflection positivity, normalisation covariance, the proof of Cor. 1.8); Def. 7.15, Prop. 7.16; Theorem 1.9 and §13.9.
**Not read:** §§2–6, §7 apart from 7.15–7.16, §9, §10, the rest of §11, §13.1–13.8, the supplement (`BALABAN_SUPPLEMENT`), the 905-page `BALABAN_CORE`.

## What the theorem is (Theorem 1.5, with Corollaries 1.7, 1.8, Prop. 12.6, Theorem 1.9)

- **Setting.** A compact connected simple group on a 4-d torus of period `T = 2L^{m_T}u`. The bare coupling `g₀(K, ḡ)` is fixed so that the running coupling at the unit scale `u` equals a small `ḡ`; by (1.3), `g₀⁻² = ḡ⁻² + O(K)`.
- **Observables.** Finite ensembles of vertex-disjoint, self-avoiding lattice loops at a level `q ≥ q♯(c_C, ḡ)` with chord–arc constant at most `Λ*`, each with an irreducible character.
- **Renormalisation.** The expectation is divided, per loop, by a product of step factors `κ_k`. Each `log κ_k` is a perimeter term plus a term per corner, with coefficients that depend on the step and the character but **not on the loop** (§1.3, Def. 7.15).
- **Claims.**
  - The quotient `W_K(C)` is bounded uniformly in `K` and converges along `ε_K = uL^{−K}`.
  - The limits are reflection positive for loops of small diameter that do not wind.
  - They do not vanish if `Σ_i (P_q(C_i)² + P/r) ≤ ℓ(c_C, ḡ)`.
  - They are not the functions of any abelian Gaussian charge model.

## Findings

| # | Kind | Location | Finding |
|---|---|---|---|
| B1 | consistent | §1.3, Def. 7.15 | The counterterms are genuine: the coefficients are fixed per step and per character, independently of the loop, so the limit is not normalised away. A change of level is a finite renormalisation, (1.12). |
| B2 | scope | Prop. 12.6 | Non-vanishing is proved only for loops shorter than a bound `ℓ(c, ḡ)` (which grows as `ḡ → 0`) and of small diameter. For long loops the limits may vanish; this is not excluded. |
| B3 | scope | Cor. 1.7(iv), §12.3 | Covariance under exchange of axes is not established for general ensembles, because the normalisation is not shown to be covariant. The infinite-volume draft averages over permutations of the axes instead. |
| B4 | scope | Thm. 8.7, Prop. 8.4 | The uniform bound grows exponentially with the volume, through `e^{2C_K}` with `C_K ∝ N_q⁴(1 + log g_K⁻¹)`. This is acceptable on a fixed torus. The infinite-volume draft replaces it by a chessboard estimate. |
| B5 | consistent (checked) | (11.6), (11.7) and the line after | **Summability.** The R-term tail is `C(1 + m)^{1−κ₀/2}`, taken at age `m_K = ⌊K^{1/2}⌋` with `κ₀ ≥ 13`. That is `O(K^{−2.75})`, summable. The extra-step term is `O(K^{−κ₀/2}) = O(K^{−6.5})`. The age-decay term `L^{−βm}` is geometric. I reproduced the exponents. Confirmed against the LaTeX source (`eq:old-tail`, and the line before `eq:stopping-differences`), where `μ_K = K^{3−κ₀/2}ℓ_K` is also summable for `κ₀ ≥ 13`. |
| B6 | consistent | Thm. 8.1 | The convex-combination identity has non-negative weights `w_ℓ = Z_ℓ / Σ Z_ℓ'`. The leading term integrates a `K`-independent observable against a measure on a fixed space. The structure is sound; the remainder bound was not checked. |
| B7 | **gap (inherited, disclosed)** | §14 | The proof uses **as printed** several statements that Bałaban only sketched or deferred, including: the generalisation of the exponentiated cluster expansion to terms with large-field regions ("not written out"); the containment of configurations in the shrinking analyticity domains ("given without a computation"); the R-operation domain statement (proof "almost exactly the same", not repeated); and the walk-factor bounds (given "rather briefly", "up to powers of constants"). Theorem 1.5 is therefore **conditional on those printed statements**. The authors say so. |
| B8 | consistent | §12.5 | Non-vanishing rests on the background at the stopping scale being nearly flat on the small-field term, with Lemma 12.7 bounding the holonomy. The lemma's proof (axial transport, telescoping over a strip) is correct as read. |
| B9 | scope (stated) | README, infinite-volume draft | No mass gap; finite volume; the infinite-volume limit is only subsequential. |
| B10 | **withdrawn (my error)** | (12.18); Prop. 12.3 | First recorded as a gap: (12.18) seemed to need `κ(θD̄_b) = conj κ_b`, while Prop. 12.3 seemed to give `κ_b`. **That reading came from the PDF text extraction, which dropped the overlines.** The LaTeX source (`Continuum Limit Manuscripts/WILSON_LOOPS_CONTINUUM_LIMIT.tex`, Prop. `prop:reflection-normalisation`) reads `κ(C, χ̄) = conj κ(C, χ)` and `κ(θ_{µ,a}C, χ̄) = conj κ(C, χ)`. With the conjugates, (12.18) is correct and Cor. 1.8 needs no reality of `κ`. The authors' remark that the coefficients are not shown to be real does not matter here. **Lesson: check every sign, bar or conjugation against the source, not the extracted text.** |
| B11 | scope (stated in the text) | Thm. 1.9, after the statement | "Not Gaussian" is proved against **abelian** Gaussian charge models only: `Y(W) ≥ c_O ḡ²` with `Y = 0` for every abelian model. The authors note that the test is silent on Gaussian fields with Lie-algebra values and path-ordered holonomies, which agree with Yang–Mills to second order. Non-triviality beyond second order is not established. The test uses moduli `log|W|`, so it avoids B10. |

## Against our framework (the stipulated continuum)

Stipulate their continuum: finite-volume Schwinger functions of renormalised loops, reflection positive.
1. **Reconstruction.** Reflection positivity of loop functions (Cor. 1.8) gives, by Osterwalder–Schrader reconstruction, a Hilbert space and a positive transfer for the **algebra generated by small non-winding loops in a half-torus**. Our `P₁` observable (twice-averaged transported field strengths) is not in that algebra as stated. Small loops of side `a₀` are the natural substitutes; identifying the two needs the `a₀ → 0` behaviour of loop functions, which is not part of their theorem.
2. **Statement (ii) of Prop. 5.9 in their language** would be decay of connected loop correlations in Euclidean time, uniformly. Their own two-loop decay result is **partial**: their bound keeps terms that do not depend on the separation (README, "Decay of connected two-loop correlations"). So their construction does **not** supply (ii). This is consistent with G4's finding that (ii) inside the bulk is open.
3. **Statement (i)** has no counterpart in their work, which has no transfer operator and no spectral quantity.
4. **Large fields** are paid for extensively (B4). This independently supports PATHS §14 (rough configurations are typical).
5. **Coupling.** (1.3) gives `β = 2/g₀² ∝ log(1/ε)`, consistent with Remark 3.5 of our paper.

**Disposition so far.** No defect found in what was read (B10 was withdrawn: an artefact of text extraction). The rest of what was read is sound or correctly scoped. The main reservation is B7, which the authors disclose. Nothing in it bears directly on (i) or (ii). It is a plausible candidate for "the same theory" in a finite box. Linking it to our transfer-operator statements would need the loop algebra and the `P₁` algebra to be identified.
