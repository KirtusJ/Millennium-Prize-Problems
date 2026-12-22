/-
The hypotheses of the Galerkin theorems are satisfiable by nonzero solutions: a single decaying mode.
-/
import FPHPM.APosteriori
import Mathlib.Analysis.SpecialFunctions.ExpDeriv

open Set

namespace FPHPM.NavierStokes

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℂ E]
variable {G : Type*} [AddCommGroup G] [DecidableEq G]

theorem lerayProj_zero (k : E) : lerayProj k 0 = 0 := by simp [lerayProj]

theorem single_mode_isGalerkinSolution (ν T : ℝ) (K : G → E) {k₀ : G} (hk₀ : k₀ ≠ 0) (c : E) :
    IsGalerkinSolution {k₀} ν T K
      (fun t k => if k = k₀ then Real.exp (-(ν * ‖K k₀‖ ^ 2) * t) • c else 0) where
  support := fun t k hk => if_neg (by simpa using hk)
  continuous := fun k hk => by
    obtain rfl : k = k₀ := by simpa using hk
    simp only [if_true]
    exact ((Real.continuous_exp.comp (continuous_const.mul continuous_id)).smul continuous_const).continuousOn
  equation := fun t _ k hk => by
    obtain rfl : k = k₀ := by simpa using hk
    have hforce : galerkinForce {k} K
        (fun j => if j = k then Real.exp (-(ν * ‖K k‖ ^ 2) * t) • c else 0) k = 0 := by
      have h0 : (0 : G) ≠ k := fun h => hk₀ h.symm
      simp [galerkinForce, h0, lerayProj_zero]
    rw [hforce, add_zero]
    simp only [if_true]
    have h := (((hasDerivAt_id t).const_mul (-(ν * ‖K k‖ ^ 2))).exp).smul_const c
    refine (h.congr_deriv ?_).hasDerivWithinAt
    simp only [id, mul_one]
    rw [← neg_smul, smul_smul, mul_comm]

/-- The hypotheses of `galerkin_critical_norm_le` hold for a nonzero solution whenever the datum is small. -/
theorem critical_hypotheses_nonvacuous {ν : ℝ} (hν : 0 < ν) (T : ℝ) (K : G → E) {k₀ : G} (hk₀ : k₀ ≠ 0)
    (hK : K k₀ ≠ 0) (e : E) (he : e ≠ 0) :
    ∃ a : ℝ → G → E, IsGalerkinSolution {k₀} ν T K a ∧ a 0 k₀ ≠ 0 ∧
      ∑ k ∈ ({k₀} : Finset G), ‖K k‖⁻¹ * ‖a 0 k‖ < ν := by
  have hKn : 0 < ‖K k₀‖ := norm_pos_iff.2 hK
  have hen : 0 < ‖e‖ := norm_pos_iff.2 he
  have hs : 0 < ν * ‖K k₀‖ / (2 * ‖e‖) := by positivity
  refine ⟨_, single_mode_isGalerkinSolution ν T K hk₀ ((ν * ‖K k₀‖ / (2 * ‖e‖)) • e), ?_, ?_⟩
  · simpa using ⟨⟨hν.ne', hK⟩, he⟩
  · simp only [Finset.sum_singleton, if_true, mul_zero, Real.exp_zero, one_smul]
    rw [norm_smul, Real.norm_of_nonneg hs.le]
    have : ‖K k₀‖⁻¹ * (ν * ‖K k₀‖ / (2 * ‖e‖) * ‖e‖) = ν / 2 := by field_simp
    rw [this]; linarith

end FPHPM.NavierStokes
