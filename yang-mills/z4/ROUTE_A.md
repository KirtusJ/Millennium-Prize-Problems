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
