import Mathlib.Analysis.Normed.Ring.Basic
import Mathlib.Topology.Instances.Real.Lemmas
import Mathlib.Topology.Algebra.Order.LiminfLimsup
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NoncommRing
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

namespace RoughTransfer
open Filter

/-- The scalar final step after taking the roots of the replicated traces. -/
theorem trace_root_limit (u v : ℕ → ℝ) (d s e : ℝ)
    (hu : Tendsto u atTop (nhds d)) (hv : Tendsto v atTop (nhds s))
    (h : ∀ j, u j ≤ e * v j) : d ≤ e*s := by
  exact le_of_tendsto_of_tendsto' hu (tendsto_const_nhds.mul hv) h

/-- Losses from the two normalizations after passing from slab to paired slab. -/
theorem normalization (s t e raw : ℝ) (hs : 0 < s)
    (diff : s-t ≤ e*s) (herr : raw ≤ 2*e*s^2) :
    (raw+s^2-t^2)/s^2 ≤ 4*e := by
  apply (div_le_iff₀ (sq_pos_of_pos hs)).2
  have hd := mul_le_mul_of_nonneg_right diff (le_of_lt hs)
  nlinarith [sq_nonneg (s-t)]

/-- Noncommuting normalized transfers telescope without a commutation hypothesis. -/
theorem power_distance {A : Type*} [NormedRing A] [NormOneClass A]
    (x y : A) (e : ℝ) (hx : ‖x‖ ≤ 1) (hy : ‖y‖ ≤ 1) (hxy : ‖x-y‖ ≤ e)
    (m : ℕ) : ‖x^m-y^m‖ ≤ (m:ℝ)*e := by
  have ypow (n : ℕ) : ‖y^n‖ ≤ 1 := by
    induction n with
    | zero => simp
    | succ n ih =>
      rw [pow_succ]
      calc
        ‖y^n*y‖ ≤ ‖y^n‖*‖y‖ := norm_mul_le _ _
        _ ≤ 1*1 := mul_le_mul ih hy (norm_nonneg _) zero_le_one
        _ = 1 := one_mul _
  induction m with
  | zero => simp
  | succ n ih =>
    rw [pow_succ, pow_succ]
    have split : x^n*x-y^n*y = (x^n-y^n)*x + y^n*(x-y) := by noncomm_ring
    rw [split]
    calc
      _ ≤ ‖(x^n-y^n)*x‖ + ‖y^n*(x-y)‖ := norm_add_le _ _
      _ ≤ ‖x^n-y^n‖*‖x‖ + ‖y^n‖*‖x-y‖ := add_le_add (norm_mul_le _ _) (norm_mul_le _ _)
      _ ≤ ‖x^n-y^n‖*1 + 1*e := add_le_add
        (mul_le_mul_of_nonneg_left hx (norm_nonneg _))
        (mul_le_mul (ypow n) hxy (norm_nonneg _) zero_le_one)
      _ ≤ (↑(n+1):ℝ)*e := by simpa [Nat.cast_add, add_mul] using add_le_add_right ih e

/-- A positive mixture has a bounded observable error after conditioning on its good part. -/
theorem restriction (m g b p A : ℝ) (hm : m = (1-p)*g + p*b)
    (hp : 0 ≤ p) (hg : -A ≤ g ∧ g ≤ A) (hb : -A ≤ b ∧ b ≤ A) :
    |m-g| ≤ 2*A*p := by
  rw [hm]
  apply abs_le.mpr
  constructor
  · nlinarith [mul_nonneg hp (show 0 ≤ b-g+2*A by linarith [hg.2,hb.1])]
  · nlinarith [mul_nonneg hp (show 0 ≤ g-b+2*A by linarith [hg.1,hb.2])]

/-- Rational lower enclosures of pi and sqrt two suffice for the spatial-slice margin. -/
theorem slope_margin (p r : ℝ) (hp : 333/106 ≤ p) (hr : 239/169 ≤ r) :
    11*(22-10*r) < 9*p^2 := by
  have h1 : 0 ≤ p-333/106 := by linarith
  have h2 : 0 ≤ p+333/106 := by linarith
  nlinarith [mul_nonneg h1 h2]

#print axioms trace_root_limit
#print axioms normalization
#print axioms power_distance
#print axioms restriction
#print axioms slope_margin
end RoughTransfer
