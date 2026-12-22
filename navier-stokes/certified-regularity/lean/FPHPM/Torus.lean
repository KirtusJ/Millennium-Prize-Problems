/-
The critical Galerkin bound on the torus, in coordinates: frequencies `ℤ³`, amplitudes `ℂ³`, wave vector `k ↦ (k₁,k₂,k₃)`.
-/
import FPHPM.CriticalGalerkin
import Mathlib.Analysis.InnerProductSpace.PiL2

namespace FPHPM.NavierStokes

abbrev Frequency := Fin 3 → ℤ
abbrev Amplitude := EuclideanSpace ℂ (Fin 3)

/-- The wave vector of a frequency. -/
noncomputable def waveVector (k : Frequency) : Amplitude := WithLp.toLp 2 fun i => (k i : ℂ)

theorem waveVector_ne_zero {k : Frequency} (hk : k ≠ 0) : waveVector k ≠ 0 := by
  intro h
  apply hk
  funext i
  have := congrArg (fun v : Amplitude => v i) h
  simpa [waveVector] using this

/-- The squared length of the wave vector is `k₁² + k₂² + k₃²`. -/
theorem norm_waveVector_sq (k : Frequency) :
    ‖waveVector k‖ ^ 2 = (k 0 : ℝ) ^ 2 + (k 1 : ℝ) ^ 2 + (k 2 : ℝ) ^ 2 := by
  rw [EuclideanSpace.norm_sq_eq]
  simp [waveVector, Fin.sum_univ_three]

/-- The pairing in the quadratic term is the Euclidean product `k · a`, without conjugation of `a`. -/
theorem inner_waveVector (k : Frequency) (a : Amplitude) :
    inner ℂ (waveVector k) a = (k 0 : ℂ) * a 0 + (k 1 : ℂ) * a 1 + (k 2 : ℂ) * a 2 := by
  simp [waveVector, PiLp.inner_apply, Fin.sum_univ_three, mul_comm]

/-- **Uniform critical bound for Galerkin truncations of the periodic Navier–Stokes equations.** -/
theorem torus_galerkin_critical_norm_le {S : Finset Frequency} (hS : (0 : Frequency) ∉ S) {ν T : ℝ} (hν : 0 ≤ ν)
    {a : ℝ → Frequency → Amplitude} (ha : IsGalerkinSolution S ν T waveVector a)
    (h0 : ∑ k ∈ S, ‖waveVector k‖⁻¹ * ‖a 0 k‖ < ν) :
    ∀ t ∈ Set.Icc 0 T, ∑ k ∈ S, ‖waveVector k‖⁻¹ * ‖a t k‖ ≤ ∑ k ∈ S, ‖waveVector k‖⁻¹ * ‖a 0 k‖ :=
  galerkin_critical_norm_le hν (fun _ hk => waveVector_ne_zero fun h => hS (h ▸ hk)) ha h0

end FPHPM.NavierStokes
