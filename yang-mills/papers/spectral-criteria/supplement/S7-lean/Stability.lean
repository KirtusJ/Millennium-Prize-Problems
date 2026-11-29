/-
Algebra of Proposition G.17 (NOTE.md §13; paper Proposition F.11): stability with a small constant.
Lean 4.19.0, Mathlib v4.19.0.
-/
import Mathlib

namespace Stability

/-- If `log Z(n)` and `log Z(2n)` differ from the reference values by `c n + (error at most δ n)` and
`c (2n) + (error at most 2 δ n)`, then `2 log Z(n) − log Z(2n) ≤ 2 log Z₀(n) − log Z₀(2n) + 4 δ n`.
The linear term `c n` cancels exactly. -/
theorem ratio_shift (lZ lZ2 l0 l02 c δ n : ℝ)
    (h1 : |lZ - l0 - c * n| ≤ δ * n) (h2 : |lZ2 - l02 - c * (2 * n)| ≤ δ * (2 * n)) :
    2 * lZ - lZ2 ≤ 2 * l0 - l02 + 4 * δ * n := by
  have a := (abs_le.mp h1).2
  have b := (abs_le.mp h2).1
  nlinarith

/-- The criterion in exponential form: with `ρ₀ = 2 log Z₀(n) − log Z₀(2n) = log(1 + R₀)`, if
`ρ₀ + 4 δ n < log 2` then `2 log Z(n) − log Z(2n) < log 2`, i.e. `Z(n)²/Z(2n) < 2`. -/
theorem criterion (lZ lZ2 l0 l02 c δ n : ℝ)
    (h1 : |lZ - l0 - c * n| ≤ δ * n) (h2 : |lZ2 - l02 - c * (2 * n)| ≤ δ * (2 * n))
    (hsmall : 2 * l0 - l02 + 4 * δ * n < Real.log 2) :
    2 * lZ - lZ2 < Real.log 2 :=
  lt_of_le_of_lt (ratio_shift lZ lZ2 l0 l02 c δ n h1 h2) hsmall

/-- One-sided version (as for a positive perturbation `Z = Z₀ (1 + E)` with `E ≥ 0`): only the upper
bound at `n` and the lower bound at `2n` are used. If `log Z(n) − log Z₀(n) ≤ εₙ` and `0 ≤ log Z(2n) − log Z₀(2n)`,
then `2 log Z(n) − log Z(2n) ≤ 2 log Z₀(n) − log Z₀(2n) + 2 εₙ`. -/
theorem one_sided (lZ lZ2 l0 l02 εn : ℝ)
    (hn : lZ - l0 ≤ εn) (h2n : 0 ≤ lZ2 - l02) :
    2 * lZ - lZ2 ≤ 2 * l0 - l02 + 2 * εn := by
  linarith

end Stability

#print axioms Stability.ratio_shift
#print axioms Stability.criterion
#print axioms Stability.one_sided
