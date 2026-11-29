import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

namespace Millennium.G4.LocalProbe

/-- Refining a cell only increases the projected squared norm, after clearing masses. -/
theorem refineCell (a b x y : ℝ) :
    a*b*(x+y)^2 ≤ (a+b)*(b*x^2+a*y^2) := by
  nlinarith [sq_nonneg (b*x-a*y)]

/-- The analytic lower bounds on the two fractions suffice for a strict majority. -/
theorem majority (weight alignment : ℝ) (hw : 6/11 ≤ weight)
    (ha : 29/30 ≤ alignment) : 1/2 < weight*alignment^2 := by
  have hs : (29/30 : ℝ)^2 ≤ alignment^2 := by
    nlinarith [mul_nonneg (sub_nonneg.mpr ha) (show 0 ≤ alignment+29/30 by linarith)]
  calc
    (1/2 : ℝ) < (6/11)*(29/30)^2 := by norm_num
    _ ≤ weight*alignment^2 := mul_le_mul hw hs (by norm_num) (by linarith)

/-- A nonzero probability-weighted response supplies a positive mirror denominator. -/
theorem witnessFloor (mirror cells margin : ℝ) (h : cells ≤ mirror)
    (hpos : 0 < margin) (hmargin : margin ≤ cells) : 0 < mirror := by linarith

/-- From the seam covariance inequality and a bounded tilt variance to a norm floor. -/
theorem tiltFloor (shift mirror variance cap : ℝ) (hm : 0 ≤ mirror) (hc : 0 < cap)
    (hvar : variance ≤ cap) (hcov : shift^2 ≤ mirror*variance) :
    shift^2 / cap ≤ mirror := by
  exact (div_le_iff₀ hc).2 (hcov.trans (mul_le_mul_of_nonneg_left hvar hm))

#print axioms refineCell
#print axioms majority
#print axioms witnessFloor
#print axioms tiltFloor
end Millennium.G4.LocalProbe
