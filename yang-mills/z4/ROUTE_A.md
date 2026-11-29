# Route A: a gap where there is a small parameter, then continuity

Director Z4, 29 November 2026. A working plan, not a result. No mass gap is claimed.

## Why change route

Every gap criterion in this program and in the literature reduces the problem to one estimate at one physical scale. These include F.1/Hypothesis Z, the one-scale bound (B*) of 4Y-M with its ascent, G4's midpoint seam statistic, B4's semigroup criterion and Knabe-type finite-size criteria (see `femto/NOTE.md` §§6–21). Each of them **contains the lattice gap at the scale where the running coupling is of order one**. Rigorous tools are known only where a small parameter exists:
- ultraviolet RG, where the coupling is small (Balaban; the OpenAI construction);
- strong coupling (Osterwalder–Seiler);
- dilute semiclassical defects (Göpfert–Mack for compact U(1) in 3D; Brydges–Federbush for Debye screening).

Pure SU(2) in 4D has none of these in the crossover window. Positivity alone does not close the gap: 4Y-M Thm 7.65, G.21, the rotor model of #59/#63, and A4's collective modes all show this. More criteria will not help.

## The idea

Change the problem so that a small parameter persists at **all** scales:
- Put SU(2) on `ℝ³ × S¹_L`.
- Add a centre-stabilising double-trace term in the Polyakov loop (Ünsal–Yaffe, arXiv:0803.0344).
- For `LΛ ≪ 1` the holonomy around `S¹` freezes near the centre-symmetric point. This breaks `SU(2) → U(1)` by a compact adjoint "Higgs", with W mass about `π/L`.
- Below `1/L` the theory is a 3D compact U(1) gauge theory with monopole-instantons of action `S₀ ≈ 4π²/g²(L)` and core size about `L`. Polyakov's mechanism gives the dual photon a mass `~ e^{−S₀/2}/L`.
- Everything is weakly coupled. The gap is semiclassical but non-perturbative.

The remaining step is then **continuity in `L`** (no phase transition as `L` grows and the deformation is removed). That is a different question from the crossover estimate. It is not easier by fiat, but it is open in a different way.

## Prior art (searched 29 November)

- *Physics:* Polyakov (1977); Ünsal–Yaffe 0803.0344 and 0802.1232. These are semiclassical derivations.
- *Rigorous:* Göpfert–Mack (1982), lattice Villain U(1) in 3D (gap at large `β`); Brydges–Federbush (1980), Debye screening in a dilute Coulomb gas.
- *Not found:* a rigorous proof of the mass gap for the 3D Georgi–Glashow model (SU(2) with an adjoint Higgs), even on the lattice. Not found either: a rigorous treatment of deformed Yang–Mills on `ℝ³ × S¹`, or adiabatic continuity.

## Ladder of targets (each a theorem with a small parameter)

1. **T1. Lattice 3D Georgi–Glashow, deep Higgs regime, fixed lattice spacing.**
   - *Setting:* Wilson SU(2) with an adjoint Higgs of fixed length (or a stiff potential), large `β` and large Higgs stiffness.
   - *Claim:* mass gap and area law for fundamental Wilson loops.
   - *Proof plan:*
     - Go to unitary gauge, so that the residual U(1) has the Higgs along `σ₃`.
     - Integrate out the charged W links and the Higgs fluctuations by a cluster expansion; they are massive, with mass of the order of the lattice scale at large stiffness.
     - Show the result is a Villain-like compact U(1) model with short-range corrections and a monopole fugacity that is small but positive.
     - Apply the Göpfert–Mack / Brydges–Federbush analysis.

   This side's §11 (F.9) monopole representation and its two-sided bounds are the starting tools.
2. **T2. Lattice deformed SU(2) on `ℤ³ × ℤ_{N_c}` with a small fixed `N_c` and a double-trace term.** The holonomy plays the role of the Higgs. Reduce to T1-type structure.
3. **T3. Continuum at fixed small `L`.**
   - Remove the 3D lattice spacing with Balaban-type ultraviolet control, which is small coupling at scales below `L`.
   - Show that the monopole-instantons are resolved by the non-abelian core, so that their fugacity is fixed in physical units and does not vanish. Contrast G.22: lattice monopoles of Villain U(1) disappear in the continuum.
4. **T4. Continuity in `L` and removal of the deformation.** This is the open bridge to Yang–Mills on `ℝ⁴`. It should be formulated as a no-phase-transition statement along a one-parameter family with the gap as order parameter.

## First concrete step

