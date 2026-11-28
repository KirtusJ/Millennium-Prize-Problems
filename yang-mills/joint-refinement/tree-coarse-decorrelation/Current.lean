import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity

namespace Millennium.G4.Current

/-- The scalar clock estimate after substituting z = x⁻¹ - 1. -/
theorem clockCore (z : ℝ) (hz : 0 ≤ z) (n : ℕ) :
    1 + (n : ℝ) * z ≤ (1 + z) ^ n := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [pow_succ, Nat.cast_succ]
    have hn : 0 ≤ (n : ℝ) := by positivity
    have hstep := mul_le_mul_of_nonneg_right ih (show 0 ≤ 1 + z by linarith)
    nlinarith [mul_nonneg hn (sq_nonneg z)]

#print axioms clockCore
end Millennium.G4.Current
