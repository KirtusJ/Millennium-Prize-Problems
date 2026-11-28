import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Tactic.Linarith

open scoped InnerProductSpace
namespace Millennium.G4.LowReturn

/-- The product of the two quadratic forms on the balanced shape. The factors
    1/2 account for normalizing the sum of two orthogonal unit vectors. -/
theorem balancedLower {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
    (K B : E →ₗ[ℝ] E) (g v : E) (fast : ℝ)
    (gPos : 0 ≤ ⟪g, K g⟫_ℝ) (lowPos : 0 ≤ ⟪g, B g⟫_ℝ)
    (fastBound : fast ≤ ⟪v, K v⟫_ℝ)
    (crossG : ⟪g, K v⟫_ℝ = 0) (crossV : ⟪v, K g⟫_ℝ = 0)
    (noLow : B v = 0) (lowCross : ⟪v, B g⟫_ℝ = 0) :
    fast * ⟪g, B g⟫_ℝ / 4 ≤
      (⟪g+v, K (g+v)⟫_ℝ / 2) * (⟪g+v, B (g+v)⟫_ℝ / 2) := by
  simp only [map_add, inner_add_left, inner_add_right, crossG, crossV,
    noLow, inner_zero_right, lowCross, add_zero, zero_add]
  nlinarith [mul_nonneg gPos lowPos, mul_le_mul_of_nonneg_right fastBound lowPos]

#print axioms balancedLower
end Millennium.G4.LowReturn