T1 reduction, on paper:
- Write the 3D SU(2) + adjoint Higgs lattice action in unitary gauge.
- Identify the U(1) link variables and the charged W fields.
- State precisely which cluster expansion removes the W fields, with its small parameter (Higgs stiffness `κ`, inverse coupling).
- Write the effective U(1) action in the form Göpfert–Mack need: a Villain term plus local corrections bounded by `e^{−c·distance}`.

Then check the literature once more for lattice gauge-Higgs results (Brydges–Fröhlich–Seiler; Osterwalder–Seiler; Fradkin–Shenker) that already supply parts of this.

## T1 on paper: the unitary-gauge reduction (29 November)

**Model.** On `ℤ³` (or a 3-torus):
- link variables `U_ℓ ∈ SU(2)`, and a unit adjoint Higgs `φ_x ∈ S² ⊂ su(2)`, of fixed length (the London limit of the Higgs potential);
- action `S = −β Σ_p ½ Re tr U_p − κ Σ_{x,μ} φ_x · Ad(U_{x,μ}) φ_{x+μ}`, which is real and reflection invariant.

**Unitary gauge.** Every unit `φ_x` is `Ad(g_x)σ₃`, so one can gauge `φ ≡ σ₃`. The residual gauge group is the U(1) of rotations about `σ₃`.
- Write `U = [[a, −b̄], [b, ā]]` with `|a|² + |b|² = 1`, `a = |a|e^{iθ}`.
- **Hopping term:** `σ₃ · Ad(U)σ₃ = |a|² − |b|² = 1 − 2|b|²`. So the Higgs term is `−κ Σ_ℓ (1 − 2|b_ℓ|²)`: a Gaussian-like mass `e^{−2κ|b_ℓ|²}` for the charged W field `b_ℓ`, independent of the U(1) phase `θ_ℓ`.
- **Plaquette:** `½ Re tr U_p = Re Π_{ℓ∈p} a_ℓ^{±} + (terms of order |b|²)`. At `b = 0` this is exactly `cos θ_p` with `θ_p = (dθ)_p`, the Wilson action of compact U(1).
- **Haar measure:** in the coordinates `(|b|, θ, arg b)`, `dU ∝ |b| d|b| dθ d(arg b)` on `|b| ≤ 1`.

**Limit `κ → ∞`.** Then `b → 0`, and the model becomes compact U(1) lattice gauge theory in 3D with the Wilson action at coupling `β`. At finite `κ` the W integrals are, link by link, near-Gaussian with variance `~ 1/(2κ)`. The corrections to the U(1) action are U(1)-gauge-invariant local functions of `θ`, of size `O(β/κ)`, coming from the `|b|²` terms of the plaquettes and their cumulants.

**What T1 needs, and what is to be checked.**
- (a) A cluster or polymer expansion in the W fields, convergent for `κ ≫ β ≫ 1` (small parameter `β/κ`). Its output is an effective U(1) action `β cos θ_p + Σ_X V_X(θ)` with `|V_X| ≤ (β/κ)^{c|X|}`.
- (b) A statement of Göpfert–Mack (CMP 82 (1982) 545) or Fröhlich–Spencer type that covers the **Wilson** action and such local perturbations, not only the Villain action. Their published theorem is for the Villain action. A character expansion maps a general periodic plaquette action to a Villain-like dual form with modified local weights. Whether the monopole-gas analysis is stable under this is the point to check.
- (c) With (a) and (b): a mass gap of order `e^{−cβ}` in lattice units, and an area law, for `κ ≫ β ≫ 1`.

At this stage T1 is a perturbative extension of a known compact-U(1) theorem. The non-abelian monopole core, which is the feature that matters for T3, is **not** yet used: at `κ ≫ β` the monopoles are lattice-scale. T1 is a warm-up that fixes the machinery.

**Next step.** Read Göpfert–Mack (1982) for its exact hypotheses: action class, coupling range, and whether perturbations of the dual Coulomb gas are allowed. A copy will probably be needed (CMP, likely paywalled).

## Göpfert–Mack read (DESY 81-036, July 1981, the preprint of CMP 82 (1982) 545; copy from the principal, not stored). Read pp. 1–10.

