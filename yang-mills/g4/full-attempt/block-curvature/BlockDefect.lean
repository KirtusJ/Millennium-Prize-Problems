import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

namespace BlockDefect

/-- The signed plaquette Hessian of the one-link background in the chosen direction. -/
theorem negative_direction (h n : ℝ)
    (hh : h = (-1/4 : ℝ) * (3*(8/7)^2 + 3) + 21/49)
    (hn : n = 1 + 7*(1/7 : ℝ)^2) :
    h = -255/196 ∧ h = (-255/224)*n ∧ h < -n/2 := by
  rw [hh, hn]
  norm_num

/-- Orthogonal low modes must collectively occupy the bad link coordinates. -/
theorem count_bound (c level C k total rank : ℝ)
    (hC : 0 < C) (hm : (c-level)*k ≤ C*total) (htrace : total ≤ rank) :
    (c-level)*k ≤ C*rank := by
  nlinarith [mul_nonneg hC.le (sub_nonneg.mpr htrace)]

/-- The finite cubic return sum suffices for the positive dipole exponent. -/
theorem dipole_exponent (v : ℝ) (hv : 80838979/362797056 ≤ v) :
    0 < 3*v - 2/3 := by linarith

#print axioms negative_direction
#print axioms count_bound
#print axioms dipole_exponent
end BlockDefect
