/-
Last-scale floor of the Gaussian step (Theorem A of PROOF.md).
Research direction and responsibility: Kirtus Justus. Proof and formalisation: Claude (Anthropic).

The object formalised is the explicit alias-sum expression for the covariance of the
last-scale block field (Lemma 2 of PROOF.md). Its derivation from the lattice Gaussian
measure (Lemmas 1 and 2 of PROOF.md) is not formalised here; it is checked numerically in
step/validate.py. Everything below is proved in Lean from Mathlib.
-/
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Bounds
import Mathlib.Analysis.SpecialFunctions.Complex.Log
import Mathlib.Data.Real.Pi.Bounds
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.GeomSum

open Complex Finset

noncomputable section

namespace YMGauss

/-! ## Fejér sums over aliases (Lemma 3) -/

/-- `b m φ = ∑_{j<m} e^{i j φ}`. -/
def b (m : ℕ) (φ : ℝ) : ℂ := ∑ j ∈ range m, exp ((j : ℂ) * (φ : ℂ) * I)

/-- Fejér kernel `F m φ = |b m φ|²`. -/
def F (m : ℕ) (φ : ℝ) : ℝ := normSq (b m φ)

lemma F_nonneg (m : ℕ) (φ : ℝ) : 0 ≤ F m φ := normSq_nonneg _

lemma norm_b_le (m : ℕ) (φ : ℝ) : ‖b m φ‖ ≤ m := by
  unfold b
  calc ‖∑ j ∈ range m, exp ((j : ℂ) * (φ : ℂ) * I)‖
      ≤ ∑ j ∈ range m, ‖exp ((j : ℂ) * (φ : ℂ) * I)‖ := norm_sum_le _ _
    _ = ∑ _j ∈ range m, (1 : ℝ) := by
        apply sum_congr rfl
        intro j _
        have : (j : ℂ) * (φ : ℂ) * I = ((j * φ : ℝ) : ℂ) * I := by push_cast; ring
        rw [this, norm_exp_ofReal_mul_I]
    _ = m := by simp

lemma F_le (m : ℕ) (φ : ℝ) : F m φ ≤ (m : ℝ) ^ 2 := by
  rw [F, normSq_eq_norm_sq]
  exact pow_le_pow_left₀ (norm_nonneg _) (norm_b_le m φ) 2

/-- Orthogonality of the characters over the `m` aliases. -/
lemma alias_char_sum (m : ℕ) (hm : 0 < m) (k : ℤ) (hk1 : -(m : ℤ) < k) (hk2 : k < m)
    (θ : ℝ) :
    ∑ r ∈ range m, exp ((k : ℂ) * (((θ + 2 * Real.pi * r) / m : ℝ) : ℂ) * I)
      = if k = 0 then (m : ℂ) else 0 := by
  have hm' : (m : ℂ) ≠ 0 := by exact_mod_cast hm.ne'
  split_ifs with hk
  · subst hk; simp
  · set a : ℂ := (k : ℂ) * ((θ / m : ℝ) : ℂ) * I with ha
    set c : ℂ := (k : ℂ) * ((2 * Real.pi / m : ℝ) : ℂ) * I with hc
    have hterm : ∀ r : ℕ, exp ((k : ℂ) * (((θ + 2 * Real.pi * r) / m : ℝ) : ℂ) * I)
        = exp a * exp c ^ r := by
      intro r
      rw [← exp_nat_mul, ← exp_add]
      congr 1
      rw [ha, hc]
      push_cast
      field_simp
      ring
    simp_rw [hterm]
    rw [← mul_sum]
    have hc1 : exp c ≠ 1 := by
      intro h
      rw [exp_eq_one_iff] at h
      obtain ⟨n, hn⟩ := h
      have hpi : (Real.pi : ℂ) ≠ 0 := by exact_mod_cast Real.pi_ne_zero
      have hkn : (k : ℂ) = n * m := by
        rw [hc] at hn
        push_cast at hn
        have hne : (2 * (Real.pi : ℂ) * I) ≠ 0 := by simp [hpi, I_ne_zero]
        have h2 : (k : ℂ) * (2 * Real.pi * I) = (n * m : ℂ) * (2 * Real.pi * I) := by
          field_simp at hn
          linear_combination hn
        exact mul_right_cancel₀ hne h2
      have hk' : k = n * m := by exact_mod_cast hkn
      rcases lt_trichotomy n 0 with hn0 | hn0 | hn0
      · have : n * (m : ℤ) ≤ -(m : ℤ) := by nlinarith
        omega
      · subst hn0; simp at hk'; exact hk hk'
      · have : (m : ℤ) ≤ n * (m : ℤ) := by nlinarith
        omega
    have hcm : exp c ^ m = 1 := by
      rw [← exp_nat_mul]
      have : (m : ℂ) * c = (k : ℂ) * (2 * Real.pi * I) := by
        rw [hc]; push_cast; field_simp; ring
      rw [this]
      exact exp_int_mul_two_pi_mul_I k
    rw [geom_sum_eq hc1, hcm, sub_self, zero_div, mul_zero]

