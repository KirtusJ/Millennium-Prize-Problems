import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Analysis.InnerProductSpace.Basic

namespace LocalLimit

/-- Signed reflection controls the squared norm in a common real colour frame. -/
theorem mirrorDifference {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
    (x y : E) (h : @inner ℝ E _ x y ≤ 0) : ‖x‖^2 ≤ ‖x-y‖^2 := by
  rw [norm_sub_sq_real]
  nlinarith [sq_nonneg ‖y‖]

/-- The energy integrand of a time-smoothed trial is controlled at half its norm lag. -/
theorem trialIntegrand (j z : ℝ) (hj : 0 < j) :
    z * Real.exp (-2*j*z) ≤ Real.exp (-j*z) / (Real.exp 1 * j) := by
  have h := Real.add_one_le_exp (j*z-1)
  have ht : j*z ≤ Real.exp (j*z-1) := by linarith
  have hm := mul_le_mul_of_nonneg_right ht (Real.exp_pos (-2*j*z+1)).le
  rw [← Real.exp_add] at hm
  ring_nf at hm
  apply (le_div_iff₀ (mul_pos (Real.exp_pos _) hj)).2
  calc
    z * Real.exp (-2*j*z) * (Real.exp 1 * j) =
        j*z*(Real.exp (-2*j*z)*Real.exp 1) := by ring
    _ = j*z*Real.exp (-2*j*z+1) := by rw [Real.exp_add]
    _ ≤ Real.exp (-j*z) := by convert hm using 1 <;> ring_nf

/-- A volume-normalized upper weight per character bounds how few characters can carry a band. -/
theorem characterCount (band cost count volume : ℝ) (hv : 0 < volume)
    (hc : 0 < cost) (mass : band ≤ count * (cost / volume)) :
    band*volume/cost ≤ count := by
  apply (div_le_iff₀ hc).2
  have h := mul_le_mul_of_nonneg_right mass hv.le
  field_simp [hv.ne'] at h
  linarith

#print axioms mirrorDifference
#print axioms trialIntegrand
#print axioms characterCount
end LocalLimit
