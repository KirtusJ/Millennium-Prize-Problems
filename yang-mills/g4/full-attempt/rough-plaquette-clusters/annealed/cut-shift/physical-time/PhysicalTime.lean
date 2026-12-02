import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp

namespace PhysicalTime

/-- Clearing the strictly positive Casimir from the squared integration-by-parts estimate. -/
theorem fisher (c i m : ℝ) (hc : 0 < c) (hi : 0 ≤ i)
    (h : (c*m)^2 ≤ i*(c*(1-m^2))) :
    m^2 ≤ i/(i+c) := by
  apply (le_div_iff₀ (show 0 < i+c by linarith)).2
  apply le_of_mul_le_mul_left (a := c) _ hc
  nlinarith

/-- The unknown ground-normalized partition function can be eliminated at the midpoint. -/
theorem midpoint (z gamma d vac err : ℝ) (hz : 1 ≤ z) (hp : z ≤ gamma)
    (hd : 0 ≤ d) (lo : 2*vac ≤ z*d) (hi : z*d-2*vac ≤ err) :
    (d-err)/2 ≤ vac ∧ vac ≤ gamma*d/2 := by
  constructor
  · nlinarith [mul_nonneg (sub_nonneg.mpr hz) hd]
  · nlinarith [mul_nonneg (sub_nonneg.mpr hp) hd]

#print axioms fisher
#print axioms midpoint
end PhysicalTime
