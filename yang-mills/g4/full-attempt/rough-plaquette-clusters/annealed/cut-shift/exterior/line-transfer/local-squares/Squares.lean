import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Field
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

open scoped BigOperators

namespace LocalSquares

/-- The row and column budgets bound every real weighted pair sum. -/
theorem pair_budget {ι : Type*} [Fintype ι] (a : ι → ℝ) (w : ι → ι → ℝ)
    (M : ℝ) (hw : ∀ i j, 0 ≤ w i j)
    (hr : ∀ i, (∑ j, w i j) ≤ M) (hc : ∀ j, (∑ i, w i j) ≤ M) :
    (∑ i, ∑ j, w i j * (a i * a j)) ≤ M * ∑ i, (a i)^2 := by
  have term (i j : ι) : 2 * (w i j * (a i * a j)) ≤
      w i j * (a i)^2 + w i j * (a j)^2 := by
    nlinarith [mul_nonneg (hw i j) (sq_nonneg (a i - a j))]
  have h := Finset.sum_le_sum (s := Finset.univ) (fun i _ =>
    Finset.sum_le_sum (s := Finset.univ) (fun j _ => term i j))
  have row : (∑ i, ∑ j, w i j * (a i)^2) ≤ ∑ i, M * (a i)^2 := by
    apply Finset.sum_le_sum
    intro i _
    rw [← Finset.sum_mul]
    exact mul_le_mul_of_nonneg_right (hr i) (sq_nonneg _)
  have col : (∑ i, ∑ j, w i j * (a j)^2) ≤ ∑ j, M * (a j)^2 := by
    rw [Finset.sum_comm]
    apply Finset.sum_le_sum
    intro j _
    rw [← Finset.sum_mul]
    exact mul_le_mul_of_nonneg_right (hc j) (sq_nonneg _)
  simp only [← Finset.mul_sum, Finset.sum_add_distrib] at h
  rw [← Finset.mul_sum] at row col
  linarith

/-- Losing a factor four in amplitude and splitting two groups costs at most 32 in energy. -/
theorem quarter_overlap (a b c : ℝ) (hc : 0 ≤ c) (h : c/4 ≤ a+b) :
    c^2/32 ≤ a^2+b^2 := by
  have t : 0 ≤ (a+b-c/4)*(a+b+c/4) :=
    mul_nonneg (by linarith) (by linarith)
  nlinarith [sq_nonneg (a-b)]

#print axioms pair_budget
#print axioms quarter_overlap
end LocalSquares
