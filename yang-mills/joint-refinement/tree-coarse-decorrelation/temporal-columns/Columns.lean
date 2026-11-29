import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

namespace Millennium.G4.Columns

/-- A uniform bound on a boundary response from a strict comparison coefficient. -/
theorem absorb (p b q : ℝ) (hp : p ≤ b + q*p) (hq : q < 1) :
    p ≤ b / (1-q) := by
  apply (le_div_iff₀ (by linarith : 0 < 1-q)).2
  nlinarith

/-- The physical score and the static Poisson energy use the same slice law. -/
theorem poissonScore (b score energy source : ℝ) (hb : 0 ≤ b)
    (hs : score ≤ 6*b*energy) (he : energy ≤ 4*source) :
    score ≤ 24*b*source := by
  nlinarith [mul_nonneg hb (sub_nonneg.mpr he)]

/-- A strict vacuum descent after including the raw score cost. -/
theorem chargedGain (a energy : ℝ) (h : a ≤ 243*energy)
    (he : 1/155 < energy) : 1/200000 < 2*energy/128-a/128^2 := by
  linarith

/-- The angular flux and the unweighted Fisher integral combine without
    taking a pointwise maximum of the Fisher density. -/
theorem fluxCost (cost bound jintegral scale source : ℝ)
    (hc : cost ≤ bound*jintegral*source/4) (hb : 0 ≤ bound)
    (hs : 0 ≤ source) (hj : jintegral ≤ scale) :
    cost ≤ bound*scale*source/4 := by
  nlinarith [mul_nonneg (mul_nonneg hb hs) (sub_nonneg.mpr hj)]

/-- Full twice-averaged shape at the isotropic half-coupling endpoint. -/
theorem halfShape (m e : ℝ) (h : m ≤ (25507/100 : ℝ)*e)
    (he : 68 / (64^4 * (5/2 : ℝ)^3) ≤ e) :
    14/1000000000000 < 2*e/128-m/128^2 := by
  norm_num at h he ⊢
  linarith

/-- Matched square-plaquette family with the coefficients normalized in l2. -/
theorem matchedFaces (m e : ℝ) (h : m ≤ (180+18*(3493705679/1000000000 : ℝ))*e)
    (he : 1/12 ≤ e) : 66/1000000 < 2*e/128-m/128^2 := by
  norm_num at h he ⊢
  linarith

#print axioms absorb
#print axioms poissonScore
#print axioms chargedGain
#print axioms fluxCost
#print axioms halfShape
#print axioms matchedFaces
end Millennium.G4.Columns
