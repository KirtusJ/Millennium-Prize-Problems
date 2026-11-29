import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Millennium.G4.LoopComparison

/-- Pulling both quadratic forms back by the same surjection preserves their order. -/
theorem compareAll {E V : Type*} (d : E → V) (onto : Function.Surjective d)
    (early late : V → ℝ) (r : ℝ) :
    (∀ x, late (d x) ≤ r * early (d x)) ↔ (∀ y, late y ≤ r * early y) := by
  constructor
  · intro h y
    obtain ⟨x, hx⟩ := onto y
    exact hx ▸ h x
  · intro h x
    exact h (d x)

/-- Evaluate the cutoff and limiting forms in the same unit direction. -/
theorem absorbTails (r a b aK bK ea eb : ℝ) (hr : 0 ≤ r)
    (ha : aK - a ≤ ea) (hb : b - bK ≤ eb)
    (margin : bK + r*ea + eb ≤ r*aK) : b ≤ r*a := by
  nlinarith [mul_nonneg hr (sub_nonneg.mpr ha)]

/-- Centering uses the mean of the squared defining trace in the same law. -/
theorem centeredAdjoint (q meanSquare : ℝ) :
    (1-q^2) - (1-meanSquare) =
      -(3/4 : ℝ) * (((4*q^2-1)/3) - ((4*meanSquare-1)/3)) := by
  ring

/-- The scalar estimate for a positive one-step transfer at every discrete lag. -/
theorem oneStepBound (r : ℕ) (x : ℝ) (hx : 0 ≤ x) (hx1 : x ≤ 1) :
    ((r : ℝ)+1)*(1-x)*x^r ≤ 1-x^(r+1) := by
  induction r with
  | zero => simp
  | succ n ih =>
    have hp : x^(n+1) ≤ 1 := pow_le_one₀ hx hx1
    have ht := mul_nonneg (sub_nonneg.mpr hx1) (sub_nonneg.mpr hp)
    have hm := mul_le_mul_of_nonneg_left ih hx
    simp only [Nat.cast_succ, pow_succ] at ht hm ⊢
    nlinarith

#print axioms compareAll
#print axioms absorbTails
#print axioms centeredAdjoint
#print axioms oneStepBound
end Millennium.G4.LoopComparison
