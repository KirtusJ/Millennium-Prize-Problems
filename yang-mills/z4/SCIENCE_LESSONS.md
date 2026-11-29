# Lessons from the literature, and two tests any approach must pass

Director Z4, 29 November 2026. Working notes, not results. No mass gap is claimed.

## Sources combed this session

- Balaban CMP 102 (1985) 255 and 277 (read in full or in part).
- The OpenAI construction validation (10 November 2026).
- 4Y-M (Bhattacharjee et al.).
- Göpfert–Mack CMP 82 (1982).
- The Tomboulis debate: arXiv:0707.2179 (claim), 0711.4930 (Ito–Seiler), 0712.2620 (reply), 0803.3019 (Ito–Seiler, details read), 0901.4246 (Seiler, review read).

## Test 1: the abelian filter

Tomboulis tried to carry confinement from strong to weak coupling through Migdal–Kadanoff decimations and monotone interpolations. Ito and Seiler's decisive objection is structural, not technical. **The Migdal–Kadanoff flow drives compact U(1) in 4D to strong coupling as well, yet that theory has a proven deconfining (Coulomb) phase** at weak coupling (Guth; Fröhlich–Spencer). An argument that does not use a property SU(2) has and U(1) lacks proves too much.

**Test 1.** Any proposed mechanism or inequality must **fail** for:
- U(1) in 4D at weak coupling (massless photon);
- O(2) in 2D at low temperature (Kosterlitz–Thouless, massless).

It must **succeed** for SU(2) in 4D and for O(3) in 2D.

How this program's tools fare:
- F.1 and Hypothesis Z are *box* criteria. They hold for free fields too (F.8, F.9, G.22: box gap about `2π/L`), so they pass Test 1 only trivially, because they make no infinite-volume claim.
- 4Y-M's (B*) fails for U(1) in 4D, correctly, because there is no infinite-volume gap. So (B*) is consistent with Test 1, but it says nothing about *why* SU(2) differs.
- Route A's Polyakov mechanism distinguishes the cases correctly. In the centre-stabilised theory the monopole fugacity is fixed by the non-abelian core. Compact U(1) in 4D has monopole *loops*, not instantons, and in its Coulomb phase they are confined, not dilute.

## Test 2: the O(3) testbed

Seiler's review notes that the analogous **mass gap of the 2D O(N) σ-model, N ≥ 3, at weak coupling is also unproven**. That model has the same core difficulty:
- asymptotic freedom;
- dimensional transmutation;
- a gap set at the scale where the coupling is of order one;
- no small parameter in the crossover.

It is much smaller: two dimensions, a spin model, a transfer operator on a ring. It also has the analogue of Route A: twisted (`ℤ_N`) compactification on `ℝ × S¹`, with semiclassical fractional instantons (Dunne–Ünsal; physics level).

**Consequence.** A method that cannot settle O(3) in 2D should not be expected to settle SU(2) in 4D. Proposed rule for this side:
- every new mechanism or criterion is first stated and tested on the O(3)₂ model, with O(2)₂ as the Test 1 control;
- only then is it lifted to 4D Yang–Mills.

This is cheaper in computation (exact transfer matrices of short rings, Monte Carlo in 2D) and in proof.

## Lessons kept from each source

- **Göpfert–Mack.**
  - Prove where a small parameter exists, then carry the result across the uncontrolled regime by monotonicity (Guth's inequality). Never estimate in the crossover.
  - Choose block variables by the light excitations.
- **Tomboulis / Ito–Seiler.** Monotonicity transport must use a property that is genuinely non-abelian. Interpolations and decimation bounds that hold for every compact group cannot work.
- **Balaban, OpenAI.** Ultraviolet control is achievable. The continuum at fixed volume is plausibly in hand (unaudited). Infinite volume and the gap are not.
- **4Y-M.** Positivity in all four directions carries one scale to all larger scales: the doubling ascent, checked here. The one-scale input is the problem itself.

## Next steps (in order)

1. **O(3)₂ / O(2)₂ test of this side's criteria.** Compute this side's partition ratio `Γ(t) = Z(t)²/Z(2t)` and 4Y-M's (B*) analogue in two dimensions:
   - exactly, by transfer matrix, on small rings;
   - by Monte Carlo along the asymptotically free trajectory for O(3);
   - at low temperature for O(2), as the control.

   Record whether each criterion separates O(3) from O(2).
2. **Route A in 2D.** Write the ℤ-twisted O(3) on `ℝ × S¹_L` as the analogue of T1–T3, where fractional instantons play the monopoles. Check the literature for any rigorous treatment.
3. Continue Route A T1 (3D Georgi–Glashow) only if step 2 shows the mechanism can be made rigorous in the simpler setting.

## First testbed run: `testbed/rotorchain.py` (result file `rotorchain_result.txt`)

- **R0 FAIL (kept).** The O(2) single-rotor control gave `0.1727`, not `0.5`. With `L = 1` the ring term couples the site to itself, `−(1/g)(n_x² + n_y²)`, and in the charge truncation `|q| ≤ 4` this is not the identity at the edges. The control was mis-specified; the program logic for `L ≥ 2` is unaffected. O(3) passes (`1.000`), because `n · n = 1` exactly on `l ≤ 2`.
- **O(3).**
  - At `g = 1.5` the gap saturates at about `1.08` for `L = 3, 4, 5`. This is massive behaviour, with a correlation length below the ring size.
  - At `g = 0.8` the gap is still falling with `L` (`0.55 → 0.27`). The correlation length exceeds `L ≤ 5`, as expected from asymptotic freedom.
- **O(2).**
  - Even `L`: the gap falls roughly like `1/L`. At `g = 0.8`, `L·gap ≈ 0.40` for `L = 4, 6`. This is massless behaviour, as expected for the Kosterlitz–Thouless phase.
  - Odd `L` gives near-zero gaps (`0.007`, `0.002`) at `g = 0.8`. This is not understood; suspected to be a truncation or sector artefact. **Not trusted.**
- **Thermal correction `D_L(T₀ = 2)`.** It grows linearly in `L` for both models: about `0.19 L` for O(3) at `g = 1.5`, and about `0.8–1.0 L` for O(2). At a single `T₀` the two models differ only quantitatively.
  - The (B*)-type ascent distinguishes them only through how the density `γ(T₀)` depends on `T₀`: exponential in the massive case, a power `T₀^{−2}` in the massless case.
  - Needed next: a scan in `T₀` and larger `L`, which needs a better truncation (`lmax`) and sector-resolved spectra.

Small rings and crude truncations; a pilot only.
