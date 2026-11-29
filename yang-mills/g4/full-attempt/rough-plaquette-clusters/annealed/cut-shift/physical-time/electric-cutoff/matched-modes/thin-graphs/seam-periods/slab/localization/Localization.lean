import Mathlib.Analysis.SpecialFunctions.Pow.Real

namespace Localization

/-- The residual orientation energy is a sum of squared Hilbert-space norms.
This is its scalar polarization identity in four coordinates. -/
theorem split (a b c d : ℝ) :
    4*(a^2+b^2+c^2+d^2) - (a+b+c+d)^2 =
    (a-b)^2+(a-c)^2+(a-d)^2+(b-c)^2+(b-d)^2+(c-d)^2 := by
  ring

/-- The explicit comparison profile at k = 3/5. -/
theorem profile :
    ((15+2*(3/5:ℝ)^2)/(6+3/5)) = 131/55 := by
  norm_num

/-- Rational upper bound for the compact-curl limiting coefficient. -/
theorem curl (p : ℝ) (hp : 0 < p) (hu : p ≤ (22/7:ℝ)^2) :
    p/10+7/4-217/(24*p) < 183/100 := by
  have hd : 0 < 24*p := by positivity
  have h : 217/(24*((22/7:ℝ)^2)) ≤ 217/(24*p) := by
    apply div_le_div_of_nonneg_left (by norm_num) hd
    linarith
  linarith

#print axioms split
#print axioms profile
#print axioms curl
end Localization
