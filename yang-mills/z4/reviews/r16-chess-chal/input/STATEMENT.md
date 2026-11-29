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
1. **Reflection positivity through planes of sites.** Let `θ` be the reflection through a lattice plane `x_μ = a`, acting on links with the orientation of links normal to the plane reversed. Every plaquette lies in one closed half-space. Write the action as `S = S₊ + S₋ + S₀`, where:
   - `S₊` collects the plaquettes with a link strictly on the positive side;
   - `S₀` collects those in the plane;
   - `S₋ = θS₊`.

   For `F` depending on the links of the closed positive half,
   `⟨F · θF̄⟩ = Z⁻¹ ∫ dU₀ e^{−S₀} |∫ dU₊ e^{−S₊} F|² ≥ 0`.
   No plaquette crosses the plane, so this needs nothing about the Wilson weight beyond reflection invariance. (Reflection positivity through planes *between* sites, due to Osterwalder and Seiler, is not used.)
2. **Chessboard estimate.** With all sides even, the reflections through all planes of sites generate a group that maps the unit cube `B = [0,1]³` onto each of the `V` unit cubes of the torus. For a bounded `f ≥ 0` depending only on the links of the closed cube `B`, the chessboard estimate gives `⟨f⟩ ≤ ⟨Π_{t} f^{(t)}⟩^{1/V}`. Here `f^{(t)}` is the image of `f` under the reflections taking `B` to the cube `t`, and the product runs over all `V` cubes. This is the standard consequence of step 1 by iterated Cauchy–Schwarz (Fröhlich, Israel, Lieb and Simon 1978; Biskup's lecture notes, arXiv:math-ph/0610025), cited and not reread. Those sources state it in the setting of spin systems; neither was reread for this note. The application to link variables with site reflections uses only step 1 and the same iteration, which is not written out here.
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
- **The threshold may shrink.** With `η_N = Kγ log N/N`, `βη_N/2 = 2K log N`, so the bound on `p_{2n}` is at most `C″ N^{3 + 9/2 − 2K}`, with `C″` depending on `γ` and `τ`. This tends to 0 for `K > 15/4`. So with probability tending to 1, every plaquette has `s_p ≤ 4γ log N/N`.
- **Reduction of Hypothesis Z.** Let `Z^{sm}(n)` be the partition function restricted to `{s_p < η` for every `p}`. Then `Z^{sm}(n) = Z(n)(1 − p_n)` and

  `1 + R = (1 + R^{sm}) · (1 − p_{2n})/(1 − p_n)²` (`LargeField.ratio_identity`).

  So `R` and `R^{sm}` differ by factors that tend to 1 along the refinement (`LargeField.ratio_bounds`). Hypothesis Z for SU(2) in 2+1 dimensions is therefore equivalent, up to these factors, to Hypothesis Z for the small-field partition functions, with a threshold `η_N → 0`.

**What this does not do, and why 3+1 is different.**
- *Small fields remain.* The small-field problem is untouched: a weakly coupled, super-renormalizable theory near the flat connections of the torus, with their moduli (the torons). By Proposition G.17 it would suffice to compare `Z^{sm}` with a reference made of a Gaussian part around the flat connections and an effective dynamics of the torons, with a remainder small per unit of time. That is the remaining open problem for 2+1. It is a small-field problem only, which is the regime where constructive bounds are usual.
- *In 3+1 dimensions the argument gives nothing at matched coupling.* There `β = (11/(3π²)) log N + const` grows only logarithmically. The same bound per plaquette is `e^{−βη/4}` times a power of `β` (four sharing blocks, `4V` links). Against `6V ∝ N⁴` plaquettes it never drops below 1: version 2 found no `N ≤ 10¹²` with a bound below 1 even at `η = 2`. This is a statement about this argument, not a proof that rough plaquettes occur.

