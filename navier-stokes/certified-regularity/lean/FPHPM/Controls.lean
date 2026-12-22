/-
Controls on published formal definitions.

The definitions between the markers are copied verbatim from `lean/Challenge.lean` of
https://github.com/tristanbuckmaster/navier-stokes (commit ad53419de079eb8f95f60313473374624a348546,
L. Alpöge and T. Buckmaster).  They are the definitions in which that package states breakdown without force.
The theorems after the markers are controls of these definitions and say nothing about the claim itself:

* `shear_isSmoothSolution`   positive control: a nonzero smooth periodic datum that does have a global solution in the
                             stated sense, for every viscosity, so the predicate does not exclude all data;
* `drift_isSmoothSolution`   the zero datum has a global periodic-velocity solution `u = t c` for every constant vector `c`
                             (pressure linear in space), so uniqueness fails in this solution class.  A proof of breakdown
                             on the torus in this class has to treat non-periodic pressures.
-/
import Mathlib.Analysis.InnerProductSpace.PiL2
import Mathlib.Analysis.InnerProductSpace.Calculus
import Mathlib.Analysis.Calculus.ContDiff.Basic
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Deriv
import Mathlib.Tactic.FinCases

open scoped ContDiff

noncomputable section

namespace Breakdown
-- BEGIN verbatim
abbrev Space := EuclideanSpace ℝ (Fin 3)

def unitVector (i : Fin 3) : Space := EuclideanSpace.single i 1

def divergenceAt (v : Space → Space) (x : Space) : ℝ :=
  ∑ i : Fin 3, (fderiv ℝ v x (unitVector i)) i

def sumSecondPartialsAt (v : Space → Space) (x : Space) : Space :=
  ∑ i : Fin 3, iteratedFDeriv ℝ 2 v x ![unitVector i, unitVector i]

def gradientAt (p : Space → ℝ) (x : Space) : Space :=
  ∑ i : Fin 3, fderiv ℝ p x (unitVector i) • unitVector i

def advectionAt (v : Space → Space) (x : Space) : Space :=
  fderiv ℝ v x (v x)

structure IsSmoothSolution (ν : ℝ) (u₀ : Space → Space)
    (u : ℝ → Space → Space) (p : ℝ → Space → ℝ) : Prop where
  smooth_velocity : ContDiffOn ℝ ∞ (fun z : ℝ × Space => u z.1 z.2) (Set.Ici 0 ×ˢ Set.univ)
  smooth_pressure : ContDiffOn ℝ ∞ (fun z : ℝ × Space => p z.1 z.2) (Set.Ici 0 ×ˢ Set.univ)
  initial : ∀ x, u 0 x = u₀ x
  momentum : ∀ t > 0, ∀ x,
    deriv (fun τ => u τ x) t + advectionAt (u t) x = ν • sumSecondPartialsAt (u t) x - gradientAt (p t) x
  incompressible : ∀ t > 0, ∀ x, divergenceAt (u t) x = 0
-- END verbatim
end Breakdown

namespace FPHPM.NavierStokes.Controls

open Breakdown

/-- A spatially uniform acceleration balanced by a pressure that is linear in space. -/
theorem drift_isSmoothSolution (ν : ℝ) (c : Space) :
    IsSmoothSolution ν (fun _ => 0) (fun t _ => t • c) (fun _ x => -inner ℝ c x) where
  smooth_velocity := (contDiff_fst.smul contDiff_const).contDiffOn
  smooth_pressure := ((contDiff_const.inner ℝ contDiff_snd).neg).contDiffOn
  initial := fun x => by simp
  momentum := fun t _ x => by
    have h1 : deriv (fun τ : ℝ => τ • c) t = c := by
      have := (hasDerivAt_id t).smul_const c
      simpa using this.deriv
    have h2 : advectionAt (fun _ : Space => t • c) x = 0 := by simp [advectionAt]
    have h3 : sumSecondPartialsAt (fun _ : Space => t • c) x = 0 := by
      simp [sumSecondPartialsAt, iteratedFDeriv_two_apply]
    have h4 : gradientAt (fun y : Space => -inner ℝ c y) x = -c := by
      have hf : HasFDerivAt (fun y : Space => -inner ℝ c y) (-(innerSL ℝ c)) x :=
        ((innerSL ℝ c).hasFDerivAt).neg
      rw [gradientAt, hf.fderiv]
      ext j
      fin_cases j <;>
        simp [Fin.sum_univ_three, unitVector, EuclideanSpace.inner_single_right]
    show deriv (fun τ : ℝ => τ • c) t + advectionAt (fun _ : Space => t • c) x
      = ν • sumSecondPartialsAt (fun _ : Space => t • c) x - gradientAt (fun y : Space => -inner ℝ c y) x
    rw [h1, h2, h3, h4]
    simp
  incompressible := fun t _ x => by simp [divergenceAt]

