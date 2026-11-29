import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Scalar and finite counting steps in the delayed Wilson response and partition tests. -/
namespace FlowedResponse
open Finset

/-- Paired thermal eigenvalues give a nonnegative near-minus-far weight. -/
theorem thermal_weight (x z : ℝ) (hx : 0 ≤ x) (hx1 : x ≤ 1) (hz1 : z ≤ 1) :
    0 ≤ (x + x^2*z) - (x^2 + x*z) := by
  have eq : (x + x^2*z) - (x^2 + x*z) = x*(1-x)*(1-z) := by ring
  rw [eq]
  exact mul_nonneg (mul_nonneg hx (sub_nonneg.2 hx1)) (sub_nonneg.2 hz1)

/-- The signed response stays above this margin if the diagonal residual is controlled. -/
theorem signed_margin (M L e : ℝ) (hL : 0 ≤ L) (he : 0 ≤ e)
    (cs : (M-L)^2 ≤ (e*L)^2) : (1-e)*L ≤ M := by
  by_contra! hbad
  have hpos : 0 < L-M-e*L := by linarith
  have hnon : 0 ≤ e*L := mul_nonneg he hL
  have hsum : 0 < L-M+e*L := by linarith
  nlinarith [mul_pos hpos hsum]

/-- The sum of all dyadic truncation radii up to the interaction diameter is at most twice it. -/
theorem dyadic_count (d n : ℕ) :
    (∑ j ∈ range n, if 2^j ≤ d then 2^j else 0) < 2^n ∧
    (∑ j ∈ range n, if 2^j ≤ d then 2^j else 0) ≤ 2*d := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [sum_range_succ, pow_succ]
    split_ifs with h
    · omega
    · omega

/-- Jensen's cubic step with elementary nonnegative summands. -/
theorem weighted_cube {ι : Type*} (s : Finset ι) (w x : ι → ℝ) (m : ℝ)
    (hw : ∀ i ∈ s, 0 ≤ w i) (hx : ∀ i ∈ s, 0 ≤ x i) (hm : 0 ≤ m)
    (unit : ∑ i ∈ s, w i = 1) (mean : ∑ i ∈ s, w i*x i = m) :
    m^3 ≤ ∑ i ∈ s, w i*(x i)^3 := by
  have h := Finset.sum_nonneg (s := s) (f := fun i => w i*((x i-m)^2*(x i+2*m)))
    (fun i hi => mul_nonneg (hw i hi) (mul_nonneg (sq_nonneg _) (by linarith [hx i hi])))
  have factor (i : ι) :
      w i*((x i-m)^2*(x i+2*m)) = w i*(x i)^3 - (w i*x i)*(3*m^2) + w i*(2*m^3) := by ring
  simp only [factor, Finset.sum_add_distrib, Finset.sum_sub_distrib, ← Finset.sum_mul, mean, unit] at h
  nlinarith only [h]

/-- The physical ratio decreases upon doubling the number of time steps. -/
theorem purity_doubling (A B C : ℝ) (hB : 0 < B) (hC : 0 < C)
    (moment : B^3 ≤ A^2*C) : B^2/C ≤ A^2/B := by
  apply (div_le_div_iff₀ hC hB).2
  simpa [pow_succ] using moment

#print axioms thermal_weight
#print axioms signed_margin
#print axioms dyadic_count
#print axioms weighted_cube
#print axioms purity_doubling
end FlowedResponse
