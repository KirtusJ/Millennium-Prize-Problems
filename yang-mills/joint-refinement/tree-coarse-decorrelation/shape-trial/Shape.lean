import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Tactic.Linarith

namespace Millennium.G4.Shape

/-- The shape trial with coefficient 1/R decreases its squared residual by at least B/R. -/
theorem descent (q B A R : ℝ) (hR : 0 < R) (hA : A ≤ R * B) :
    q - 2 * B / R + A / R^2 ≤ q - B / R := by
  have h : A / R^2 ≤ B / R := (div_le_div_iff₀ (sq_pos_of_pos hR) hR).2 (by
    nlinarith [mul_le_mul_of_nonneg_right hA hR.le])
  rw [mul_div_assoc]
  linarith

#print axioms descent

/-- Conservative rational endpoints for the 3/5-purity comparison are separated. -/
theorem vacuumComparison (q a b : ℝ) (hq : 0 < q)
    (ha : a ≤ (373 / 324) * (2 / 5) * q)
    (hb : (1 - (7 / 15) * (11 / 10)) * q ≤ b) : a < b := by
  linarith

#print axioms vacuumComparison
end Millennium.G4.Shape
