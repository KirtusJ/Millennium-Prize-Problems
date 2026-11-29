import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

/-! Scalar steps for the two-cut Wilson-loop test, after the finite-volume measure identities. -/
namespace SeparatedIncrement

/-- A difference over n cells is bounded by n times a common bound for each loss. -/
theorem window (n : ℕ) (C : ℕ → ℝ) (D : ℝ)
    (step : ∀ j < n, C j - C (j+1) ≤ D) : C 0 - C n ≤ (n:ℝ)*D := by
  induction n with
  | zero => simp
  | succ n ih =>
    have h := ih (fun j hj => step j (Nat.lt_trans hj (Nat.lt_succ_self n)))
    have hs := step n (Nat.lt_succ_self n)
    push_cast
    linarith

/-- The two-seam square is bounded by the delay-window loss if the late pair decreases. -/
theorem late_return (a b c J nD : ℝ) (square : J = a-2*b+c)
    (late : c ≤ b) (early : a-b ≤ nD) : J ≤ nD := by linarith

/-- A centered seam projection lower-bounds the normalized pair difference. -/
theorem witness (K V n M J D : ℝ) (hK : 0 < K) (hV : 0 < V) (hn : 0 < n)
    (projected : M^2 ≤ V*J) (window_bound : J ≤ n*(K*D)) :
    M^2 / (K*V*n) ≤ D := by
  apply (div_le_iff₀ (mul_pos (mul_pos hK hV) hn)).2
  have h := projected.trans (mul_le_mul_of_nonneg_left window_bound hV.le)
  calc
    M^2 ≤ V*(n*(K*D)) := h
    _ = D*(K*V*n) := by ring

/-- At d=R/2 the reverse Cauchy bound uses the normalized near correlation. -/
theorem base_reverse (K H J D : ℝ) (hK : 0 < K)
    (cs : (K*D)^2 ≤ (K*H)*J) : D^2 ≤ H*(J/K) := by
  have h : K*D^2 ≤ H*J := by
    apply (mul_le_mul_left hK).mp
    nlinarith only [cs]
  rw [← mul_div_assoc]
  apply (le_div_iff₀ hK).2
  simpa [mul_comm] using h

#print axioms window
#print axioms late_return
#print axioms witness
#print axioms base_reverse
end SeparatedIncrement
