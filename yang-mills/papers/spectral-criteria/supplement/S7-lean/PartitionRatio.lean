import Mathlib.Tactic
import Mathlib.Analysis.SpecialFunctions.Pow.Real

/-! Algebraic steps of the appendix "A criterion from partition functions alone". -/
namespace PartitionRatio

/-- The lemma on the contraction of oscillation, last algebraic step: with `r ∈ [a, a s²]`, `a ≤ 1 ≤ a s²`, the bound
`2 (a s² - 1)(1 - a) / (a (s² - 1))` on `∫ |r - 1|` is at most `2 (s - 1)/(s + 1)`.
Stated without division. -/
theorem tv_core (a s : ℝ) (_ha : 0 < a) (_hs : 1 ≤ s) :
    (a * s ^ 2 - 1) * (1 - a) * (s + 1) ≤ a * (s ^ 2 - 1) * (s - 1) := by
  nlinarith [sq_nonneg (a * s - 1), mul_nonneg (sq_nonneg (a * s - 1)) (by linarith : (0:ℝ) ≤ s + 1)]

/-- The lemma on the contraction of oscillation, convexity step: for `a ≤ r ≤ A`, `a ≤ 1 ≤ A`, `a < A`,
`|r - 1| (A - a) ≤ (A - r)(1 - a) + (r - a)(A - 1)`. -/
theorem abs_chord (a A r : ℝ) (ha : a ≤ 1) (hA : 1 ≤ A) (h1 : a ≤ r) (h2 : r ≤ A) :
    |r - 1| * (A - a) ≤ (A - r) * (1 - a) + (r - a) * (A - 1) := by
  rcases abs_cases (r - 1) with ⟨h, _⟩ | ⟨h, _⟩ <;> rw [h] <;> nlinarith

/-- The proposition on two partition functions (k = 2). `S = Σ_{i≥1} a_i^n`, `S2 = Σ_{i≥1} a_i^{2n}` with `0 ≤ a_i ≤ 1`, so that
`0 ≤ S2 ≤ S` and `S2 ≤ S²`. `Rr = Z_n² / Z_{2n} - 1`, i.e. `(1 + Rr)(1 + S2) = (1 + S)²`.
If `Rr < 1` then `S < 1` and `2 S ≤ Rr (1 + S²)`. -/
theorem ratio_two (S S2 Rr : ℝ) (hS : 0 ≤ S) (h0 : 0 ≤ S2) (h1 : S2 ≤ S) (h2 : S2 ≤ S ^ 2)
    (hR : (1 + Rr) * (1 + S2) = (1 + S) ^ 2) (hlt : Rr < 1) :
    S < 1 ∧ 2 * S ≤ Rr * (1 + S ^ 2) := by
  have hRpos : 0 ≤ 1 + Rr := by
    have : 0 < 1 + S2 := by linarith
    by_contra hneg
    push_neg at hneg
    nlinarith [sq_nonneg (1 + S)]
  constructor
  · by_contra hge
    push_neg at hge
    nlinarith [mul_le_mul_of_nonneg_left (by linarith : 1 + S2 ≤ 1 + S) hRpos]
  · nlinarith [mul_le_mul_of_nonneg_left (by linarith : 1 + S2 ≤ 1 + S ^ 2) hRpos]

/-- From `2 S ≤ R (1 + S²)`, `S < 1`, `0 < R < 1`: `S ≤ R / (1 + √(1 - R²))`, stated as
`S (1 + √(1 - R²)) ≤ R`. -/
theorem ratio_two_solved (S Rr : ℝ) (hS : 0 ≤ S) (hS1 : S < 1) (hR0 : 0 < Rr) (hR1 : Rr < 1)
    (h : 2 * S ≤ Rr * (1 + S ^ 2)) : S * (1 + Real.sqrt (1 - Rr ^ 2)) ≤ Rr := by
  set q := Real.sqrt (1 - Rr ^ 2) with hq
  have hq0 : 0 ≤ q := Real.sqrt_nonneg _
  have hq2 : q ^ 2 = 1 - Rr ^ 2 := by
    rw [hq]; exact Real.sq_sqrt (by nlinarith)
  -- (R S - 1)^2 ≥ 1 - R^2 = q^2 and 1 - R S > 0, hence 1 - R S ≥ q
  have h3 : q ^ 2 ≤ (1 - Rr * S) ^ 2 := by nlinarith
  have h4 : 0 ≤ 1 - Rr * S := by nlinarith
  have h5 : q ≤ 1 - Rr * S := by
    by_contra hc
    push_neg at hc
    nlinarith
  nlinarith

/-- The proposition on two partition functions (k ≥ 2): `(1 + Rr)(1 + Sk) = (1 + S)^k`, `0 ≤ Sk ≤ S`; then `S (k - 1 - Rr) ≤ Rr`. -/
theorem ratio_k (k : ℕ) (S Sk Rr : ℝ) (hS : 0 ≤ S) (h0 : 0 ≤ Sk) (h1 : Sk ≤ S)
    (hR : (1 + Rr) * (1 + Sk) = (1 + S) ^ k) : S * ((k : ℝ) - 1 - Rr) ≤ Rr := by
  have hb : 1 + (k : ℝ) * S ≤ (1 + S) ^ k := one_add_mul_le_pow (by linarith) k
  have hRpos : 0 ≤ 1 + Rr := by
    by_contra hneg
    push_neg at hneg
    have : (0:ℝ) ≤ (1 + S) ^ k := by positivity
    nlinarith
  nlinarith [mul_le_mul_of_nonneg_left (by linarith : 1 + Sk ≤ 1 + S) hRpos]

#print axioms tv_core
#print axioms abs_chord
#print axioms ratio_two
#print axioms ratio_two_solved
#print axioms ratio_k
end PartitionRatio
