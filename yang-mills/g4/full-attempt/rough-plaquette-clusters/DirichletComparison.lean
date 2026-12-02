import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Tactic.Linarith

namespace DirichletComparison
open scoped InnerProductSpace

/-- Passing from a common good-set mass to the full log partition ratio. -/
theorem common_domain (logW logG goodW goodG eps tW tG : ℝ)
    (hgood : |goodW-goodG| ≤ eps)
    (hW : |logW-goodW| ≤ tW) (hG : |logG-goodG| ≤ tG) :
    |logW-logG| ≤ eps+tW+tG := by
  obtain ⟨h1, h2⟩ := abs_le.mp hgood
  obtain ⟨h3, h4⟩ := abs_le.mp hW
  obtain ⟨h5, h6⟩ := abs_le.mp hG
  apply abs_le.mpr
  constructor <;> linarith

/-- A curl orthogonal to the free curls minimizes the Maxwell action among the fillings. -/
theorem harmonic_minimizes {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
    (F v : E) (orth : ⟪F,v⟫_ℝ = 0) : ‖F‖^2 ≤ ‖F+v‖^2 := by
  rw [norm_add_sq_real, orth]
  nlinarith [sq_nonneg ‖v‖]

/-- Comparison errors at two prescribed boundaries, after the determinant cancels. -/
theorem flux_cost (w0 w1 g0 g1 tau eps : ℝ)
    (h0 : |w0-g0| ≤ eps) (h1 : |w1-g1| ≤ eps)
    (energy : g1-g0 = -tau^2/2) :
    |(w1-w0)+tau^2/2| ≤ 2*eps := by
  obtain ⟨h2,h3⟩ := abs_le.mp h0
  obtain ⟨h4,h5⟩ := abs_le.mp h1
  apply abs_le.mpr
  constructor <;> linarith

#print axioms common_domain
#print axioms harmonic_minimizes
#print axioms flux_cost
end DirichletComparison