/-- `F` as a double sum of characters. -/
lemma F_expand (m : ℕ) (φ : ℝ) :
    (F m φ : ℂ) = ∑ j ∈ range m, ∑ k ∈ range m,
      exp ((((j : ℤ) - (k : ℤ) : ℤ) : ℂ) * (φ : ℂ) * I) := by
  rw [F, ← mul_conj, b, map_sum, sum_mul_sum]
  apply sum_congr rfl; intro j _
  apply sum_congr rfl; intro k _
  rw [← exp_conj, ← exp_add]
  congr 1
  simp only [map_mul, conj_ofReal, conj_I, map_natCast]
  push_cast
  ring

/-- Lemma 3: `∑_{r<m} F m ((θ + 2πr)/m) = m²`. -/
theorem fejer_alias_sum (m : ℕ) (θ : ℝ) :
    ∑ r ∈ range m, F m ((θ + 2 * Real.pi * r) / m) = (m : ℝ) ^ 2 := by
  rcases Nat.eq_zero_or_pos m with hm | hm
  · subst hm; simp
  have inner : ∀ j ∈ range m, ∀ k ∈ range m,
      ∑ r ∈ range m, exp ((((j : ℤ) - (k : ℤ) : ℤ) : ℂ)
        * (((θ + 2 * Real.pi * r) / m : ℝ) : ℂ) * I) = if j = k then (m : ℂ) else 0 := by
    intro j hj k hk
    have hj' := mem_range.mp hj
    have hk' := mem_range.mp hk
    rw [alias_char_sum m hm _ (by omega) (by omega) θ]
    congr 1
    apply propext
    constructor
    · intro h; omega
    · intro h; subst h; simp
  have key : ((∑ r ∈ range m, F m ((θ + 2 * Real.pi * r) / m) : ℝ) : ℂ)
      = (((m : ℝ) ^ 2 : ℝ) : ℂ) := by
    push_cast
    simp_rw [F_expand]
    rw [sum_comm]
    calc ∑ j ∈ range m, ∑ r ∈ range m, ∑ k ∈ range m,
          exp ((((j : ℤ) - (k : ℤ) : ℤ) : ℂ) * (((θ + 2 * Real.pi * r) / m : ℝ) : ℂ) * I)
        = ∑ j ∈ range m, ∑ k ∈ range m, ∑ r ∈ range m,
          exp ((((j : ℤ) - (k : ℤ) : ℤ) : ℂ) * (((θ + 2 * Real.pi * r) / m : ℝ) : ℂ) * I) := by
          apply sum_congr rfl; intro j _; rw [sum_comm]
      _ = ∑ j ∈ range m, ∑ k ∈ range m, (if j = k then (m : ℂ) else 0) := by
          apply sum_congr rfl; intro j hj
          apply sum_congr rfl; intro k hk
          exact inner j hj k hk
      _ = ∑ j ∈ range m, (m : ℂ) := by
          apply sum_congr rfl; intro j hj
          rw [sum_ite_eq, if_pos hj]
      _ = (m : ℂ) ^ 2 := by simp [sq]
  exact_mod_cast key

