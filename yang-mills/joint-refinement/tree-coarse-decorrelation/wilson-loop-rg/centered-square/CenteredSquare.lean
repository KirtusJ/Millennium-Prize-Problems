import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

namespace Millennium.G4.CenteredSquare

/-- A separated pair difference cancels a common disconnected term. -/
theorem commonCenter (pair1 pair2 m : ℝ) :
    (pair1 - m^2) - (pair2 - m^2) = pair1 - pair2 := by
  linarith

/-- A positive drop gives a nonzero denominator even with two additive errors. -/
theorem dropFloor (early late prediction eEarly eLate δ : ℝ)
    (hLate : 0 ≤ late)
    (hLoss : prediction - (early - late) ≤ eEarly + eLate)
    (hBudget : δ + eEarly + eLate ≤ prediction) :
    δ ≤ early := by linarith

/-- Input fluxes are multiplied by π². The output coefficient is in units of π⁻⁴. -/
theorem wickDrop (near far : ℝ) (hn : 1/6 ≤ near)
    (hf : far ≤ 1/20) (h0 : 0 ≤ far) :
    91/2400 ≤ (3/2 : ℝ)*(near^2-far^2) := by
  nlinarith [mul_nonneg (sub_nonneg.mpr hn) (show 0 ≤ near + 1/6 by linarith),
    mul_nonneg (sub_nonneg.mpr hf) (show 0 ≤ 1/20 + far by linarith)]

/-- Cost of the two tails in the spectral-window test. -/
theorem middleWeight (δ B α mass inside : ℝ) (hδ : δ ≤ mass)
    (hSplit : mass ≤ inside + 2*α*B) (hChoice : 4*α*B = δ) :
    δ/2 ≤ inside := by linarith

/-- Radial Jacobi variance comparison after clearing positive denominators. -/
theorem radialFloor (j : ℝ) (hj : 0 ≤ j) :
    4*(j+3)^2 ≤ (6*j+9)*(j+4) := by nlinarith [sq_nonneg j]

#print axioms commonCenter
#print axioms dropFloor
#print axioms wickDrop
#print axioms middleWeight
#print axioms radialFloor
end Millennium.G4.CenteredSquare
