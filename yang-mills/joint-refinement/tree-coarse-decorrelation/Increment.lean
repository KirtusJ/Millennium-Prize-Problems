import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Tactic.Linarith

open scoped InnerProductSpace
namespace Millennium.G4.Increment

/-- With x = T g, this is the two-lag bound on the mixed transfer element. -/
theorem twoLag {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
    (g h x : E) (hg : ⟪g, g⟫_ℝ = 1) (hh : ⟪h, h⟫_ℝ = 1)
    (orthogonal : ⟪g, h⟫_ℝ = 0) :
    ⟪h, x⟫_ℝ ^ 2 ≤ ⟪x, x⟫_ℝ - ⟪g, x⟫_ℝ ^ 2 := by
  have residual := real_inner_self_nonneg (x := x - ⟪g, x⟫_ℝ • g - ⟪h, x⟫_ℝ • h)
  simp only [inner_sub_left, inner_sub_right, real_inner_smul_left, real_inner_smul_right,
    real_inner_comm g x, real_inner_comm h x, real_inner_comm g h, hg, hh, orthogonal] at residual
  nlinarith

#print axioms twoLag
end Millennium.G4.Increment