lemma fejer_alias_sum_sq (m : ℕ) (θ : ℝ) :
    ∑ r ∈ range m, F m ((θ + 2 * Real.pi * r) / m) ^ 2 ≤ (m : ℝ) ^ 4 := by
  calc ∑ r ∈ range m, F m ((θ + 2 * Real.pi * r) / m) ^ 2
      ≤ ∑ r ∈ range m, (m : ℝ) ^ 2 * F m ((θ + 2 * Real.pi * r) / m) := by
        apply sum_le_sum; intro r _
        rw [sq]
        exact mul_le_mul_of_nonneg_right (F_le _ _) (F_nonneg _ _)
    _ = (m : ℝ) ^ 4 := by rw [← mul_sum, fejer_alias_sum]; ring

/-! ## Twisted momentum floor (Lemma 4) -/

lemma sin_sq_odd (N : ℕ) (hN : 1 ≤ N) (t : ℤ) :
    Real.sin (Real.pi / (2 * N)) ^ 2 ≤ Real.sin ((2 * t + 1) * Real.pi / (2 * N)) ^ 2 := by
  have hN' : (0 : ℝ) < N := by exact_mod_cast hN
  have h2N : (0 : ℤ) < 2 * N := by omega
  set u := (2 * t + 1) % (2 * (N : ℤ)) with hu
  set q := (2 * t + 1) / (2 * (N : ℤ)) with hq
  have hdecomp : u + 2 * (N : ℤ) * q = 2 * t + 1 := Int.emod_add_ediv _ _
  have hu0 : 0 ≤ u := Int.emod_nonneg _ h2N.ne'
  have hu1 : u < 2 * N := Int.emod_lt_of_pos _ h2N
  have hodd : u ≠ 0 := by
    intro h0
    have : 2 * ((N : ℤ) * q) = 2 * t + 1 := by rw [← hdecomp, h0]; ring
    omega
  have hu_ge : (1 : ℤ) ≤ u := by omega
  have hu_le : u ≤ 2 * N - 1 := by omega
  -- the angle is u π/(2N) + q π
  have hang : (2 * t + 1) * Real.pi / (2 * N) = (u : ℝ) * Real.pi / (2 * N) + q * Real.pi := by
    have : ((2 * t + 1 : ℤ) : ℝ) = (u : ℝ) + 2 * N * q := by exact_mod_cast hdecomp.symm
    push_cast at this
    rw [this]; field_simp; ring
  have h1 : ((-1 : ℝ) ^ q) ^ 2 = 1 := by
    rw [← zpow_natCast, ← zpow_mul, mul_comm, zpow_mul]
    norm_num
  rw [hang, Real.sin_add_int_mul_pi, mul_pow, h1, one_mul]
  set z := (u : ℝ) * Real.pi / (2 * N)
  have hpi := Real.pi_pos
  have hz1 : Real.pi / (2 * N) ≤ z := by
    have : (1 : ℝ) ≤ u := by exact_mod_cast hu_ge
    unfold z; apply div_le_div_of_nonneg_right _ (by positivity); nlinarith
  have hz2 : z ≤ Real.pi - Real.pi / (2 * N) := by
    have : (u : ℝ) ≤ 2 * N - 1 := by exact_mod_cast hu_le
    unfold z
    rw [div_le_iff₀ (by positivity)]
    have : Real.pi - Real.pi / (2 * ↑N) = Real.pi * (2 * N - 1) / (2 * N) := by
      field_simp; ring
    rw [this, div_mul_cancel₀ _ (by positivity)]
    nlinarith
  have hx0 : 0 ≤ Real.pi / (2 * N) := by positivity
  have hxhalf : Real.pi / (2 * N) ≤ Real.pi / 2 := by
    apply div_le_div_of_nonneg_left hpi.le (by norm_num)
    have : (1 : ℝ) ≤ N := by exact_mod_cast hN
    linarith
  have hsx : 0 ≤ Real.sin (Real.pi / (2 * N)) :=
    Real.sin_nonneg_of_nonneg_of_le_pi hx0 (by linarith)
  have hmono : Real.sin (Real.pi / (2 * N)) ≤ Real.sin z := by
    rcases le_total z (Real.pi / 2) with hzh | hzh
    · exact Real.sin_le_sin_of_le_of_le_pi_div_two (by linarith) hzh hz1
    · rw [← Real.sin_pi_sub z]
      exact Real.sin_le_sin_of_le_of_le_pi_div_two (by linarith) (by linarith) (by linarith)
  exact pow_le_pow_left₀ hsx hmono 2

