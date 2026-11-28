import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace Millennium.G4.Return

/-- A normalized plaquette deficit controls the squared traceless vector. -/
theorem plaquetteCost (x : ℝ) : 1-x^2 ≤ 2*(1-x) := by
  nlinarith [sq_nonneg (1-x)]

/-- Exponent after inserting the full spatial action on a discarded event. -/
theorem outerExponent (action cost margin volume : ℝ)
    (gate : (cost+margin)*volume ≤ action) :
    cost*volume-action ≤ -(margin*volume) := by
  nlinarith

#print axioms plaquetteCost
#print axioms outerExponent
end Millennium.G4.Return