theorem drift_periodic (c : Space) : ∀ t ≥ (0 : ℝ), ∀ i : Fin 3, ∀ x : Space,
    (fun (t : ℝ) (_ : Space) => t • c) t (x + unitVector i) = (fun (t : ℝ) (_ : Space) => t • c) t x :=
  fun _ _ _ _ => rfl

/-- Uniqueness fails in the class of smooth solutions with periodic velocity and unrestricted pressure. -/
theorem nonunique_with_unrestricted_pressure (ν : ℝ) :
    ∃ (u v : ℝ → Space → Space) (p q : ℝ → Space → ℝ),
      IsSmoothSolution ν (fun _ => 0) u p ∧ IsSmoothSolution ν (fun _ => 0) v q ∧
      (∀ t ≥ 0, ∀ i x, u t (x + unitVector i) = u t x) ∧ (∀ t ≥ 0, ∀ i x, v t (x + unitVector i) = v t x) ∧
      u 1 0 ≠ v 1 0 := by
  refine ⟨_, _, _, _, drift_isSmoothSolution ν 0, drift_isSmoothSolution ν (unitVector 0),
    fun _ _ _ _ => rfl, fun _ _ _ _ => rfl, ?_⟩
  intro h
  have := congrArg (fun v : Space => v 0) h
  simp [unitVector] at this

/-! ### A decaying shear flow -/

/-- The coordinate `x₁` as a continuous linear functional. -/
def coord : Space →L[ℝ] ℝ := EuclideanSpace.proj (1 : Fin 3)

def e0 : Space := unitVector 0

def shearField (A : ℝ) (x : Space) : Space := (A * Real.sin (2 * Real.pi * coord x)) • e0

theorem hasFDerivAt_shear (A : ℝ) (x : Space) :
    HasFDerivAt (shearField A)
      ((A * (2 * Real.pi) * Real.cos (2 * Real.pi * coord x)) • coord.smulRight e0) x := by
  have h1 : HasFDerivAt (fun y : Space => 2 * Real.pi * coord y) ((2 * Real.pi) • coord) x :=
    coord.hasFDerivAt.const_mul (2 * Real.pi)
  have h2 := ((h1.sin).const_mul A).smul_const e0
  refine h2.congr_fderiv ?_
  refine ContinuousLinearMap.ext fun v => ?_
  simp only [ContinuousLinearMap.smulRight_apply, smul_apply, smul_eq_mul, smul_smul]
  congr 1
  ring

theorem fderiv_shear (A : ℝ) : fderiv ℝ (shearField A) =
    fun x => (A * (2 * Real.pi) * Real.cos (2 * Real.pi * coord x)) • coord.smulRight e0 :=
  funext fun x => (hasFDerivAt_shear A x).fderiv

theorem hasFDerivAt_fderiv_shear (A : ℝ) (x : Space) :
    HasFDerivAt (fderiv ℝ (shearField A))
      ((-(A * (2 * Real.pi) ^ 2 * Real.sin (2 * Real.pi * coord x))) •
        coord.smulRight (coord.smulRight e0)) x := by
  rw [fderiv_shear]
  have h1 : HasFDerivAt (fun y : Space => 2 * Real.pi * coord y) ((2 * Real.pi) • coord) x :=
    coord.hasFDerivAt.const_mul (2 * Real.pi)
  have h2 := ((h1.cos).const_mul (A * (2 * Real.pi))).smul_const (coord.smulRight e0)
  refine h2.congr_fderiv ?_
  refine ContinuousLinearMap.ext fun v => ContinuousLinearMap.ext fun w => ?_
  simp only [ContinuousLinearMap.smulRight_apply, smul_apply, smul_eq_mul, smul_smul]
  congr 1
  ring

