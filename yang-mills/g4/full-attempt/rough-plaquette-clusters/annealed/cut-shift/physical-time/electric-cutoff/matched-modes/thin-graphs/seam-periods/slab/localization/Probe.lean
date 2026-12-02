import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Analysis.SpecialFunctions.Pow.Real

open scoped BigOperators InnerProductSpace

namespace Probe

/-- Synthesis control of the local scores implies the dual lower test. -/
theorem score_dual {ι E : Type*} [Fintype ι] [NormedAddCommGroup E]
    [InnerProductSpace ℝ E] (H : ι → E) (v : E) (K : ℝ) (hK : 0 ≤ K)
    (bound : ∀ c : ι → ℝ,
      ‖∑ i, c i • H i‖^2 ≤ K * ∑ i, (c i)^2) :
    ∑ i, (⟪H i, v⟫_ℝ)^2 ≤ K * ‖v‖^2 := by
  classical
  let c : ι → ℝ := fun i => ⟪H i,v⟫_ℝ
  let S : ℝ := ∑ i, (c i)^2
  let w : E := ∑ i, c i • H i
  have hs : 0 ≤ S := Finset.sum_nonneg fun i _ => sq_nonneg (c i)
  have hw : ‖w‖^2 ≤ K*S := bound c
  have hp : ⟪w,v⟫_ℝ = S := by
    simp [w, S, c, sum_inner, real_inner_smul_left, pow_two]
  have hcs : S ≤ ‖w‖ * ‖v‖ := hp ▸ real_inner_le_norm w v
  have hsq : S^2 ≤ ‖w‖^2 * ‖v‖^2 := by
    rw [← mul_pow]
    exact pow_le_pow_left₀ hs hcs 2
  have htot : S*S ≤ (K*‖v‖^2)*S := by
    calc
      S*S = S^2 := by ring
      _ ≤ ‖w‖^2 * ‖v‖^2 := hsq
      _ ≤ (K*S)*‖v‖^2 := mul_le_mul_of_nonneg_right hw (sq_nonneg _)
      _ = (K*‖v‖^2)*S := by ring
  change S ≤ K * ‖v‖^2
  rcases hs.eq_or_lt with h | h
  · rw [← h]
    positivity
  · exact le_of_mul_le_mul_right htot h

#print axioms score_dual
end Probe
