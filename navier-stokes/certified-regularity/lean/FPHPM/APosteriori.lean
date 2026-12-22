/-
A-posteriori comparison for Galerkin truncations of the Navier–Stokes equations.

`a` solves the truncated system on the finite frequency set `S`; `v` is any computed field that satisfies it up to a
residual `R`.  If the linearization about `v` has weighted column sums `C`, then the weighted distance
`Σ |K k|⁻¹ |a_k - v_k|` stays below every strict majorant of the scalar comparison equation that does not exceed `η`.
All constants are equal to one and none depends on `S`.
-/
import FPHPM.CriticalGalerkin

open Set Filter Topology

namespace FPHPM.NavierStokes

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℂ E]
variable {G : Type*} [AddCommGroup G]

local notation "⟪" x ", " y "⟫" => inner ℂ x y

theorem lerayProj_add (k x y : E) : lerayProj k (x + y) = lerayProj k x + lerayProj k y := by
  simp only [lerayProj, inner_add_right, add_div, add_smul]
  abel

/-- The bilinear form of the truncated equations. -/
noncomputable def galerkinBilin (S : Finset G) (K : G → E) (a b : G → E) (k : G) : E :=
  -lerayProj (K k) (∑ j ∈ S, (Complex.I * ⟪K k, a j⟫) • b (k - j))

theorem galerkinForce_add (S : Finset G) (K : G → E) (v w : G → E) (k : G) :
    galerkinForce S K (fun j => v j + w j) k =
      galerkinForce S K v k + (galerkinBilin S K v w k + galerkinBilin S K w v k) + galerkinForce S K w k := by
  have h : ∑ j ∈ S, (Complex.I * ⟪K k, v j + w j⟫) • (v (k - j) + w (k - j)) =
      ((∑ j ∈ S, (Complex.I * ⟪K k, v j⟫) • v (k - j)) + ∑ j ∈ S, (Complex.I * ⟪K k, v j⟫) • w (k - j)) +
      ((∑ j ∈ S, (Complex.I * ⟪K k, w j⟫) • v (k - j)) + ∑ j ∈ S, (Complex.I * ⟪K k, w j⟫) • w (k - j)) := by
    simp only [← Finset.sum_add_distrib]
    refine Finset.sum_congr rfl fun j _ => ?_
    rw [inner_add_right, mul_add, add_smul, smul_add, smul_add]
  simp only [galerkinForce, galerkinBilin]
  rw [h, lerayProj_add, lerayProj_add, lerayProj_add]
  abel

/-- A field that satisfies the truncated equations up to the residual `R`. -/
structure IsApproximateSolution (S : Finset G) (ν T : ℝ) (K : G → E) (v R : ℝ → G → E) : Prop where
  support : ∀ t, ∀ k ∉ S, v t k = 0
  continuous : ∀ k ∈ S, ContinuousOn (fun t => v t k) (Icc 0 T)
  equation : ∀ t ∈ Ico 0 T, ∀ k ∈ S,
    HasDerivWithinAt (fun s => v s k)
      (-((ν * ‖K k‖ ^ 2) • v t k) + galerkinForce S K (v t) k + R t k) (Ici t) t

variable [DecidableEq G]

