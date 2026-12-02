import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

namespace CutShift

/-- The second moment of a centered colour vector shifts by the squared mean. -/
theorem squared_shift (variance shift : ℝ) :
    (3*variance + shift^2) - 3*variance = shift^2 := by ring

/-- In a symmetric Dirichlet bridge, the one-face signal divided by the noise
    variance is the same coefficient that occurs in the two-face response. -/
theorem bridge_ratio (ell lam mid total sh : ℝ)
    (he : ell ≠ 0) (hl : lam ≠ 0) (hm : mid ≠ 0) (ht : total ≠ 0) (hs : sh ≠ 0) :
    (ell*lam*mid/total)^2 / (ell*lam^2*mid^2/(sh*total)) = ell*sh/total := by
  field_simp
  <;> ring

/-- Algebraic identity integrated over one period in the Riccati proof. -/
theorem gaussian_loss (w omega : ℝ) (hw : w ≠ 0) :
    (omega-w)/2 = (omega^2-w^2)/(4*w) - (omega-w)^2/(4*w) := by
  field_simp
  <;> ring

#print axioms squared_shift
#print axioms bridge_ratio
#print axioms gaussian_loss
end CutShift
