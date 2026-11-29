import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

namespace Annealed
open scoped InnerProductSpace

/-- Centering the slab insertion along the undecorated transfer vector. -/
theorem gram_center {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
    (v w : E) (c : ℝ) (hc : ⟪v,w⟫_ℝ = c * ‖w‖^2) :
    ‖v - c • w‖^2 = ‖v‖^2 - c^2 * ‖w‖^2 := by
  rw [norm_sub_sq_real, real_inner_smul_right, hc, norm_smul, Real.norm_eq_abs]
  rw [mul_pow, sq_abs]
  ring

/-- Relative excess is the normalized centered Gram quantity. -/
theorem normalized_excess (raw den gram : ℝ) (hd : den ≠ 0)
    (h : raw - den = gram) : raw / den - 1 = gram / den := by
  field_simp
  linarith

/-- Completion of the electric square in the neutral pair sector. -/
theorem electric_square (n f : ℝ) :
    (1-f)*n^2 + f*(n+1)^2 = (n+f)^2 + f*(1-f) := by ring

#print axioms gram_center
#print axioms normalized_excess
#print axioms electric_square
end Annealed