theorem coord_unit (i : Fin 3) : coord (unitVector i) = if i = 1 then 1 else 0 := by
  fin_cases i <;> simp [coord, unitVector]

theorem coord_e0 : coord e0 = 0 := by simpa [e0] using coord_unit 0

/-- Positive control: a nonzero periodic datum with a global solution, for every viscosity. -/
theorem shear_isSmoothSolution (ν : ℝ) :
    IsSmoothSolution ν (shearField 1)
      (fun t => shearField (Real.exp (-(ν * (2 * Real.pi) ^ 2) * t))) (fun _ _ => 0) where
  smooth_velocity := by
    have h : ContDiff ℝ ∞ (fun z : ℝ × Space =>
        (Real.exp (-(ν * (2 * Real.pi) ^ 2) * z.1) * Real.sin (2 * Real.pi * coord z.2)) • e0) :=
      ((contDiff_const.mul contDiff_fst).exp.mul
        (contDiff_const.mul (coord.contDiff.comp contDiff_snd)).sin).smul contDiff_const
    exact h.contDiffOn
  smooth_pressure := contDiffOn_const
  initial := fun x => by simp
  momentum := fun t _ x => by
    have h1 : deriv (fun τ => shearField (Real.exp (-(ν * (2 * Real.pi) ^ 2) * τ)) x) t
        = (-(ν * (2 * Real.pi) ^ 2)) • shearField (Real.exp (-(ν * (2 * Real.pi) ^ 2) * t)) x := by
      have h := (((hasDerivAt_id t).const_mul (-(ν * (2 * Real.pi) ^ 2))).exp.mul_const
        (Real.sin (2 * Real.pi * coord x))).smul_const e0
      have h' := h.deriv
      simp only [id, mul_one] at h'
      simp only [shearField]
      rw [h', smul_smul]
      ring_nf
    have h2 : advectionAt (shearField (Real.exp (-(ν * (2 * Real.pi) ^ 2) * t))) x = 0 := by
      rw [advectionAt, fderiv_shear]
      simp [shearField, coord_e0]
    have h3 : sumSecondPartialsAt (shearField (Real.exp (-(ν * (2 * Real.pi) ^ 2) * t))) x
        = (-(2 * Real.pi) ^ 2) • shearField (Real.exp (-(ν * (2 * Real.pi) ^ 2) * t)) x := by
      simp only [sumSecondPartialsAt, iteratedFDeriv_two_apply, (hasFDerivAt_fderiv_shear _ x).fderiv]
      simp [Fin.sum_univ_three, coord_unit, shearField, smul_smul]
      ring_nf
    have h4 : gradientAt (fun _ : Space => (0 : ℝ)) x = 0 := by simp [gradientAt]
    rw [h1, h2, h3, h4, smul_smul, add_zero, sub_zero]
    congr 1
    ring
  incompressible := fun t _ x => by
    rw [divergenceAt, fderiv_shear, Fin.sum_univ_three]
    simp only [smul_apply, ContinuousLinearMap.smulRight_apply, coord_unit]
    simp [e0, unitVector]

theorem shear_periodic (A : ℝ) (i : Fin 3) (x : Space) :
    shearField A (x + unitVector i) = shearField A x := by
  have : Real.sin (2 * Real.pi * coord (x + unitVector i)) = Real.sin (2 * Real.pi * coord x) := by
    rw [map_add, coord_unit]
    split_ifs
    · rw [mul_add, mul_one, Real.sin_add_two_pi]
    · rw [add_zero]
  rw [shearField, shearField, this]

theorem shear_ne_zero : ∃ x, shearField 1 x ≠ 0 := by
  refine ⟨(1 / 4 : ℝ) • unitVector 1, fun h => ?_⟩
  have hc : coord ((1 / 4 : ℝ) • unitVector 1) = 1 / 4 := by
    rw [map_smul, coord_unit]; simp
  have h2 : 2 * Real.pi * (1 / 4 : ℝ) = Real.pi / 2 := by ring
  rw [shearField, hc, h2, Real.sin_pi_div_two] at h
  have h1 := congrArg (fun v : Space => v 0) h
  simp [e0, unitVector] at h1

end FPHPM.NavierStokes.Controls
