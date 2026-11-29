import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring

namespace Millennium.G4.Shape

/-- Three successive contractions of nonnegative conditional second moments. -/
theorem averagedMoment (h x y z : ℝ) (positive : 0 ≤ h)
    (first : z ≤ h) (second : y ≤ h*z) (third : x ≤ h*y) : x ≤ h^3 := by
  calc
    x ≤ h*y := third
    _ ≤ h*(h*z) := mul_le_mul_of_nonneg_left second positive
    _ ≤ h*(h*h) := mul_le_mul_of_nonneg_left
      (mul_le_mul_of_nonneg_left first positive) positive
    _ = h^3 := by ring

#print axioms averagedMoment
end Millennium.G4.Shape
