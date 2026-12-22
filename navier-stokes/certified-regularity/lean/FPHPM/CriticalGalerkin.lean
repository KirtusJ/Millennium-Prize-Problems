/-
Critical-norm control for Fourier–Galerkin truncations of the unforced incompressible Navier–Stokes equations,
with constants that do not depend on the truncation.

`G` is an additive group of frequencies (for the torus: ℤ³), `E` a complex inner product space of amplitudes
(ℂ³), `K k` the wave vector of the frequency `k`.  The truncated system on a finite set `S` of frequencies is

   a_k' = -ν |K k|² a_k - P_k ( Σ_{j ∈ S} i (K k · a_j) a_{k-j} ),     k ∈ S,     a_k = 0 for k ∉ S,

where `P_k` removes the component along `K k` (Leray projection).

* `galerkin_critical_norm_le` : if  Σ_{k∈S} |K k|⁻¹ |a_k(0)| < ν  then this quantity never exceeds its initial value.
* `perturbation_le_majorant`  : a-posteriori comparison used by the certificate.
-/
import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Analysis.Calculus.MeanValue
import Mathlib.Analysis.Calculus.Deriv.Add
import Mathlib.Analysis.Calculus.Deriv.Mul
import Mathlib.Analysis.Complex.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Module

open Set Filter Topology

namespace FPHPM.NavierStokes

section Slope

variable {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]

