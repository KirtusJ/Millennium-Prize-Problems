/-
Algebraic steps of Lemma G.14 and Theorem G.15 (NOTE.md §12): chains with interactions of every range.
Lean 4.19.0, Mathlib v4.19.0. Not formalised: the spectral facts (Birkhoff-Hopf contraction, Weyl's inequality,
Lidskii's trace formula) and the measure theory; they enter as hypotheses.
-/
import Mathlib

open Real Finset

namespace ChainRange

/-- Variance of a bounded variable with mean one (finite form of the Bhatia-Davis inequality):
if `a ≤ x i ≤ A`, the weights sum to one and the mean is one, then `Σ w (x − 1)² ≤ (A − 1)(1 − a)`. -/
theorem var_le {ι : Type*} (s : Finset ι) (w x : ι → ℝ) (a A : ℝ)
    (hw : ∀ i ∈ s, 0 ≤ w i) (hsum : ∑ i ∈ s, w i = 1) (hmean : ∑ i ∈ s, w i * x i = 1)
    (hlo : ∀ i ∈ s, a ≤ x i) (hhi : ∀ i ∈ s, x i ≤ A) :
    ∑ i ∈ s, w i * (x i - 1) ^ 2 ≤ (A - 1) * (1 - a) := by
  have key : ∀ i ∈ s, w i * (x i - 1) ^ 2 ≤ w i * ((A + a - 2) * x i + 1 - A * a) := by
    intro i hi
    apply mul_le_mul_of_nonneg_left _ (hw i hi)
    nlinarith [mul_nonneg (sub_nonneg.mpr (hhi i hi)) (sub_nonneg.mpr (hlo i hi))]
  calc ∑ i ∈ s, w i * (x i - 1) ^ 2
      ≤ ∑ i ∈ s, w i * ((A + a - 2) * x i + 1 - A * a) := Finset.sum_le_sum key
    _ = (A + a - 2) * ∑ i ∈ s, w i * x i + (1 - A * a) * ∑ i ∈ s, w i := by
        rw [Finset.mul_sum, Finset.mul_sum, ← Finset.sum_add_distrib]
        exact Finset.sum_congr rfl (fun i _ => by ring)
    _ = (A - 1) * (1 - a) := by rw [hmean, hsum]; ring

/-- Trace tail: if every `|λ i| ≤ τ` and `Σ |λ i|² ≤ B`, then `Σ |λ i|^m ≤ τ^(m−2) B` for `m ≥ 2`. -/
theorem tail_le {ι : Type*} (s : Finset ι) (l : ι → ℝ) (τ B : ℝ) (m : ℕ) (hm : 2 ≤ m)
    (hl0 : ∀ i ∈ s, 0 ≤ l i) (hl : ∀ i ∈ s, l i ≤ τ) (hB : ∑ i ∈ s, l i ^ 2 ≤ B) (hτ : 0 ≤ τ) :
    ∑ i ∈ s, l i ^ m ≤ τ ^ (m - 2) * B := by
  obtain ⟨k, rfl⟩ : ∃ k, m = k + 2 := ⟨m - 2, by omega⟩
  simp only [Nat.add_sub_cancel]
  calc ∑ i ∈ s, l i ^ (k + 2) = ∑ i ∈ s, l i ^ k * l i ^ 2 := by
        exact Finset.sum_congr rfl (fun i _ => by ring)
    _ ≤ ∑ i ∈ s, τ ^ k * l i ^ 2 := by
        apply Finset.sum_le_sum; intro i hi
        exact mul_le_mul_of_nonneg_right (pow_le_pow_left₀ (hl0 i hi) (hl i hi) k) (sq_nonneg _)
    _ = τ ^ k * ∑ i ∈ s, l i ^ 2 := by rw [Finset.mul_sum]
    _ ≤ τ ^ k * B := mul_le_mul_of_nonneg_left hB (pow_nonneg hτ k)

/-- The ratio of the block chain: from `|x − 1| ≤ s` and `|y − 1| ≤ s₂ < 1` (normalised traces at `m` and `2m`
blocks), `x²/y ≤ (1 + s)²/(1 − s₂)`. -/
theorem ratio_le (x y s s₂ : ℝ) (hx : |x - 1| ≤ s) (hy : |y - 1| ≤ s₂) (hs₂ : s₂ < 1) :
    x ^ 2 / y ≤ (1 + s) ^ 2 / (1 - s₂) := by
  have hy' : 1 - s₂ ≤ y := by linarith [(abs_le.mp hy).1]
  have hypos : 0 < y := by linarith
  have hx' : |x| ≤ 1 + s := by
    calc |x| = |(x - 1) + 1| := by ring_nf
      _ ≤ |x - 1| + |(1:ℝ)| := abs_add _ _
      _ ≤ 1 + s := by rw [abs_one]; linarith
  have hsq : x ^ 2 ≤ (1 + s) ^ 2 := by
    rw [← sq_abs]; exact pow_le_pow_left₀ (abs_nonneg x) hx' 2
  calc x ^ 2 / y ≤ (1 + s) ^ 2 / y := div_le_div_of_nonneg_right hsq hypos.le
    _ ≤ (1 + s) ^ 2 / (1 - s₂) := div_le_div_of_nonneg_left (sq_nonneg _) (by linarith) hy'

/-- Truncation in logarithmic form: if `log X` and `log Y` are within `nW` and `2nW` of `log X'`, `log Y'`, then
`2 log X − log Y ≤ 2 log X' − log Y' + 4 n W`. -/
theorem trunc_le (lX lY lX' lY' n W : ℝ)
    (h1 : |lX - lX'| ≤ n * W) (h2 : |lY - lY'| ≤ 2 * n * W) :
    2 * lX - lY ≤ 2 * lX' - lY' + 4 * n * W := by
  have a := (abs_le.mp h1).2; have b := (abs_le.mp h2).1
  linarith

/-- The step `|λ| ≤ τ` from the contraction: if `|λ| M ≤ τ M` with `M > 0`, then `|λ| ≤ τ`. -/
theorem contraction_step (l τ M : ℝ) (hM : 0 < M) (h : l * M ≤ τ * M) : l ≤ τ :=
  le_of_mul_le_mul_right h hM

end ChainRange

#print axioms ChainRange.var_le
#print axioms ChainRange.tail_le
#print axioms ChainRange.ratio_le
#print axioms ChainRange.trunc_le
#print axioms ChainRange.contraction_step