/-! ## The last-scale covariance (Lemma 2) and Theorem A -/

/-- Alias momentum `(P + 2πr)/m`. -/
def aliasMom (m : ℕ) (P : ℝ) (r : ℕ) : ℝ := (P + 2 * Real.pi * r) / m

/-- Lattice `p̂² = ∑_d 4 sin²(p_d/2)`. -/
def phat2 (p : Fin 4 → ℝ) : ℝ := ∑ d, 4 * Real.sin (p d / 2) ^ 2

/-- Exponent of the Fejér factor: `2` in the field direction `μ`, `1` otherwise. -/
def ex (μ d : Fin 4) : ℕ := if d = μ then 2 else 1

/-- Averaging weight of alias `r` for blocks of side `m`. -/
def wt (m : ℕ) (μ : Fin 4) (P : Fin 4 → ℝ) (r : Fin 4 → Fin m) : ℝ :=
  ∏ d, F m (aliasMom m (P d) (r d)) ^ ex μ d

/-- Gaussian part of `Γ` at block side `m`. -/
def gaussPart (m : ℕ) (μ : Fin 4) (P : Fin 4 → ℝ) : ℝ :=
  1 / (m : ℝ) ^ 12 * ∑ r : Fin 4 → Fin m, wt m μ P r / phat2 (fun d => aliasMom m (P d) (r d))

/-- Averaged white-noise part from step `i` levels below the last scale. -/
def noisePart (i : ℕ) (μ : Fin 4) (P : Fin 4 → ℝ) : ℝ :=
  1 / ((2 ^ i : ℕ) : ℝ) ^ 12 * ∑ r : Fin 4 → Fin (2 ^ i), wt (2 ^ i) μ P r

/-- `Γ_{n-1}(P)`: covariance symbol of the last-scale block field, `N = 2^n`. -/
def GammaLast (n : ℕ) (μ : Fin 4) (P : Fin 4 → ℝ) : ℝ :=
  gaussPart (2 ^ (n - 1)) μ P + ∑ i ∈ range (n - 1), noisePart i μ P

lemma sum_ex (μ : Fin 4) : ∑ d, ex μ d = 5 := by
  fin_cases μ <;> simp [ex, Fin.sum_univ_four]

lemma wt_nonneg (m : ℕ) (μ : Fin 4) (P : Fin 4 → ℝ) (r : Fin 4 → Fin m) : 0 ≤ wt m μ P r :=
  prod_nonneg (fun _ _ => pow_nonneg (F_nonneg _ _) _)

