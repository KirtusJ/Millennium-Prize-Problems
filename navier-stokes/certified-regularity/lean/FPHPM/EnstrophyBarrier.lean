/-
Scalar consequences of the two a-priori relations that every smooth finite-energy solution of the unforced
three-dimensional Navier–Stokes equations satisfies.  With  y(t) = ‖∇u(t)‖²  and  e(t) = ‖u(t)‖²/2,

    e' = -ν y ,        y' ≤ K y³ .

* `enstrophy_bounded_of_small`   : if K e(0) y(0) < ν then y stays bounded, with an explicit bound.
* `scalar_pair_sharp`            : the threshold K e(0) y(0) = ν cannot be improved from these two relations alone;
                                   an explicit pair satisfies both with equality and y → ∞ at a finite time.
* `leray_rate`                   : if y is unbounded on [0,T) then 1 ≤ 2 K (T - t) y(t)² for every t in [0,T).

No statement in this file asserts existence, uniqueness or breakdown for the partial differential equation.
-/
import Mathlib.Analysis.Calculus.Deriv.MeanValue
import Mathlib.Analysis.Calculus.Deriv.Inv
import Mathlib.Analysis.Calculus.Deriv.Pow
import Mathlib.Analysis.SpecialFunctions.Sqrt
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity

open Set Filter Topology

namespace FPHPM.NavierStokes

