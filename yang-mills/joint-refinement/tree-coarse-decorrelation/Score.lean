import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Tactic.Linarith

namespace Millennium.G4.Score

/-- Conditional score centered at X is w. The sum of centered local innovations is v. -/
theorem squareComparison {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
    (w v : E) :
    3 / 4 * ‖w‖ ^ 2 ≤ @inner ℝ E _ w v + ‖w - v‖ ^ 2 := by
  have h := norm_sub_sq_real v ((1 / 2 : ℝ) • w)
  rw [real_inner_smul_right, real_inner_comm w v, norm_smul] at h
  norm_num at h
  rw [norm_sub_sq_real]
  nlinarith [sq_nonneg ‖v - (1 / 2 : ℝ) • w‖]

theorem upperComparison (i d j r : ℝ) (split : j = i - 2 * d + r)
    (colors : r ≤ 13 * d) (blockVar : d ≤ 13 * i) :
    d + j ≤ 157 * i := by linarith

#print axioms squareComparison
#print axioms upperComparison
end Millennium.G4.Score