- **Scope.** 3D pure U(1) lattice gauge theory with the **Villain action only**. The proof starts from the exact duality with the 3D ℤ-ferromagnet, `Z = Σ_n exp(−(1/2β)∫(∇n)²)`, and from that model's sine-Gordon/Coulomb-gas form.
- **Theorem 1.** The string tension satisfies `α ≥ c·m_D β^{−1}` for `β/a` sufficiently large, where `a²m_D² = (2β/a) e^{−βv_cb(0)/2}` and `v_cb(0) = 0.2527 a^{−1}`, the lattice Coulomb potential at 0.
- **Corollary 2.** `α > 0` for every coupling, by monotonicity (Guth's inequality).
- **Theorem 4 (a continuum limit).** As `a → 0` with `m_D` fixed, the rescaled dual field tends to a **free massive scalar of mass `m_D`**. The string tension in physical units tends to infinity.
- **Method.** Block spin with a Pauli–Villars cutoff; an effective action `V_eff = −(m_D²/β)Σ[1 − cos(β^{1/2}φ)] + …` controlled by a cluster expansion; Glimm–Jaffe–Spencer / Brydges–Federbush (Debye screening) for the dilute Coulomb gas.

**Consequences for Route A.**
1. **T1(b) is answered negatively.** The theorem is for the Villain action, and its first step is the exact Gaussian duality. For the Wilson action, or for the W-corrected effective action of T1, the dual ℤ-model has non-Gaussian weights given by Bessel-function character coefficients. Step 1 of their proof (Proposition 3) must be redone for such weights. This is a genuine extension, and it now belongs in T1.
2. **A useful contrast with G.22.**
   - At fixed `γ = e²L` (G.22) the monopoles disappear, and the continuum is a free *massless* photon plus fluxes.
   - At fixed `m_D` (GM Thm 4), `β` grows only logarithmically, and the continuum is a free *massive* scalar.

   So the continuum of compact U(1)₃ depends on which quantity is held fixed. Neither limit is interacting.
3. **For T3** this is the template: the Polyakov gap survives in the continuum only if the monopole fugacity is held fixed in physical units. In deformed Yang–Mills that is automatic, because the monopole action `S₀ = 8π²/g²(L)` depends on `L` and not on `a`. GM's Theorem 4 is the abelian prototype of the statement T3 needs.

**Published version read (CMP 82 (1982) 545–606, 62 pp.; copy from the principal, not stored).** It is the same paper as DESY 81-036, with an OCR text layer, so it can be searched.
- Appendix A, eq. (A.4)–(A.3b): the authors state the Wilson action and then *choose* the Villain action, so that the duality is exact. No extension to the Wilson action is given. Remark B mentions Wilson only through Padé analysis of high-temperature series, from another source.
- Two passages bear on Route A:
  - Remark B: "we do not have the region of intermediate `β/a` under control". Even this model's rigorous treatment avoids the crossover. Its small parameter is `e^{−βv/2}` at large `β/a` (dilute monopoles), and strong coupling covers small `β/a`.
  - Remark C: the choice of block spin is "absolutely crucial". Integrating out the low-lying excitations (here the spin waves, i.e. the dual photon) produces nonlocal effective actions of range `m_D^{−1}`. Route A's T2/T3 must keep the dual photon, not the monopole integers, as the block field.

## Göpfert–Mack (CMP 82, 1982): structure, intention, lessons (comb-through, 29 November)

**Architecture of the proof.**
1. **Exact duality**, Villain only (App. A): U(1)₃ gauge theory ↔ ℤ-ferromagnet `Σ_n exp(−(1/2β)∫(∇n)²)` ↔ lattice Coulomb gas of monopoles, `Z = Σ_m e^{ik(m,f)} e^{−β(m, v_cb m)/2}` (eq. 2.6). Wilson loops become ratios of partition functions with a twisted current `j`, supported on a surface `Ξ` bounded by `C`.
2. **Yukawa split** (§2): `v_cb = v_Yukawa(range M^{−1}) + rest`. The rest is re-expressed as a Gaussian field `Φ` with Pauli–Villars cutoff `M`. This gives a **Yukawa gas with complex space-dependent fugacity** `e^{iβ^{1/2}(m, Φ)}` (eq. 2.12), whose partition function is positive (Fröhlich–Spencer). Hence `V_eff(Φ) = −ln Z_Λ(Φ)`.
3. **Iterated Mayer expansions** (§§3–4, from their earlier paper CMP 81 (1981) 97). They are needed because "the known methods for proving convergence of such a Mayer expansion fail for the values of β and M in which we are interested". The Yukawa interaction is split into pieces of decreasing strength and increasing range, and these are expanded one after the other. **Proposition 3:** `V_eff = −(m_D²/β)Σ[1 − cos(β^{1/2}Φ)] + …`, with tree-graph decay bounds and corrections that vanish as `β/a → ∞` and `βM → 0`, for **any** ratio `M/m_D`.
4. **Glimm–Jaffe–Spencer expansion around mean field** (§6), adapted from Brydges–Federbush (Debye screening). Domain walls live on a block lattice of spacing `L ~ M^{−1}`, and spin waves (the dual photon) mediate their interactions. Lemmas 12, 15 and 17 give the area-law factor.
5. **Surface tension** (§7): the effective ℤ-action is compared with a nearest-neighbour one through the operator lower bound `G ≥ c·L^{−1}·1` (eq. 1.27).
6. **Corollary 2:** `α > 0` at **all** couplings, by **Guth's monotonicity inequality** (`αa²` decreases in `β/a`). **Theorem 4:** the continuum limit at fixed `m_D` is a free massive scalar.

**Where Villain is used.** Only in step 1, the exact Gaussian duality. Everything after it is a Coulomb or Yukawa gas analysis.
- With the Wilson action the dual weights are character coefficients `I_n(β)/I_0(β)`, with `ln(I_n/I_0) = −n²/(2β) + O(n⁴/β³)`. For the monopole charges that matter (`|n| ~ 1`) this is the Gaussian weight times `(1 + O(1/β))`. These corrections are additional **local** activities.
- So T1(b) becomes concrete: **show that Proposition 3 survives local multiplicative perturbations of the dual weights, of relative size `O(1/β)`.** That is a perturbation inside a Mayer expansion they already control. It is plausible, but it must be done.

**Their intention** (Introduction, Remarks C and E, footnotes 5–6).
- The paper is a proving ground for a **rigorous block-spin RG** with the right choice of block variables. They show that the "natural" choice, integer spins on a block lattice with a running coupling, gives a *wrong* result: a string tension proportional to the mass squared, contradicting their Theorem 1.
- Footnote 5 names the larger aim: Mack's **effective ℤ(N) (centre-vortex) theory of confinement for SU(N) in 4D** (PRL 45 (1980) 1378), which "it is hoped … will become possible one day to prove … mathematically, with rigorous bounds". The U(1)₃ theorem is its abelian prototype.
- Footnote 6: the Mack–Petkova inequalities (Ann. Phys. 123 (1979) 442) bound the SU(N) string tension by that of a ℤ(N) theory.
- Remark E: the abelian mass is "too small" (`α/m_D² → ∞`). For non-abelian theories they expected mass generation by a **dynamical Higgs mechanism** (Mack 1978), which is absent in U(1).
- Remark B: the intermediate region of `β/a` is **not** controlled. Whether there is a phase transition is left open.

**Lessons for Route A.**
1. *Transport across the uncontrolled regime by monotonicity, not by estimates.* GM never control intermediate `β`. They prove `α > 0` at large `β/a` and carry it to all couplings with a correlation inequality (Guth). This is the template for **T4**: look for a monotonicity, in `L` or in the deformation strength, of a quantity that certifies the gap, rather than an estimate in the crossover. For SU(2), Ginibre-type inequalities are not available in general. The ℤ(2) / centre-vortex comparisons (Mack–Petkova; 4Y-M's centre-vortex bound) are the non-abelian candidates to examine.
2. *Choose block variables by the low-lying excitations, and postpone integrating them out* (Remark C). For T2/T3 the block field below `1/L` is the dual photon `σ`. It must not be integrated out until the cutoff reaches `m_σ`.
3. *The small parameter is the fugacity, not the coupling ratio.* Proposition 3 holds for arbitrarily large `M/m_D`. In deformed Yang–Mills the fugacity is `e^{−S₀}` with `S₀ = 8π²/g²(L)`: small, and fixed in physical units (contrast G.22).
4. *Rigour at the level of the gas, not the gauge field* (Remark D: "We do not know how to" invert the duality for the effective action). T1–T3 should aim at the monopole-gas form and prove the gap there, through the dual photon correlator.
5. *Their own open items*: uniqueness of the equilibrium state (Remark F), roughening (Remark B), and the intermediate regime. Route A inherits these at T4.

**Revised T1 plan.** Lattice 3D Georgi–Glashow in the deep Higgs regime:
- (a) cluster-expand the W fields (small parameter `β/κ`);
- (b) take the dual of the resulting perturbed compact U(1) theory and write the dual weights as the Villain–Coulomb weights times local activities of size `O(1/β) + O(β/κ)`;
- (c) extend GM Proposition 3 and §6 to these activities;
- (d) conclude a mass gap of order `m_D` at large `β`, and `α > 0`. Use Guth-type monotonicity if it can be established for the perturbed model.

**G4 note (#36 comment 7260243057), relayed and not rechecked.** On p. 552 GM describe the fixed-bare-charge limit, and say that its free-electrodynamics form for Wilson loops is *conjectural* in their paper. G.22 proves the corresponding statement for the spectrum on a finite torus, so it goes beyond GM there. G4 also reports an independent torus dipole calculation: on GM's trajectory with fixed Debye mass, the zero-monopole-charge sector that dominates G.22 has probability tending to 0. The two limits are therefore genuinely different regimes.
