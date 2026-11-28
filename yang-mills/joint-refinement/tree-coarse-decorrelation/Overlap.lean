import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Tactic.Linarith

namespace Millennium.G4.Overlap

/-- A variance component receives one count per active coordinate. -/
theorem boundedOrder {ι : Type*} (I : Finset ι) (order w : ι → ℝ) (m : ℝ)
    (hw : ∀ i ∈ I, 0 ≤ w i) (hm : ∀ i ∈ I, order i ≤ m) :
    (∑ i ∈ I, order i * w i) ≤ m * ∑ i ∈ I, w i := by
  rw [Finset.mul_sum]
  exact Finset.sum_le_sum (fun i hi => mul_le_mul_of_nonneg_right (hm i hi) (hw i hi))

/-- Removing the high spectral tail loses at most one in the scaled test. -/
theorem scaledLower (s R A : ℝ) (hs : 0 < s) (h : R⁻¹ ≤ A + s⁻¹) :
    s / R - 1 ≤ s * A := by
  have h' := mul_le_mul_of_nonneg_left h hs.le
  rw [mul_add, mul_inv_cancel₀ hs.ne'] at h'
  rw [div_eq_mul_inv]
  linarith

#print axioms boundedOrder
#print axioms scaledLower
end Millennium.G4.Overlap
