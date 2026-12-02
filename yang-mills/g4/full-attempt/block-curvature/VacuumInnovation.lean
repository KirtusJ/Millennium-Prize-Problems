import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

namespace VacuumInnovation

/-- Exact horizontal Rayleigh quotient after paying for both temporal layers. -/
theorem electric_allowance :
    (17256 + 2 * 2536 - (4 / 3 : ℝ) * 16900) / 2536 = -77 / 951 ∧
    (-77 / 951 : ℝ) < -1 / 25 := by norm_num

/-- Total variance equals the average within-component variance plus the variance of means. -/
theorem mixture_floor (d within between total : ℝ)
    (ht : total = within + between) (hp : d * between ≤ 2 * within) :
    d * total ≤ (2 + d) * within := by
  rw [ht]
  nlinarith

/-- Squared-norm calculation for a common reference direction for the staples. -/
theorem common_direction (H u R j s : ℝ)
    (hj : 2 * H * j = R ^ 2) (hs : 0 ≤ H + u + j)
    (h : s ^ 2 ≤ H ^ 2 + 2 * H * u + R ^ 2) : s ≤ H + u + j := by
  by_contra! hbad
  have hz : 0 < (s - (H + u + j)) * (s + (H + u + j)) :=
    mul_pos (by linarith) (by linarith)
  nlinarith [sq_nonneg (u + j)]

/-- A rational lower bound on pi suffices for the spatial multiplicity
and the five-link overlap on the specified bare trajectory. -/
theorem strict_exponents (p : ℝ) (hp : 157 / 50 ≤ p) :
    (257 / 32 : ℝ) * 11 < 9 * p ^ 2 ∧ 10 * 11 < (39 / 10 : ℝ) * 3 * p ^ 2 := by
  constructor <;> nlinarith [sq_nonneg (p - 157 / 50)]

#print axioms electric_allowance
#print axioms mixture_floor
#print axioms common_direction
#print axioms strict_exponents

/-- Integrating a good-pair overlap and the exceptional-pair contribution. -/
theorem exceptional_variance (d within between bad bound total : ℝ)
    (ht : total = within + between)
    (hp : d * between ≤ 2 * within + 4 * d * bound * bad) :
    d * total ≤ (2 + d) * within + 4 * d * bound * bad := by
  rw [ht]
  nlinarith

#print axioms exceptional_variance
end VacuumInnovation