/-- **A-posteriori bound, uniform in the truncation.** -/
theorem galerkin_aposteriori {S : Finset G} {ν η T : ℝ} {K : G → E} {a v R : ℝ → G → E}
    {C : ℝ → G → ℝ} {lam ρ B B' : ℝ → ℝ} (hν : 0 ≤ ν) (hK : ∀ k ∈ S, K k ≠ 0)
    (ha : IsGalerkinSolution S ν T K a) (hv : IsApproximateSolution S ν T K v R)
    -- weighted column sums of the linearization about `v`, applied to the difference
    (hC : ∀ t ∈ Ico 0 T, ∑ k ∈ S, ‖K k‖⁻¹ * ‖galerkinBilin S K (v t) (fun j => a t j - v t j) k
        + galerkinBilin S K (fun j => a t j - v t j) (v t) k‖ ≤ ∑ m ∈ S, C t m * ‖a t m - v t m‖)
    -- growth rate: `|m| (C m - (ν - η)|m|) ≤ lam`
    (hlam : ∀ t ∈ Ico 0 T, ∀ m ∈ S, C t m ≤ lam t * ‖K m‖⁻¹ + (ν - η) * ‖K m‖)
    (hρ : ∀ t ∈ Ico 0 T, ∑ k ∈ S, ‖K k‖⁻¹ * ‖R t k‖ ≤ ρ t)
    (hBc : ContinuousOn B (Icc 0 T)) (hB : ∀ t ∈ Ico 0 T, HasDerivWithinAt B (B' t) (Ici t) t)
    (hBη : ∀ t ∈ Icc 0 T, B t ≤ η) (hstrict : ∀ t ∈ Ico 0 T, lam t * B t + ρ t < B' t)
    (h0 : ∑ k ∈ S, ‖K k‖⁻¹ * ‖a 0 k - v 0 k‖ ≤ B 0) :
    ∀ t ∈ Icc 0 T, ∑ k ∈ S, ‖K k‖⁻¹ * ‖a t k - v t k‖ ≤ B t := by
  have hκ : ∀ k ∈ S, 0 < ‖K k‖ := fun k hk => norm_pos_iff.2 (hK k hk)
  -- the remainder in the equation of the difference
  set N : ℝ → G → E := fun t k =>
    (galerkinBilin S K (v t) (fun j => a t j - v t j) k + galerkinBilin S K (fun j => a t j - v t j) (v t) k)
      + galerkinForce S K (fun j => a t j - v t j) k - R t k with hN
  refine perturbation_le_majorant (X := fun t => ∑ k ∈ S, ‖K k‖⁻¹ * ‖a t k - v t k‖)
    (D := fun t => ∑ k ∈ S, ‖K k‖⁻¹ * (-(ν * ‖K k‖ ^ 2 * ‖a t k - v t k‖) + ‖N t k‖))
    (lam := lam) (ρ := ρ) (η := η) ?_ ?_ ?_ hBc hB hBη hstrict h0
  · exact continuousOn_finsetSum _ fun k hk =>
      continuousOn_const.mul ((ha.continuous k hk).sub (hv.continuous k hk)).norm
  · intro x hx r hr
    refine Eventually.frequently ?_
    refine sum_slope_lt S (φ := fun k t => ‖a t k - v t k‖) (fun k hk => inv_nonneg.2 (hκ k hk).le) ?_ hr
    intro k hk ζ hζ
    refine norm_slope_lt (f := fun t => a t k - v t k) (n := N x k) (by positivity) ?_ hζ
    refine ((ha.equation x hx k hk).sub (hv.equation x hx k hk)).congr_deriv ?_
    have hsplit : galerkinForce S K (a x) k =
        galerkinForce S K (v x) k + (galerkinBilin S K (v x) (fun j => a x j - v x j) k
          + galerkinBilin S K (fun j => a x j - v x j) (v x) k)
          + galerkinForce S K (fun j => a x j - v x j) k := by
      rw [← galerkinForce_add]
      congr 1
      funext j
      abel
    have halg : ∀ (c : ℝ) (y z f p q r : E),
        -(c • y) + (f + p + q) - (-(c • z) + f + r) = -(c • (y - z)) + (p + q - r) := by
      intro c y z f p q r
      rw [smul_sub]
      abel
    rw [hsplit]
    exact halg _ _ _ _ _ _ _
  · intro x hx hxη
    set u : G → ℝ := fun k => ‖a x k - v x k‖ with hu
    have hu0 : ∀ k, 0 ≤ u k := fun k => norm_nonneg _
    have huS : ∀ k ∉ S, u k = 0 := fun k hk => by simp [hu, ha.support x k hk, hv.support x k hk]
    have h1 : ∀ k ∈ S, ‖K k‖⁻¹ * (-(ν * ‖K k‖ ^ 2 * ‖a x k - v x k‖) + ‖N x k‖)
        ≤ -(ν * (‖K k‖ * u k)) + (‖K k‖⁻¹ * ‖galerkinBilin S K (v x) (fun j => a x j - v x j) k
          + galerkinBilin S K (fun j => a x j - v x j) (v x) k‖
          + ∑ j ∈ S, u j * u (k - j) + ‖K k‖⁻¹ * ‖R x k‖) := by
      intro k hk
      have hk0 := hκ k hk
      have h2 : ‖N x k‖ ≤ ‖galerkinBilin S K (v x) (fun j => a x j - v x j) k
          + galerkinBilin S K (fun j => a x j - v x j) (v x) k‖
          + ‖galerkinForce S K (fun j => a x j - v x j) k‖ + ‖R x k‖ :=
        (norm_sub_le _ _).trans (add_le_add (norm_add_le _ _) le_rfl)
      have h3 : ‖K k‖⁻¹ * ‖galerkinForce S K (fun j => a x j - v x j) k‖ ≤ ∑ j ∈ S, u j * u (k - j) := by
        rw [inv_mul_le_iff₀ hk0]; exact norm_galerkinForce_le S K _ k
      have h4 : ‖K k‖⁻¹ * (-(ν * ‖K k‖ ^ 2 * ‖a x k - v x k‖)) = -(ν * (‖K k‖ * u k)) := by
        simp only [hu]; field_simp
      have h5 := mul_le_mul_of_nonneg_left h2 (inv_nonneg.2 hk0.le)
      rw [mul_add, h4]
      rw [mul_add, mul_add] at h5
      linarith
    have h5 := Finset.sum_le_sum h1
    rw [Finset.sum_add_distrib, Finset.sum_neg_distrib, ← Finset.mul_sum, Finset.sum_add_distrib,
      Finset.sum_add_distrib] at h5
    have h6 := conv_sum_le S u hu0 huS
    have h7 := sq_sum_le S u (fun k => ‖K k‖) hu0 hκ
    have hY : 0 ≤ ∑ k ∈ S, ‖K k‖ * u k := Finset.sum_nonneg fun k _ => mul_nonneg (norm_nonneg _) (hu0 k)
    have h8 : (∑ k ∈ S, ‖K k‖⁻¹ * u k) * ∑ k ∈ S, ‖K k‖ * u k ≤ η * ∑ k ∈ S, ‖K k‖ * u k :=
      mul_le_mul_of_nonneg_right hxη hY
    have h9 : ∑ m ∈ S, C x m * u m ≤ lam x * ∑ k ∈ S, ‖K k‖⁻¹ * u k + (ν - η) * ∑ k ∈ S, ‖K k‖ * u k := by
      rw [Finset.mul_sum, Finset.mul_sum, ← Finset.sum_add_distrib]
      refine Finset.sum_le_sum fun m hm => ?_
      calc C x m * u m ≤ (lam x * ‖K m‖⁻¹ + (ν - η) * ‖K m‖) * u m :=
            mul_le_mul_of_nonneg_right (hlam x hx m hm) (hu0 m)
        _ = _ := by ring
    have h10 := hC x hx
    have h11 := hρ x hx
    have h12 : ν * ∑ k ∈ S, ‖K k‖ * u k = (ν - η) * (∑ k ∈ S, ‖K k‖ * u k) + η * ∑ k ∈ S, ‖K k‖ * u k := by ring
    show ∑ k ∈ S, ‖K k‖⁻¹ * (-(ν * ‖K k‖ ^ 2 * ‖a x k - v x k‖) + ‖N x k‖) ≤ lam x * (∑ k ∈ S, ‖K k‖⁻¹ * u k) + ρ x
    linarith

end FPHPM.NavierStokes
