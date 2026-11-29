# C. Mihajlovic, arXiv:2611.11534v1: audit notes

*SU(2) Yang–Mills: Spectral Bounds, Vacuum Concentration, and Criteria for the Continuum Limit*, v1 of 8 November 2026 (document "Version 5", dated 5 November), 414 pages, single author.

**Read:** abstract, §1 (results table and the continuum conclusion), §24 (finite-box gap), §35.1–35.3 (collective criteria), §46 (block criterion and the obstruction to naive blocking), §§51–53 (spectral passage and counterexamples).
**Not read:** the rest. Among what is not read are the strong-coupling sections §§5–12 (attributed by the author to Bhattacharjee–Bhattacharya) and the numerical sections.

## What it is

A broad and carefully scoped programme document. Its stated results are finite-cutoff or conditional:
- full-complement finite-box gaps;
- strong-coupling comparison (β_W < 1/3, attributed);
- subsequential infinite-volume dynamics at fixed spatial cutoff;
- vacuum-concentration bounds;
- conditional criteria for passing a gap to a constructed continuum.

The abstract and §1 state plainly that no four-dimensional continuum construction and no continuum gap is established.

## Findings

| # | Kind | Location | Finding |
|---|---|---|---|
| C1 | consistent (checked in full) | Thm. 24.1, Lemma 24.2 | The finite-box bound `K ≥ (3s/8a)(π/16)^{3L³}e^{−48πL³/s}(I − |h⟩⟨h|)`. I re-derived every step: the radius-2 three-sphere normalisation; `lim u^{3/2}k_u(e) = 2√π`; the Li–Yau lower bound `2√π τ^{−3/2}e^{−π²/τ}`; the upper bound `e^{1/4}(2√π + 4/e) ≈ 6.44 < 8`; the Feynman–Kac sandwich with `tV_max = 16Nτ/s²`; the optimum `τ = πs/4`; the Poincaré constant `4/3`; and the ground-state transform. Correct. The author states that the bound vanishes as the cutoff is removed. |
| C2 | consistent (checked) | Lemma 35.1, Thm. 35.2 | Two-projection angle estimate and weighted collective criterion: `PQ − R = P'Q'`, `S² ≤ (1+c)S`, `G² ≥ ρG`. Correct. The volume-uniform seed `γ_B = (3/4)R(g)^{−2|B|}` with `R(g) = (5/3)e^{256/g⁴}` is exponentially small at weak coupling; the author says it is not collective. |
| C3 | consistent (checked) | §46, Lemmas PB.1–PB.2, Thm. PB.4, Thm. PB.6 | Dobrushin-type block criterion with path-length decay `q^d/(1−q)`, the physical rate `m_block = −log q/(2ℓ)`, and the exact obstruction to whole-block total variation (`Z(β) = 2I₁(β)/β` checked). Agrees with G4's finding (#1, 7245958280) that single-link Dobrushin influence cannot certify (ii) at the matched sides. |
| C4 | consistent (checked) | Thm. 51.2, Cor. 51.3, Prop. 51.4, Thm. 52.1, §53 | Spectral passage from lattice rates `δ_k/a_k ≥ M` to a constructed continuum, with the order of limits explicit. I checked the counterexample of §53.2 by hand: correlations `¼ = e^{−2t*}` on a total list while the gap is 1; mixed matrix eigenvalues `±1/6`. This is the counterpart of our Theorem 1.1 and Prop. 4.2, reached independently. |
| C5 | editorial | §51 (after Cor. 51.3) | "the raw correlation inequality written in the question": a drafting residue from a prompt. It does not affect the mathematics. |
| C6 | scope (stated) | abstract, §1.3 | No continuum construction and no continuum gap. Strong-coupling results do not control the weak-coupling direction, as the author says. |

## Against our framework

1. **Theorem 1.1 and Prop. 4.2 of our paper** and C's Theorem 51.2 and Corollary 51.3 are the same kind of statement, reached independently. C's §53.3 makes a point that bears on our Prop. 5.9: a uniform gap of the **whole** cutoff space is sufficient but not necessary for a gap of a constructed limit, because states may decouple. Our Prop. 5.9 is an equivalence for the lattice gap in a box, not for a continuum gap. Our paper should say that this route is sufficient, and may be stronger than needed, for the continuum. (Check whether it does: SYNTHESIS.)
2. **The coarse-to-fine decomposition.** C's §35 is a variance-factorisation (Schur / projection-angle) approach on link blocks, on `L²(ν)` with the true vacuum `ν = h²`. Our (i) and (ii) use one coarse projection and the transfer; G4's mixing criterion uses angles between retained shapes and residuals. The three are versions of the same subspace-angle idea. None of the three has the weak-coupling input.
3. **Ground-state oscillation per link.** C's Thm. 28.1, quoted in §1.2, gives `max_{U_e} h / min_{U_e} h ≤ (4/√π)e^{16π/s}`, i.e. `O(β)` in `log h` along one link. This is consistent with `log Ω ≈ −βΦ` in our NOTE §9a. Curvature and oscillation are different quantities: §9a is about the former.
4. Nothing in C contradicts a statement of ours. Nothing in C supplies (i) or (ii) at weak coupling.
