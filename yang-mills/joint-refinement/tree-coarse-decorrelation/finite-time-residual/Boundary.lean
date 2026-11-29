import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Tactic.Linarith

namespace Millennium.G4.Boundary

/-- A lower bound on the ground occupation turns a thermal second moment into an upper bound. -/
theorem groundUpper (w b q l : ℝ) (hl : 0 < l) (hw : l ≤ w)
    (hb : 0 ≤ b) (h : w * b ≤ q) : b ≤ q / l := by
  apply (le_div_iff₀ hl).2
  nlinarith [mul_nonneg (sub_nonneg.mpr hw) hb]

/-- The doubled-ring excited moment budget supplies the other end of the interval. -/
theorem doubledLower (p u b q l : ℝ) (hp : 0 < p)
    (h : p * u ≤ p * b + (1 - l) * q) : u - (1 - l) * q / p ≤ b := by
  have hx : u - b ≤ (1 - l) * q / p := (le_div_iff₀ hp).2 (by nlinarith)
  linarith

#print axioms groundUpper
#print axioms doubledLower
end Millennium.G4.Boundary
