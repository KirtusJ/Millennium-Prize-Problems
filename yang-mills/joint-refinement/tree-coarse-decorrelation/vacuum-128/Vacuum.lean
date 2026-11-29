import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

namespace Millennium.G4.Vacuum

/-- Orthogonal-axis component of the tilted fourth-moment estimate. -/
theorem perpendicular (j : ℝ) (hj : 0 ≤ j) :
    16*j^2+60*j+90 ≤ (30+8*j)*(2*j+3) := by nlinarith

/-- Parallel-axis component in the same tilt. -/
theorem parallelAxis (j : ℝ) (hj : 0 ≤ j) :
    48*j^2+84*j+90 ≤ (30+8*j)*(6*j+3) := by nlinarith

/-- At the side-five matched coupling the absolute decrement exceeds 0.00522. -/
theorem sideFive (q a b : ℝ)
    (ha : a ≤ (32+42*(3196581051/1000000000 : ℝ))*b)
    (hb : 4/(1+3196581051/1000000000 : ℝ) ≤ b) :
    q-2*b/128+a/128^2 < q-522/100000 := by
  norm_num at ha hb ⊢
  linarith

#print axioms perpendicular
#print axioms parallelAxis
#print axioms sideFive
end Millennium.G4.Vacuum