/-- The alias sum of the weights factorises and is at most `m¹⁰`. -/
lemma sum_wt_le (m : ℕ) (μ : Fin 4) (P : Fin 4 → ℝ) :
    ∑ r : Fin 4 → Fin m, wt m μ P r ≤ (m : ℝ) ^ 10 := by
  have hfac : ∑ r : Fin 4 → Fin m, wt m μ P r
      = ∏ d, ∑ s : Fin m, F m (aliasMom m (P d) s) ^ ex μ d := by
    unfold wt
    rw [prod_univ_sum, Fintype.piFinset_univ]
  have hd : ∀ d : Fin 4, ∑ s : Fin m, F m (aliasMom m (P d) s) ^ ex μ d
      ≤ (m : ℝ) ^ (2 * ex μ d) := by
    intro d
    rw [Fin.sum_univ_eq_sum_range (fun s => F m (aliasMom m (P d) s) ^ ex μ d)]
    unfold ex aliasMom
    split_ifs
    · simpa using fejer_alias_sum_sq m (P d)
    · simpa using (fejer_alias_sum m (P d)).le
  rw [hfac]
  calc ∏ d, ∑ s : Fin m, F m (aliasMom m (P d) s) ^ ex μ d
      ≤ ∏ d : Fin 4, (m : ℝ) ^ (2 * ex μ d) :=
        prod_le_prod (fun _ _ => sum_nonneg (fun _ _ => pow_nonneg (F_nonneg _ _) _))
          (fun d _ => hd d)
    _ = (m : ℝ) ^ 10 := by
        rw [prod_pow_eq_pow_sum, ← mul_sum, sum_ex]
        norm_num

lemma noisePart_le (i : ℕ) (μ : Fin 4) (P : Fin 4 → ℝ) :
    noisePart i μ P ≤ (1 / 4 : ℝ) ^ i := by
  unfold noisePart
  have hpos : (0 : ℝ) < ((2 ^ i : ℕ) : ℝ) := by positivity
  calc 1 / ((2 ^ i : ℕ) : ℝ) ^ 12 * ∑ r : Fin 4 → Fin (2 ^ i), wt (2 ^ i) μ P r
      ≤ 1 / ((2 ^ i : ℕ) : ℝ) ^ 12 * ((2 ^ i : ℕ) : ℝ) ^ 10 :=
        mul_le_mul_of_nonneg_left (sum_wt_le _ _ _) (by positivity)
    _ = (1 / 4 : ℝ) ^ i := by
        field_simp
        rw [show (4 : ℝ) ^ i = (2 ^ i) ^ 2 by rw [← pow_mul, mul_comm, pow_mul]; norm_num]
        ring

lemma geom_quarter (k : ℕ) : ∑ i ∈ range k, (1 / 4 : ℝ) ^ i ≤ 4 / 3 := by
  have h := geom_sum_eq (show (1 / 4 : ℝ) ≠ 1 by norm_num) k
  rw [h]
  have : (0 : ℝ) ≤ (1 / 4 : ℝ) ^ k := by positivity
  rw [div_le_iff_of_neg (by norm_num)]
  nlinarith

