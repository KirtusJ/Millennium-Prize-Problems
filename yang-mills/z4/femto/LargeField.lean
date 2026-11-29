/-
Algebra of Lemma G.18 (NOTE.md §14; paper Proposition F.12): removing rough configurations from the ratio.
Lean 4.19.0, Mathlib v4.19.0.
-/
import Mathlib

namespace LargeField

/-- Exact identity: if `Zs₁ = Z₁ (1 − p₁)` and `Zs₂ = Z₂ (1 − p₂)` (small-field parts, `p` the probability of a rough
configuration, `p < 1`), then `Z₁²/Z₂ = (Zs₁²/Zs₂) · (1 − p₂)/(1 − p₁)²`. -/
theorem ratio_identity (Z₁ Z₂ p₁ p₂ : ℝ) (hZ₂ : 0 < Z₂) (hp₁ : p₁ < 1) (hp₂ : p₂ < 1) :
    Z₁ ^ 2 / Z₂ = (Z₁ * (1 - p₁)) ^ 2 / (Z₂ * (1 - p₂)) * ((1 - p₂) / (1 - p₁) ^ 2) := by
  have a : (1 - p₁) ≠ 0 := by linarith
  have b : (1 - p₂) ≠ 0 := by linarith
  field_simp
  ring

/-- Two-sided consequence: with `0 ≤ p₁, p₂ ≤ p < 1`, the ratio lies between `(1 − p)` and `1/(1 − p)²` times the
small-field ratio `x`. -/
theorem ratio_bounds (x p₁ p₂ p : ℝ) (hx : 0 ≤ x) (h₁ : 0 ≤ p₁) (h₁' : p₁ ≤ p) (h₂ : 0 ≤ p₂) (h₂' : p₂ ≤ p)
    (hp : p < 1) :
    x * (1 - p) ≤ x * ((1 - p₂) / (1 - p₁) ^ 2) ∧ x * ((1 - p₂) / (1 - p₁) ^ 2) ≤ x / (1 - p) ^ 2 := by
  have q1 : 0 < 1 - p₁ := by linarith
  have q : 0 < 1 - p := by linarith
  have hsq : (1 - p₁) ^ 2 ≤ 1 := by nlinarith
  have hsq' : (1 - p) ^ 2 ≤ (1 - p₁) ^ 2 := by nlinarith
  constructor
  · apply mul_le_mul_of_nonneg_left _ hx
    rw [le_div_iff₀ (by positivity)]
    nlinarith
  · rw [div_eq_mul_one_div x]
    apply mul_le_mul_of_nonneg_left _ hx
    rw [div_le_div_iff₀ (by positivity) (by positivity)]
    nlinarith

/-- The step `s ≤ φ²/2` from `1 − cos φ ≤ φ²/2`, and the triangle bound `φ_p ≤ 4ρ`:
`(4ρ)²/2 = 8ρ²`. -/
theorem eight_rho (ρ : ℝ) : (4 * ρ) ^ 2 / 2 = 8 * ρ ^ 2 := by ring

end LargeField

#print axioms LargeField.ratio_identity
#print axioms LargeField.ratio_bounds
#print axioms LargeField.eight_rho
