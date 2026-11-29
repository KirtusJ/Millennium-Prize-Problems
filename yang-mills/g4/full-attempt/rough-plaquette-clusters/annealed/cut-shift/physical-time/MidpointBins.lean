import Mathlib.Analysis.SpecialFunctions.Pow.Real

namespace MidpointBins

/-- Enclose the exact singular-value ratio after scaling the reference top value to one. -/
theorem enclosure (s b q e : ℝ) (hb : 0 ≤ b) (he : e < 1)
    (hslo : 1 - e ≤ s) (hshi : s ≤ 1 + e)
    (hblo : q - e ≤ b) (hbhi : b ≤ q + e) :
    (q - e) / (1 + e) ≤ b / s ∧ b / s ≤ (q + e) / (1 - e) := by
  have hs : 0 < s := by linarith
  have hp : 0 < 1 + e := by linarith
  have hm : 0 < 1 - e := by linarith
  constructor
  · apply (div_le_div_iff₀ hp hs).2
    exact (mul_le_mul_of_nonneg_right hblo hs.le).trans
      (mul_le_mul_of_nonneg_left hshi hb)
  · apply (div_le_div_iff₀ hs hm).2
    exact (mul_le_mul_of_nonneg_left hslo hb).trans
      (mul_le_mul_of_nonneg_right hbhi hs.le)

#print axioms enclosure
end MidpointBins
