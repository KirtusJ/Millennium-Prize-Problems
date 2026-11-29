import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

namespace Millennium.G4.Moments

/-- The Jacobi radial and angular ceilings give the total degree ceiling. -/
theorem jacobiDegree (n m j : ℝ) :
    n*(n+2*m+2+j)+m*(m+2)+j*m =
      (n+m)*(n+m+2)+(n+m)*j := by ring

/-- Consequence of the certified central-block ratio and terminal-link floor. -/
theorem matchedDecrease (a b : ℝ)
    (ha : a ≤ (1837+18*(3493705679/1000000000 : ℝ))*b)
    (hb : 68/(1100*64^4 : ℝ) ≤ b) :
    5/10000000000000 < 2*b/1024-a/1024^2 := by
  norm_num at ha hb ⊢
  linarith

/-- The same 1/128 coefficient throughout the side-ten interval beta ≤ 1/3. -/
theorem strongDecrease (a b : ℝ)
    (ha : a ≤ (24531/100+6 : ℝ)*b)
    (hb : 68/(3*64^4 : ℝ) ≤ b) :
    38/100000000000 < 2*b/128-a/128^2 := by
  norm_num at ha hb ⊢
  linarith

#print axioms jacobiDegree
#print axioms matchedDecrease
#print axioms strongDecrease
end Millennium.G4.Moments
