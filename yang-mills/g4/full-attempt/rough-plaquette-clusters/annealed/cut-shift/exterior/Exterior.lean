import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

namespace Exterior

/-- The mobile seam shifts against the source when integrated before division. -/
theorem mobile_seam (J K : ℝ) (h : J+K ≠ 0) :
    1 - J/(J+K) = K/(J+K) := by
  field_simp
  <;> ring

/-- A common vacuum energy cancels from the two-period log ratio. -/
theorem relative_decay (t E r₁ r₂ : ℝ) :
    2*(-t*E+r₁)-(-(2*t)*E+r₂) = 2*r₁-r₂ := by ring

/-- An upper bound on the one-period excitation log gives the comparison. -/
theorem purity_upper (r₁ r₂ budget : ℝ) (h₁ : r₁ ≤ budget) (h₂ : 0 ≤ r₂) :
    2*r₁-r₂ ≤ 2*budget := by linarith

#print axioms mobile_seam
#print axioms relative_decay
#print axioms purity_upper
end Exterior
