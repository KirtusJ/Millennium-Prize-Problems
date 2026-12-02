import Mathlib.Analysis.SpecialFunctions.Pow.Real

namespace SeamPeriods

/-- Excited/vacuum odds from a bound on thermal excited-state probability. -/
theorem excitationOdds (s u : ℝ) (hs : 0 ≤ s) (hu : u < 1)
    (h : s / (1+s) ≤ u) : s ≤ u / (1-u) := by
  have hp : 0 < 1+s := by linarith
  have h' := (div_le_iff₀ hp).mp h
  apply (le_div_iff₀ (sub_pos.mpr hu)).mpr
  linarith only [show s*(1-u) = s-s*u by ring,
                 show u*(1+s) = u+s*u by ring, h']

/-- Swap-invariant bounded Hellinger score, with p=x², q=y². -/
theorem swapBound (x y : ℝ) (hx : 0 < x) (hy : 0 < y) :
    2*x*y / (x^2+y^2) ≤ 1 := by
  apply (div_le_iff₀ (by positivity : 0 < x^2+y^2)).mpr
  nlinarith [sq_nonneg (x-y)]

theorem mixtureMean (x y : ℝ) (hx : 0 < x) (hy : 0 < y) :
    (x^2+y^2)/2 * (2*x*y/(x^2+y^2)) = x*y := by
  field_simp [ne_of_gt (by positivity : 0 < x^2+y^2)]
  ring

#print axioms excitationOdds
#print axioms swapBound
#print axioms mixtureMean
end SeamPeriods
