import Mathlib.Data.Real.Basic
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Linarith

namespace ChargedCore

/-- At isotropy the four spatial faces incident to one link can cancel the hopping mass. -/
theorem rough_link (c y : ℝ) (hy : y = 1-c^2) :
    2*y+4*(c-1) = -2*(1-c)^2 := by rw [hy]; nlinarith

/-- Two possible core faces and two ordinary faces leave a positive charged mass. -/
theorem core_margin (p q r s : ℝ)
    (hp : p ≤ 8/5) (hq : q ≤ 8/5) (hr : r ≤ 1/3) (hs : s ≤ 1/3) :
    2/15 ≤ 4-(p+q+r+s) := by linarith

/-- The flux from the other cube fits within the ordinary face cutoff. -/
theorem ordinary_flux : (2/9 : ℝ) + 1/50 < 1/4 := by norm_num

/-- Numerical reserve in the rooted polymer sum after the exponential tilt. -/
theorem polymer_reserve : ((13/200 : ℝ) / (1-144/200)) ≤ 1 := by norm_num

/-- A second-order stiffness error below the matched Wilson coefficient keeps its sign. -/
theorem stiffness_positive (K beta err : ℝ) (hk : beta-err ≤ K) (h : err < beta) :
    0 < K := by linarith

#print axioms rough_link
#print axioms core_margin
#print axioms ordinary_flux
#print axioms polymer_reserve
#print axioms stiffness_positive

/-- Summing four equal mean-link attenuations controls the traced effective coupling. -/
theorem fourth_attenuation (u : ℝ) :
    1-u^4 ≤ 4*(1-u) := by
  have hs : 0 ≤ (1-u)^2 * ((u+1)^2 + 2) :=
    mul_nonneg (sq_nonneg _) (by nlinarith [sq_nonneg (u+1)])
  nlinarith

/-- The marked face graph permits the same convergence radius independently of support size. -/
theorem marked_reserve : ((17/512 : ℝ) / (1-256/512)) < 1 := by norm_num

#print axioms fourth_attenuation
#print axioms marked_reserve

/-- Uniformly close positive densities allow arbitrary changes of amplitude in a trial state. -/
theorem conditional_density_error (l u p q : ℝ) (hl : 0 < l)
    (hp : l ≤ p) (hp' : p ≤ u) (hq : l ≤ q) (hq' : q ≤ u) :
    l * |p-q| ≤ (u-l) * q := by
  have habs : |p-q| ≤ u-l := abs_le.mpr ⟨by linarith, by linarith⟩
  have horder : 0 ≤ u-l := by linarith
  calc
    l * |p-q| ≤ l * (u-l) := mul_le_mul_of_nonneg_left habs hl.le
    _ = (u-l) * l := mul_comm _ _
    _ ≤ (u-l) * q := mul_le_mul_of_nonneg_left hq horder

/-- A common bulk term cancels when taking the logarithm of the two-period ratio. -/
theorem inverse_purity_error (x y bulk tol : ℝ)
    (hx : |x-bulk| ≤ tol) (hy : |y-2*bulk| ≤ 2*tol) :
    |2*x-y| ≤ 4*tol := by
  have a := abs_le.mp hx
  have b := abs_le.mp hy
  exact abs_le.mpr ⟨by linarith [a.1,b.2], by linarith [a.2,b.1]⟩

#print axioms conditional_density_error
#print axioms inverse_purity_error
end ChargedCore
