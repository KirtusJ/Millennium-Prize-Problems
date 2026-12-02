import Mathlib.Analysis.SpecialFunctions.Pow.Real

namespace ElectricCutoff

/-- Two ordered positive spectral levels compared to a reversible trial chain. -/
theorem openSlab (a b d D r : ℝ) (ha : 0 < a) (hd : 0 < d) (hr : 0 ≤ r)
    (hl : d ≤ a) (hu : a ≤ D) (hb : d*r ≤ b) (ht : b ≤ D*r) :
    d*r/D ≤ b/a ∧ b/a ≤ D*r/d := by
  have hD : 0 < D := lt_of_lt_of_le ha hu
  have hb0 : 0 ≤ b := le_trans (mul_nonneg hd.le hr) hb
  constructor
  · apply (div_le_div_iff₀ hD ha).2
    exact (mul_le_mul_of_nonneg_right hb ha.le).trans (mul_le_mul_of_nonneg_left hu hb0)
  · apply (div_le_div_iff₀ ha hd).2
    exact (mul_le_mul_of_nonneg_left hl hb0).trans (mul_le_mul_of_nonneg_right ht ha.le)

/-- Accumulating the one-half-plaquette relative error over a slab or torus. -/
theorem productLoss (e : ℝ) (h : e ≤ 1) (n : ℕ) :
    1 - (n : ℝ)*e ≤ (1-e)^n := by
  induction n with
  | zero => norm_num
  | succ n ih =>
    rw [pow_succ]
    push_cast
    have bound := mul_le_mul_of_nonneg_right ih (sub_nonneg.mpr h)
    have pos : 0 ≤ (n : ℝ)*e^2 := mul_nonneg (Nat.cast_nonneg n) (sq_nonneg e)
    nlinarith

#print axioms openSlab
#print axioms productLoss
end ElectricCutoff