theorem enstrophy_bounded_of_small {T K ν : ℝ} (hν : 0 < ν)
    {y y' e : ℝ → ℝ} (hyc : ContinuousOn y (Ico 0 T)) (hec : ContinuousOn e (Ico 0 T))
    (hpos : ∀ t ∈ Ico 0 T, 0 < y t) (he : ∀ t ∈ Ico 0 T, 0 ≤ e t)
    (hK : 0 ≤ K)
    (hy : ∀ t ∈ Ioo 0 T, HasDerivAt y (y' t) t) (hy' : ∀ t ∈ Ioo 0 T, y' t ≤ K * y t ^ 3)
    (hed : ∀ t ∈ Ioo 0 T, HasDerivAt e (-(ν * y t)) t)
    (hsmall : K * e 0 * y 0 < ν) :
    ∀ t ∈ Ico 0 T, y t ≤ y 0 / (1 - K * e 0 * y 0 / ν) := by
  intro t ht
  have hden : 0 < 1 - K * e 0 * y 0 / ν := by rw [sub_pos, div_lt_one hν]; exact hsmall
  rw [le_div_iff₀ hden]
  have h0 : (0 : ℝ) ∈ Ico 0 T := ⟨le_rfl, lt_of_le_of_lt ht.1 ht.2⟩
  have hmono : MonotoneOn (fun s => (y s)⁻¹ - K / ν * e s) (Ico 0 T) := by
    refine monotoneOn_of_hasDerivWithinAt_nonneg (f' := fun s => -(y' s) / y s ^ 2 - K / ν * (-(ν * y s)))
      (convex_Ico 0 T) ?_ ?_ ?_
    · exact (hyc.inv₀ fun s hs => (hpos s hs).ne').sub (continuousOn_const.mul hec)
    · intro s hs
      rw [interior_Ico] at hs
      have h1 := (hy s hs).fun_inv (hpos s ⟨hs.1.le, hs.2⟩).ne'
      exact (h1.sub ((hed s hs).const_mul (K / ν))).hasDerivWithinAt
    · intro s hs
      rw [interior_Ico] at hs
      have hp := hpos s ⟨hs.1.le, hs.2⟩
      have h3 := hy' s hs
      have h4 : y' s / y s ^ 2 ≤ K * y s := by
        rw [div_le_iff₀ (by positivity)]
        calc y' s ≤ K * y s ^ 3 := h3
          _ = K * y s * y s ^ 2 := by ring
      have h5 : K / ν * (-(ν * y s)) = -(K * y s) := by field_simp
      rw [h5, neg_div]
      linarith
  have hle := hmono h0 ht ht.1
  have hyt := hpos t ht
  have hy0 := hpos 0 h0
  have het := he t ht
  have hKe : 0 ≤ K / ν * e t := by positivity
  have h6 : (y 0)⁻¹ - K / ν * e 0 ≤ (y t)⁻¹ := by
    have : (y 0)⁻¹ - K / ν * e 0 ≤ (y t)⁻¹ - K / ν * e t := hle
    linarith
  have h7 := mul_le_mul_of_nonneg_left h6 (mul_pos hyt hy0).le
  have h8 : y t * y 0 * (y t)⁻¹ = y 0 := by field_simp
  have h9 : y t * y 0 * ((y 0)⁻¹ - K / ν * e 0) = y t * (1 - K * e 0 * y 0 / ν) := by field_simp
  rw [h8, h9] at h7
  exact h7

/-- Sharpness: equality in both scalar relations, at the exact threshold, with loss of boundedness at `T = 1/(2 K y₀²)`. -/
theorem scalar_pair_sharp {K ν y₀ : ℝ} (hK : 0 < K) (hν : 0 < ν) (hy₀ : 0 < y₀) :
    ∃ (T : ℝ) (y e : ℝ → ℝ), 0 < T ∧ y 0 = y₀ ∧ K * e 0 * y 0 = ν ∧
      (∀ t < T, 0 < y t) ∧ (∀ t < T, 0 ≤ e t) ∧
      (∀ t < T, HasDerivAt y (K * y t ^ 3) t) ∧ (∀ t < T, HasDerivAt e (-(ν * y t)) t) ∧
      Tendsto y (𝓝[<] T) atTop := by
  set c : ℝ := 2 * K * y₀ ^ 2 with hc
  have hcpos : 0 < c := by positivity
  refine ⟨1 / c, fun t => y₀ / √(1 - c * t), fun t => ν / (K * y₀) * √(1 - c * t), by positivity, by simp, ?_, ?_, ?_, ?_, ?_, ?_⟩
  · simp; field_simp
  · intro t ht
    have h1 : 0 < 1 - c * t := by rw [lt_div_iff₀ hcpos] at ht; linarith
    have := Real.sqrt_pos.2 h1
    positivity
  · intro t ht; positivity
  · intro t ht
    have h1 : 0 < 1 - c * t := by rw [lt_div_iff₀ hcpos] at ht; linarith
    have hs := Real.sqrt_pos.2 h1
    have hd : HasDerivAt (fun s => 1 - c * s) (-c) t := by
      simpa using ((hasDerivAt_id t).const_mul c).const_sub 1
    have h2 := (hd.sqrt h1.ne').fun_inv hs.ne'
    have h3 := h2.const_mul y₀
    have hfun : (fun s => y₀ / √(1 - c * s)) = fun s => y₀ * (√(1 - c * s))⁻¹ := by
      funext s; rw [div_eq_mul_inv]
    rw [hfun]
    refine h3.congr_deriv ?_
    have hsq : √(1 - c * t) ^ 2 = 1 - c * t := Real.sq_sqrt h1.le
    field_simp
    rw [hc]
    ring
  · intro t ht
    have h1 : 0 < 1 - c * t := by rw [lt_div_iff₀ hcpos] at ht; linarith
    have hs := Real.sqrt_pos.2 h1
    have hd : HasDerivAt (fun s => 1 - c * s) (-c) t := by
      simpa using ((hasDerivAt_id t).const_mul c).const_sub 1
    refine ((hd.sqrt h1.ne').const_mul (ν / (K * y₀))).congr_deriv ?_
    rw [hc]
    field_simp
  · have h1 : Tendsto (fun t => 1 - c * t) (𝓝[<] (1 / c)) (𝓝[>] 0) := by
      refine tendsto_nhdsWithin_iff.2 ⟨?_, ?_⟩
      · have : Tendsto (fun t => 1 - c * t) (𝓝 (1 / c)) (𝓝 (1 - c * (1 / c))) :=
          (continuous_const.sub (continuous_const.mul continuous_id)).tendsto _
        have h0 : 1 - c * (1 / c) = 0 := by field_simp; simp
        rw [h0] at this
        exact this.mono_left nhdsWithin_le_nhds
      · filter_upwards [self_mem_nhdsWithin] with t ht
        have ht' : t < 1 / c := ht
        rw [lt_div_iff₀ hcpos] at ht'
        show 0 < 1 - c * t
        linarith
    have h2 : Tendsto (fun t => √(1 - c * t)) (𝓝[<] (1 / c)) (𝓝[>] 0) := by
      refine tendsto_nhdsWithin_iff.2 ⟨?_, ?_⟩
      · have h5 := (Real.continuous_sqrt.tendsto 0).comp (h1.mono_right nhdsWithin_le_nhds)
        rw [Real.sqrt_zero] at h5
        exact h5
      · filter_upwards [(tendsto_nhdsWithin_iff.1 h1).2] with t ht
        exact Real.sqrt_pos.2 ht
    have h3 := (tendsto_inv_nhdsGT_zero (𝕜 := ℝ)).comp h2
    have h4 := h3.const_mul_atTop hy₀
    refine h4.congr fun t => ?_
    simp [div_eq_mul_inv]

/-- Necessary rate at any loss of boundedness of `y`. -/
theorem leray_rate {T K : ℝ} (hK : 0 < K)
    {y y' : ℝ → ℝ} (hyc : ContinuousOn y (Ico 0 T)) (hpos : ∀ t ∈ Ico 0 T, 0 < y t)
    (hy : ∀ t ∈ Ioo 0 T, HasDerivAt y (y' t) t) (hy' : ∀ t ∈ Ioo 0 T, y' t ≤ K * y t ^ 3)
    (hunb : ¬ BddAbove (y '' Ico 0 T)) :
    ∀ t ∈ Ico 0 T, 1 ≤ 2 * K * (T - t) * y t ^ 2 := by
  intro t ht
  by_contra hcon
  push Not at hcon
  apply hunb
  have hmono : MonotoneOn (fun s => (y s ^ 2)⁻¹ + 2 * K * s) (Ico 0 T) := by
    refine monotoneOn_of_hasDerivWithinAt_nonneg
      (f' := fun s => -(((2 : ℕ) : ℝ) * y s ^ (2 - 1) * y' s) / (y s ^ 2) ^ 2 + 2 * K * 1)
      (convex_Ico 0 T) ?_ ?_ ?_
    · exact ((hyc.pow 2).inv₀ fun s hs => (pow_pos (hpos s hs) 2).ne').add
        (continuousOn_const.mul continuousOn_id)
    · intro s hs
      rw [interior_Ico] at hs
      have h1 := ((hy s hs).fun_pow 2).fun_inv (pow_pos (hpos s ⟨hs.1.le, hs.2⟩) 2).ne'
      exact (h1.add ((hasDerivAt_id s).const_mul (2 * K))).hasDerivWithinAt
    · intro s hs
      rw [interior_Ico] at hs
      have hp := hpos s ⟨hs.1.le, hs.2⟩
      have h3 := hy' s hs
      have h4 : ((2 : ℕ) : ℝ) * y s ^ (2 - 1) * y' s / (y s ^ 2) ^ 2 ≤ 2 * K := by
        rw [div_le_iff₀ (by positivity)]
        have : 2 * y s * y' s ≤ 2 * y s * (K * y s ^ 3) := by gcongr
        norm_num
        nlinarith [this]
      rw [neg_div]
      linarith
  have hyt := hpos t ht
  set c : ℝ := (y t ^ 2)⁻¹ - 2 * K * (T - t) with hc
  have hcpos : 0 < c := by
    have hy2 : 0 < y t ^ 2 := pow_pos hyt 2
    have h := mul_lt_mul_of_pos_right hcon (inv_pos.2 hy2)
    rw [mul_inv_cancel_right₀ hy2.ne', one_mul] at h
    rw [hc]
    linarith
  -- bound on [t,T)
  have hlate : ∀ s ∈ Ico t T, y s ^ 2 ≤ c⁻¹ := by
    intro s hs
    have hs0 : s ∈ Ico 0 T := ⟨ht.1.trans hs.1, hs.2⟩
    have hm : (y t ^ 2)⁻¹ + 2 * K * t ≤ (y s ^ 2)⁻¹ + 2 * K * s := hmono ht hs0 hs.1
    have : c ≤ (y s ^ 2)⁻¹ := by
      have hsT : 2 * K * s ≤ 2 * K * T := by have := hs.2; gcongr
      rw [hc]; nlinarith [hm, hsT]
    rwa [le_inv_comm₀ hcpos (pow_pos (hpos s hs0) 2)] at this
  -- bound on [0,t]
  obtain ⟨B, hB⟩ := (isCompact_Icc (a := (0 : ℝ)) (b := t)).bddAbove_image
    (hyc.mono fun s hs => ⟨hs.1, lt_of_le_of_lt hs.2 ht.2⟩)
  refine ⟨max B (c⁻¹ + 1), ?_⟩
  rintro _ ⟨s, hs, rfl⟩
  rcases le_total s t with hst | hst
  · exact le_max_of_le_left (hB ⟨s, ⟨hs.1, hst⟩, rfl⟩)
  · refine le_max_of_le_right ?_
    have := hlate s ⟨hst, hs.2⟩
    nlinarith [sq_nonneg (y s - 1), inv_pos.2 hcpos]

end FPHPM.NavierStokes