/-- Upper right slope of the norm of a vector whose derivative is linear damping plus a remainder. -/
theorem norm_slope_lt {f : ℝ → E} {n : E} {x c r : ℝ} (hc : 0 ≤ c)
    (h : HasDerivWithinAt f (-(c • f x) + n) (Ici x) x)
    (hr : -(c * ‖f x‖) + ‖n‖ < r) :
    ∀ᶠ z in 𝓝[>] x, slope (fun t => ‖f t‖) x z < r := by
  obtain ⟨g, hg⟩ : ∃ g, g = r - (-(c * ‖f x‖) + ‖n‖) := ⟨_, rfl⟩
  have hgpos : 0 < g := by linarith
  have h1 := (hasDerivWithinAt_iff_isLittleO.1 h).def (half_pos hgpos)
  have h1' : ∀ᶠ z in 𝓝[>] x, ‖f z - f x - (z - x) • (-(c • f x) + n)‖ ≤ g / 2 * ‖z - x‖ :=
    h1.filter_mono (nhdsWithin_mono x Ioi_subset_Ici_self)
  have hcpos : 0 < c + 1 := by linarith
  have h2 : ∀ᶠ z in 𝓝[>] x, z < x + 1 / (c + 1) := by
    have : x < x + 1 / (c + 1) := by have : 0 < 1 / (c + 1) := by positivity
                                     linarith
    exact (eventually_lt_nhds this).filter_mono nhdsWithin_le_nhds
  filter_upwards [h1', h2, self_mem_nhdsWithin] with z hz1 hz2 hz3
  have hzx : 0 < z - x := sub_pos.2 hz3
  have hcz : 0 ≤ 1 - (z - x) * c := by
    have h3 : z - x < 1 / (c + 1) := by linarith
    rw [lt_div_iff₀ hcpos] at h3
    nlinarith
  obtain ⟨err, herr⟩ : ∃ err, err = f z - f x - (z - x) • (-(c • f x) + n) := ⟨_, rfl⟩
  rw [← herr, Real.norm_of_nonneg hzx.le] at hz1
  have key : f z = (1 - (z - x) * c) • f x + (z - x) • n + err := by rw [herr]; module
  have h5 : ‖f z‖ ≤ (1 - (z - x) * c) * ‖f x‖ + (z - x) * ‖n‖ + g / 2 * (z - x) := by
    calc ‖f z‖ = ‖(1 - (z - x) * c) • f x + (z - x) • n + err‖ := congrArg norm key
      _ ≤ ‖(1 - (z - x) * c) • f x‖ + ‖(z - x) • n‖ + ‖err‖ := norm_add₃_le
      _ ≤ _ := by
        rw [norm_smul, norm_smul, Real.norm_of_nonneg hcz, Real.norm_of_nonneg hzx.le]
        linarith
  rw [slope_def_field, div_lt_iff₀ hzx]
  have h6 : r * (z - x) = g * (z - x) + (-(c * ‖f x‖) + ‖n‖) * (z - x) := by rw [hg]; ring
  have h7 : 0 < g * (z - x) := mul_pos hgpos hzx
  rw [h6]
  nlinarith [h5, h7]

theorem sum_slope_lt {ι : Type*} (S : Finset ι) {φ : ι → ℝ → ℝ} {d w : ι → ℝ}
    (hw : ∀ i ∈ S, 0 ≤ w i) {x r : ℝ}
    (h : ∀ i ∈ S, ∀ ρ, d i < ρ → ∀ᶠ z in 𝓝[>] x, slope (φ i) x z < ρ)
    (hr : ∑ i ∈ S, w i * d i < r) :
    ∀ᶠ z in 𝓝[>] x, slope (fun t => ∑ i ∈ S, w i * φ i t) x z < r := by
  have hW : 0 ≤ ∑ i ∈ S, w i := Finset.sum_nonneg fun i hi => hw i hi
  obtain ⟨δ, hδdef⟩ : ∃ δ, δ = (r - ∑ i ∈ S, w i * d i) / (∑ i ∈ S, w i + 1) := ⟨_, rfl⟩
  have hW1 : 0 < ∑ i ∈ S, w i + 1 := by linarith
  have hδ : 0 < δ := by rw [hδdef]; exact div_pos (by linarith) hW1
  have hδ' : δ * (∑ i ∈ S, w i + 1) = r - ∑ i ∈ S, w i * d i := by
    rw [hδdef]; exact div_mul_cancel₀ _ hW1.ne'
  have ev : ∀ᶠ z in 𝓝[>] x, ∀ i ∈ S, slope (φ i) x z < d i + δ :=
    (Filter.eventually_all_finset S).2 fun i hi => h i hi (d i + δ) (by linarith)
  filter_upwards [ev] with z hz
  have e : slope (fun t => ∑ i ∈ S, w i * φ i t) x z = ∑ i ∈ S, w i * slope (φ i) x z := by
    simp only [slope_def_field, ← Finset.sum_sub_distrib, Finset.sum_div]
    exact Finset.sum_congr rfl fun i _ => by ring
  rw [e]
  calc ∑ i ∈ S, w i * slope (φ i) x z ≤ ∑ i ∈ S, w i * (d i + δ) :=
        Finset.sum_le_sum fun i hi => mul_le_mul_of_nonneg_left (hz i hi).le (hw i hi)
    _ = ∑ i ∈ S, w i * d i + δ * ∑ i ∈ S, w i := by
        rw [Finset.mul_sum, ← Finset.sum_add_distrib]
        exact Finset.sum_congr rfl fun i _ => by ring
    _ < r := by nlinarith

end Slope

/-- Trapping: if the upper right derivative is nonpositive whenever `X ≤ ν`, then `X 0 < ν` gives `X t ≤ X 0`. -/
theorem le_initial_of_trap {X D : ℝ → ℝ} {T ν : ℝ} (hX : ContinuousOn X (Icc 0 T))
    (hs : ∀ x ∈ Ico 0 T, ∀ r, D x < r → ∃ᶠ z in 𝓝[>] x, slope X x z < r)
    (hD : ∀ x ∈ Ico 0 T, X x ≤ ν → D x ≤ 0) (h0 : X 0 < ν) :
    ∀ t ∈ Icc 0 T, X t ≤ X 0 := by
  intro t ht
  have hT : 0 ≤ T := ht.1.trans ht.2
  refine le_of_forall_pos_le_add fun ε hε => ?_
  obtain ⟨δ, hδdef⟩ : ∃ δ, δ = min ε (ν - X 0) / (T + 1) := ⟨_, rfl⟩
  have hm : 0 < min ε (ν - X 0) := lt_min hε (by linarith)
  have hT1 : 0 < T + 1 := by linarith
  have hδ : 0 < δ := by rw [hδdef]; exact div_pos hm hT1
  have hδT : δ * (T + 1) = min ε (ν - X 0) := by rw [hδdef]; exact div_mul_cancel₀ _ hT1.ne'
  have hB : ∀ x, HasDerivAt (fun s => X 0 + δ * s) δ x := fun x => by
    simpa using ((hasDerivAt_id x).const_mul δ).const_add (X 0)
  have := image_le_of_liminf_slope_right_lt_deriv_boundary (B := fun s => X 0 + δ * s) (B' := fun _ => δ)
    hX hs (by simp) hB (fun x hx hcontact => by
      have hx1 : δ * x ≤ δ * (T + 1) := by have := hx.2; have := hδ.le; gcongr; linarith
      have : X x ≤ ν := by
        rw [hcontact]
        have := min_le_right ε (ν - X 0)
        show X 0 + δ * x ≤ ν
        linarith
      exact lt_of_le_of_lt (hD x hx this) hδ) ht
  have h1 : X t ≤ X 0 + δ * t := this
  have h2 : δ * t ≤ δ * (T + 1) := by have := ht.2; have := hδ.le; gcongr; linarith
  have h3 := min_le_left ε (ν - X 0)
  linarith

section Convolution

variable {G : Type*} [AddCommGroup G] [DecidableEq G]

theorem conv_sum_le (S : Finset G) (u : G → ℝ) (hu : ∀ k, 0 ≤ u k) (hS : ∀ k ∉ S, u k = 0) :
    ∑ k ∈ S, ∑ j ∈ S, u j * u (k - j) ≤ (∑ k ∈ S, u k) ^ 2 := by
  rw [Finset.sum_comm, sq, Finset.sum_mul]
  refine Finset.sum_le_sum fun j _ => ?_
  rw [← Finset.mul_sum]
  refine mul_le_mul_of_nonneg_left ?_ (hu j)
  calc ∑ k ∈ S, u (k - j) = ∑ l ∈ S.image (fun k => k - j), u l := by
        rw [Finset.sum_image]
        intro a _ b _ hab
        exact sub_left_injective hab
    _ ≤ ∑ l ∈ S.image (fun k => k - j) ∪ S, u l :=
        Finset.sum_le_sum_of_subset_of_nonneg Finset.subset_union_left fun i _ _ => hu i
    _ = ∑ l ∈ S, u l :=
        (Finset.sum_subset Finset.subset_union_right fun i _ h => hS i h).symm

omit [AddCommGroup G] [DecidableEq G] in
/-- Interpolation between the two weighted sums (Cauchy–Schwarz). -/
theorem sq_sum_le (S : Finset G) (u κ : G → ℝ) (hu : ∀ k, 0 ≤ u k) (hκ : ∀ k ∈ S, 0 < κ k) :
    (∑ k ∈ S, u k) ^ 2 ≤ (∑ k ∈ S, (κ k)⁻¹ * u k) * ∑ k ∈ S, κ k * u k := by
  refine Finset.sum_sq_le_sum_mul_sum_of_sq_le_mul S ?_ ?_ ?_
  · intro k hk; have := hκ k hk; have := hu k; positivity
  · intro k hk; have := hκ k hk; have := hu k; positivity
  · intro k hk; have := (hκ k hk).ne'; exact le_of_eq (by field_simp)

end Convolution

section Leray

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℂ E]

local notation "⟪" x ", " y "⟫" => inner ℂ x y

/-- Removal of the component along `k`. -/
noncomputable def lerayProj (k x : E) : E := x - (⟪k, x⟫ / ((‖k‖ : ℂ) ^ 2)) • k

theorem norm_lerayProj_le (k x : E) : ‖lerayProj k x‖ ≤ ‖x‖ := by
  rcases eq_or_ne k 0 with rfl | hk
  · simp [lerayProj]
  have hk' : ((‖k‖ : ℂ) ^ 2) ≠ 0 := by
    have : (‖k‖ : ℂ) ≠ 0 := by exact_mod_cast norm_ne_zero_iff.2 hk
    exact pow_ne_zero 2 this
  obtain ⟨c, hc⟩ : ∃ c, c = ⟪k, x⟫ / ((‖k‖ : ℂ) ^ 2) := ⟨_, rfl⟩
  have horth : ⟪c • k, lerayProj k x⟫ = 0 := by
    rw [lerayProj, ← hc, inner_smul_left, inner_sub_right, inner_smul_right, inner_self_eq_norm_sq_to_K]
    have : ⟪k, x⟫ - c * (‖k‖ : ℂ) ^ 2 = 0 := by rw [hc, div_mul_cancel₀ _ hk', sub_self]
    have h' : ⟪k, x⟫ - c * ((‖k‖ : ℝ) : ℂ) ^ 2 = 0 := this
    simpa using Or.inr h'
  have hx : x = c • k + lerayProj k x := by rw [lerayProj, ← hc]; abel
  have hsq : ‖x‖ ^ 2 = ‖c • k‖ ^ 2 + ‖lerayProj k x‖ ^ 2 := by
    conv_lhs => rw [hx]
    rw [norm_add_sq (𝕜 := ℂ), horth]
    simp
  nlinarith [sq_nonneg ‖c • k‖, norm_nonneg x, norm_nonneg (lerayProj k x)]

variable {G : Type*} [AddCommGroup G]

/-- The quadratic term of the truncated equations at the frequency `k`. -/
noncomputable def galerkinForce (S : Finset G) (K : G → E) (a : G → E) (k : G) : E :=
  -lerayProj (K k) (∑ j ∈ S, (Complex.I * ⟪K k, a j⟫) • a (k - j))

theorem norm_galerkinForce_le (S : Finset G) (K : G → E) (a : G → E) (k : G) :
    ‖galerkinForce S K a k‖ ≤ ‖K k‖ * ∑ j ∈ S, ‖a j‖ * ‖a (k - j)‖ := by
  rw [galerkinForce, norm_neg]
  refine (norm_lerayProj_le _ _).trans ((norm_sum_le _ _).trans ?_)
  rw [Finset.mul_sum]
  refine Finset.sum_le_sum fun j _ => ?_
  rw [norm_smul, norm_mul, Complex.norm_I, one_mul, ← mul_assoc]
  exact mul_le_mul_of_nonneg_right (norm_inner_le_norm (𝕜 := ℂ) _ _) (norm_nonneg _)

/-- A solution on `[0,T]` of the truncated Navier–Stokes system on the finite frequency set `S`. -/
structure IsGalerkinSolution (S : Finset G) (ν T : ℝ) (K : G → E) (a : ℝ → G → E) : Prop where
  support : ∀ t, ∀ k ∉ S, a t k = 0
  continuous : ∀ k ∈ S, ContinuousOn (fun t => a t k) (Icc 0 T)
  equation : ∀ t ∈ Ico 0 T, ∀ k ∈ S,
    HasDerivWithinAt (fun s => a s k) (-((ν * ‖K k‖ ^ 2) • a t k) + galerkinForce S K (a t) k) (Ici t) t

variable [DecidableEq G]

/-- **Critical bound, uniform in the truncation.**  The weighted sum `Σ |K k|⁻¹ |a_k|` has the scaling of the
equations; below the viscosity it does not increase.  Neither the hypothesis nor the conclusion refers to `S`
except through the sum itself. -/
theorem galerkin_critical_norm_le {S : Finset G} {ν T : ℝ} {K : G → E} {a : ℝ → G → E}
    (hν : 0 ≤ ν) (hK : ∀ k ∈ S, K k ≠ 0) (ha : IsGalerkinSolution S ν T K a)
    (h0 : ∑ k ∈ S, ‖K k‖⁻¹ * ‖a 0 k‖ < ν) :
    ∀ t ∈ Icc 0 T, ∑ k ∈ S, ‖K k‖⁻¹ * ‖a t k‖ ≤ ∑ k ∈ S, ‖K k‖⁻¹ * ‖a 0 k‖ := by
  have hκ : ∀ k ∈ S, 0 < ‖K k‖ := fun k hk => norm_pos_iff.2 (hK k hk)
  refine le_initial_of_trap (X := fun t => ∑ k ∈ S, ‖K k‖⁻¹ * ‖a t k‖)
    (D := fun t => ∑ k ∈ S, ‖K k‖⁻¹ * (-(ν * ‖K k‖ ^ 2 * ‖a t k‖) + ‖galerkinForce S K (a t) k‖)) (ν := ν)
    ?_ ?_ ?_ h0
  · exact continuousOn_finsetSum _ fun k hk => continuousOn_const.mul (ha.continuous k hk).norm
  · intro x hx r hr
    refine Eventually.frequently ?_
    refine sum_slope_lt S (φ := fun k t => ‖a t k‖) (fun k hk => inv_nonneg.2 (hκ k hk).le) ?_ hr
    intro k hk ρ hρ
    exact norm_slope_lt (by positivity) (ha.equation x hx k hk) hρ
  · intro x hx hxν
    set u : G → ℝ := fun k => ‖a x k‖ with hu
    have hu0 : ∀ k, 0 ≤ u k := fun k => norm_nonneg _
    have huS : ∀ k ∉ S, u k = 0 := fun k hk => by simp [hu, ha.support x k hk]
    have h1 : ∀ k ∈ S, ‖K k‖⁻¹ * (-(ν * ‖K k‖ ^ 2 * ‖a x k‖) + ‖galerkinForce S K (a x) k‖)
        ≤ -(ν * (‖K k‖ * u k)) + ∑ j ∈ S, u j * u (k - j) := by
      intro k hk
      have hk0 := hκ k hk
      have h2 := norm_galerkinForce_le S K (a x) k
      have h3 : ‖K k‖⁻¹ * ‖galerkinForce S K (a x) k‖ ≤ ∑ j ∈ S, u j * u (k - j) := by
        rw [inv_mul_le_iff₀ hk0]; exact h2
      have h4 : ‖K k‖⁻¹ * (-(ν * ‖K k‖ ^ 2 * ‖a x k‖)) = -(ν * (‖K k‖ * u k)) := by
        simp only [hu]; field_simp
      rw [mul_add, h4]
      linarith
    have h5 := Finset.sum_le_sum h1
    rw [Finset.sum_add_distrib, Finset.sum_neg_distrib, ← Finset.mul_sum] at h5
    have h6 := conv_sum_le S u hu0 huS
    have h7 := sq_sum_le S u (fun k => ‖K k‖) hu0 hκ
    have hY : 0 ≤ ∑ k ∈ S, ‖K k‖ * u k := Finset.sum_nonneg fun k _ => mul_nonneg (norm_nonneg _) (hu0 k)
    have h8 : (∑ k ∈ S, ‖K k‖⁻¹ * u k) * ∑ k ∈ S, ‖K k‖ * u k ≤ ν * ∑ k ∈ S, ‖K k‖ * u k :=
      mul_le_mul_of_nonneg_right hxν hY
    linarith

end Leray

/-- **A-posteriori comparison.**  `X` is the weighted norm of the difference between a solution and a computed field.
While `X ≤ η` its upper right derivative is at most `lam · X + ρ`.  A strict majorant that stays below `η`
then bounds `X` on the whole interval. -/
theorem perturbation_le_majorant {X D lam ρ B B' : ℝ → ℝ} {T η : ℝ} (hX : ContinuousOn X (Icc 0 T))
    (hs : ∀ x ∈ Ico 0 T, ∀ r, D x < r → ∃ᶠ z in 𝓝[>] x, slope X x z < r)
    (hD : ∀ x ∈ Ico 0 T, X x ≤ η → D x ≤ lam x * X x + ρ x)
    (hBc : ContinuousOn B (Icc 0 T)) (hB : ∀ x ∈ Ico 0 T, HasDerivWithinAt B (B' x) (Ici x) x)
    (hBη : ∀ x ∈ Icc 0 T, B x ≤ η) (hstrict : ∀ x ∈ Ico 0 T, lam x * B x + ρ x < B' x)
    (h0 : X 0 ≤ B 0) : ∀ t ∈ Icc 0 T, X t ≤ B t := by
  intro t ht
  refine image_le_of_liminf_slope_right_lt_deriv_boundary' hX hs h0 hBc hB ?_ ht
  intro x hx hcontact
  have h1 : X x ≤ η := by rw [hcontact]; exact hBη x ⟨hx.1, hx.2.le⟩
  have h2 := hD x hx h1
  rw [hcontact] at h2
  exact lt_of_le_of_lt h2 (hstrict x hx)

end FPHPM.NavierStokes
