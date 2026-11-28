import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

namespace Millennium.G4.Trial

/-- Absorb the unresolved fraction after the other residuals have been bounded. -/
theorem absorb (x a e : ℝ) (he : e < 1) (h : x ≤ a + e * x) :
    x ≤ a / (1 - e) := by
  apply (le_div_iff₀ (by linarith : 0 < 1 - e)).2
  nlinarith

/-- With low-mode rate one, the massless two-mode energy ratio is exact. -/
theorem masslessRatio :
    (1 / 3 : ℚ) / ((3/4)^2 / 2 + 2*(3/4)*(1/4)/4 + (1/4)^2/6) = 32 / 37 := by
  norm_num

#print axioms absorb
#print axioms masslessRatio
end Millennium.G4.Trial
