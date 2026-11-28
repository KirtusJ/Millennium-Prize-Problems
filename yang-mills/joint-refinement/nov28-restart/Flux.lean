import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace Millennium.G4.Reunion

/-- Combine two lower bounds on the flux out of a set. -/
theorem combineFlux (k q u v flux : ℝ) (hk : 0 ≤ k) (hq : 0 ≤ q)
    (bulk : k * u ≤ flux) (escape : q * v - u ≤ flux) :
    k * q * (u + v) ≤ (1 + k + q) * flux := by
  nlinarith [mul_nonneg (show 0 ≤ 1 + q by linarith) (sub_nonneg.mpr bulk),
    mul_nonneg hk (sub_nonneg.mpr escape)]

#print axioms combineFlux
end Millennium.G4.Reunion
