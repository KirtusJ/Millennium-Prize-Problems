import Mathlib.Analysis.SpecialFunctions.Pow.Real

namespace ThinGraphs

/-- Expansion about a maximal six-staple concentration, with exact remainder. -/
theorem reciprocalRemainder (b d : ℝ) (hb : 0 < b) (hs : 0 < 6*b-d) :
    1/(6*b-d) = 1/(6*b) + d/(36*b^2) + d^2/(36*b^2*(6*b-d)) := by
  field_simp [ne_of_gt hb, ne_of_gt hs]
  ring

/-- Pointwise Hellinger control of the difference of two densities. -/
theorem densityDifference (x y : ℝ) :
    (x^2-y^2)^2 ≤ 2*(x-y)^2*(x^2+y^2) := by
  nlinarith [sq_nonneg ((x-y)^2)]

/-- Passing from the variance identity to singular-value loss at leading order. -/
theorem doubledLoss (x : ℝ) :
    (1-x^2)/2 ≤ 1-x := by
  nlinarith [sq_nonneg (1-x)]

#print axioms reciprocalRemainder
#print axioms densityDifference
#print axioms doubledLoss

/-- The physical inverse-purity threshold in the even and odd replica traces. -/
theorem seamThreshold (even odd : ℝ) (h : odd < even) :
    (even+odd)/(even-odd) < 2 ↔ 3*odd < even := by
  rw [div_lt_iff₀ (sub_pos.mpr h)]
  constructor <;> intro bound <;> linarith

#print axioms seamThreshold

end ThinGraphs