/-- Twisted floor of `p̂²` at every alias, given one antiperiodic small-torus direction `a`
whose last-scale coarse momentum is `(2πj + π)/2` (a two-site coarse ring with sign `-1`). -/
lemma phat2_ge (n : ℕ) (hn : 2 ≤ n) (a : Fin 4) (P : Fin 4 → ℝ) (j : ℤ)
    (hPa : P a = (2 * Real.pi * j + Real.pi) / 2) (r : Fin 4 → Fin (2 ^ (n - 1))) :
    4 * Real.sin (Real.pi / (2 * (2 ^ n : ℕ))) ^ 2
      ≤ phat2 (fun d => aliasMom (2 ^ (n - 1)) (P d) (r d)) := by
  unfold phat2
  have hsingle : 4 * Real.sin (aliasMom (2 ^ (n - 1)) (P a) (r a) / 2) ^ 2
      ≤ ∑ d, 4 * Real.sin (aliasMom (2 ^ (n - 1)) (P d) (r d) / 2) ^ 2 :=
    single_le_sum (f := fun d => 4 * Real.sin (aliasMom (2 ^ (n - 1)) (P d) (r d) / 2) ^ 2)
      (fun d _ => by positivity) (mem_univ a)
  refine le_trans ?_ hsingle
  apply mul_le_mul_of_nonneg_left _ (by norm_num)
  have hN : 1 ≤ 2 ^ n := Nat.one_le_two_pow
  have key := sin_sq_odd (2 ^ n) hN (j + 2 * (r a : ℤ))
  convert key using 3
  unfold aliasMom
  rw [hPa]
  have hn1 : (2 : ℝ) ^ n = 2 * 2 ^ (n - 1) := by
    rw [← pow_succ']; congr 1; omega
  push_cast
  rw [hn1]
  field_simp
  ring

/-- **Theorem A (formal form).** For `N = 2^n ≥ 4`, every field direction `μ` and every
coarse momentum with an antiperiodic small-torus direction,
`Γ_{n-1}(P) ≤ 1/(N² sin²(π/(2N))) + 4/3`. -/
theorem gamma_last_le (n : ℕ) (hn : 2 ≤ n) (μ a : Fin 4) (P : Fin 4 → ℝ) (j : ℤ)
    (hPa : P a = (2 * Real.pi * j + Real.pi) / 2) :
    GammaLast n μ P
      ≤ 1 / (((2 ^ n : ℕ) : ℝ) ^ 2 * Real.sin (Real.pi / (2 * (2 ^ n : ℕ))) ^ 2) + 4 / 3 := by
  unfold GammaLast
  set m := 2 ^ (n - 1) with hm
  set s := Real.sin (Real.pi / (2 * (2 ^ n : ℕ))) with hs
  have hmpos : (0 : ℝ) < m := by positivity
  have hNm : ((2 ^ n : ℕ) : ℝ) = 2 * m := by
    have : 2 ^ n = 2 * 2 ^ (n - 1) := by rw [← pow_succ']; congr 1; omega
    rw [this, hm]; push_cast; ring
  -- s > 0
  have hspos : 0 < s := by
    rw [hs]
    apply Real.sin_pos_of_pos_of_lt_pi
    · positivity
    · have : (1 : ℝ) ≤ ((2 ^ n : ℕ) : ℝ) := by exact_mod_cast Nat.one_le_two_pow
      rw [div_lt_iff₀ (by positivity)]
      nlinarith [Real.pi_pos]
  have hlam : 0 < 4 * s ^ 2 := by positivity
  have hgauss : gaussPart m μ P ≤ 1 / (((2 ^ n : ℕ) : ℝ) ^ 2 * s ^ 2) := by
    unfold gaussPart
    calc 1 / (m : ℝ) ^ 12 * ∑ r : Fin 4 → Fin m, wt m μ P r / phat2 (fun d => aliasMom m (P d) (r d))
        ≤ 1 / (m : ℝ) ^ 12 * ∑ r : Fin 4 → Fin m, wt m μ P r / (4 * s ^ 2) := by
          apply mul_le_mul_of_nonneg_left _ (by positivity)
          apply sum_le_sum; intro r _
          apply div_le_div_of_nonneg_left (wt_nonneg _ _ _ _) hlam
          exact phat2_ge n hn a P j hPa r
      _ = 1 / (m : ℝ) ^ 12 / (4 * s ^ 2) * ∑ r : Fin 4 → Fin m, wt m μ P r := by
          rw [mul_sum, mul_sum]; apply sum_congr rfl; intro r _; ring
      _ ≤ 1 / (m : ℝ) ^ 12 / (4 * s ^ 2) * (m : ℝ) ^ 10 :=
          mul_le_mul_of_nonneg_left (sum_wt_le _ _ _) (by positivity)
      _ = 1 / (((2 ^ n : ℕ) : ℝ) ^ 2 * s ^ 2) := by
          rw [hNm]; field_simp; ring
  have hnoise : ∑ i ∈ range (n - 1), noisePart i μ P ≤ 4 / 3 :=
    le_trans (sum_le_sum (fun i _ => noisePart_le i μ P)) (geom_quarter _)
  linarith

/-- Numerical form: for `N ≥ 4`, `N² sin²(π/(2N)) ≥ 2.27`. -/
lemma Nsin_ge (n : ℕ) (hn : 2 ≤ n) :
    (2.27 : ℝ) ≤ ((2 ^ n : ℕ) : ℝ) ^ 2 * Real.sin (Real.pi / (2 * (2 ^ n : ℕ))) ^ 2 := by
  set N : ℝ := ((2 ^ n : ℕ) : ℝ) with hN
  have hN4 : (4 : ℝ) ≤ N := by
    have : 4 ≤ 2 ^ n := by
      calc 4 = 2 ^ 2 := by norm_num
        _ ≤ 2 ^ n := Nat.pow_le_pow_right (by norm_num) hn
    rw [hN]; exact_mod_cast this
  set x := Real.pi / (2 * N) with hx
  have hpi1 := Real.pi_gt_d2
  have hpi2 := Real.pi_lt_d2
  have hx0 : 0 < x := by positivity
  have hxN : N * x = Real.pi / 2 := by rw [hx]; field_simp; ring
  have hx8 : x ≤ Real.pi / 8 := by
    rw [hx, div_le_div_iff₀ (by positivity) (by norm_num)]; nlinarith
  have hx1 : x ≤ 1 := by linarith
  have hsin := Real.sin_gt_sub_cube hx0 hx1
  -- N sin x ≥ N x (1 - x²/4) = (π/2)(1 - x²/4)
  have hx2 : x ^ 2 ≤ (3.15 / 8) ^ 2 := by
    have : x ≤ 3.15 / 8 := by linarith
    exact pow_le_pow_left₀ hx0.le this 2
  have hlow : (1.509 : ℝ) ≤ N * Real.sin x := by
    have h1 : N * (x - x ^ 3 / 4) ≤ N * Real.sin x :=
      mul_le_mul_of_nonneg_left hsin.le (by linarith)
    have h2 : N * (x - x ^ 3 / 4) = (Real.pi / 2) * (1 - x ^ 2 / 4) := by
      rw [show N * (x - x ^ 3 / 4) = (N * x) * (1 - x ^ 2 / 4) by ring, hxN]
    nlinarith
  calc (2.27 : ℝ) ≤ 1.509 ^ 2 := by norm_num
    _ ≤ (N * Real.sin x) ^ 2 := pow_le_pow_left₀ (by norm_num) hlow 2
    _ = N ^ 2 * Real.sin x ^ 2 := by ring

/-- **Theorem A, numerical form.** For `N = 2^n ≥ 4`: `Γ_{n-1}(P) ≤ 1.775`, so the
last-scale effective quadratic form is at least `1/1.775 > 0.563`, uniformly in `N`. -/
theorem gamma_last_le_const (n : ℕ) (hn : 2 ≤ n) (μ a : Fin 4) (P : Fin 4 → ℝ) (j : ℤ)
    (hPa : P a = (2 * Real.pi * j + Real.pi) / 2) :
    GammaLast n μ P ≤ 1.775 := by
  have h1 := gamma_last_le n hn μ a P j hPa
  have h2 := Nsin_ge n hn
  have h3 : 1 / (((2 ^ n : ℕ) : ℝ) ^ 2 * Real.sin (Real.pi / (2 * (2 ^ n : ℕ))) ^ 2)
      ≤ 1 / 2.27 := one_div_le_one_div_of_le (by norm_num) h2
  have : (1 / 2.27 : ℝ) + 4 / 3 ≤ 1.775 := by norm_num
  linarith

#print axioms gamma_last_le
#print axioms gamma_last_le_const

end YMGauss
