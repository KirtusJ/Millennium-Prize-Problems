/-
Algebraic and elementary-analytic steps of Proposition G.13 (NOTE.md §11; paper Proposition F.9).
Lean 4.19.0, Mathlib v4.19.0. Not formalised: the monopole representation (Lemma G.12), the
lattice-sum identity for the photons, and the concavity bound for arsinh.
-/
import Mathlib

open Real

namespace Villain

/-- Step used for the monopole tail: `k² − 1 ≥ 3(k − 1)` for `k ≥ 1`. -/
theorem sq_sub_one_ge (k : ℤ) (hk : 1 ≤ k) : 3 * (k - 1) ≤ k ^ 2 - 1 := by
  rcases eq_or_lt_of_le hk with h | h
  · subst h; norm_num
  · have h2 : 2 ≤ k := by omega
    nlinarith [mul_nonneg (by linarith : (0:ℤ) ≤ k - 1) (by linarith : (0:ℤ) ≤ k - 2)]

/-- Term bound for the monopole tail: `e^{−u k²} ≤ e^{−u} (e^{−3u})^{k−1}` for `u ≥ 0`, `k ≥ 1`. -/
theorem term_le (u : ℝ) (hu : 0 ≤ u) (k : ℕ) :
    rexp (-u * ((k : ℝ) + 1) ^ 2) ≤ rexp (-u) * (rexp (-3 * u)) ^ k := by
  rw [← Real.exp_nat_mul, ← Real.exp_add]
  apply Real.exp_le_exp.mpr
  have hk : (0 : ℝ) ≤ (k : ℝ) * ((k : ℝ) - 1) := by
    rcases k with _ | m
    · simp
    · push_cast; nlinarith [(Nat.cast_nonneg m : (0:ℝ) ≤ m)]
  nlinarith [mul_nonneg hu hk]

/-- The monopole tail: every partial sum of `Σ_{k≥1} e^{−u k²}` is at most `e^{−u}/(1 − e^{−3u})`, `u > 0`. -/
theorem tail_le (u : ℝ) (hu : 0 < u) (n : ℕ) :
    ∑ k ∈ Finset.range n, rexp (-u * ((k : ℝ) + 1) ^ 2) ≤ rexp (-u) / (1 - rexp (-3 * u)) := by
  set r := rexp (-3 * u) with hr
  have r0 : 0 ≤ r := (Real.exp_pos _).le
  have r1 : r < 1 := by rw [hr]; exact (Real.exp_lt_exp.mpr (by linarith)).trans_eq Real.exp_zero
  calc ∑ k ∈ Finset.range n, rexp (-u * ((k : ℝ) + 1) ^ 2)
      ≤ ∑ k ∈ Finset.range n, rexp (-u) * r ^ k :=
        Finset.sum_le_sum (fun k _ => term_le u hu.le k)
    _ = rexp (-u) * ∑ k ∈ Finset.range n, r ^ k := by rw [Finset.mul_sum]
    _ ≤ rexp (-u) * (1 / (1 - r)) := by
        apply mul_le_mul_of_nonneg_left _ (Real.exp_pos _).le
        have h1 : 0 < 1 - r := by linarith
        rw [le_div_iff₀ h1, mul_comm, mul_neg_geom_sum]
        linarith [pow_nonneg r0 n]
    _ = rexp (-u) / (1 - r) := by ring

/-- Photon step: `log((1+x)/(1−x)) ≤ 2x/(1−x)` for `0 ≤ x < 1`; with `x = e^{−nω}` this is
`log coth(nω/2) ≤ 2e^{−nω}/(1 − e^{−nω})`. -/
theorem log_coth_le (x : ℝ) (h0 : 0 ≤ x) (h1 : x < 1) :
    Real.log ((1 + x) / (1 - x)) ≤ 2 * x / (1 - x) := by
  have hd : 0 < 1 - x := by linarith
  have hp : 0 < (1 + x) / (1 - x) := div_pos (by linarith) hd
  calc Real.log ((1 + x) / (1 - x)) ≤ (1 + x) / (1 - x) - 1 := Real.log_le_sub_one_of_pos hp
    _ = 2 * x / (1 - x) := by field_simp; ring

/-- Two-sided bound of the ratio: from `A ≤ Z ≤ A(1+E)` on both tori, the ratio `Z₁²/Z₂` lies between
`(A₁²/A₂)/(1+E₂)` and `(A₁²/A₂)(1+E₁)²`. -/
theorem ratio_sandwich (A₁ A₂ Z₁ Z₂ E₁ E₂ : ℝ) (hA₁ : 0 < A₁) (hA₂ : 0 < A₂)
    (hE₁ : 0 ≤ E₁) (hE₂ : 0 ≤ E₂)
    (l₁ : A₁ ≤ Z₁) (u₁ : Z₁ ≤ A₁ * (1 + E₁)) (l₂ : A₂ ≤ Z₂) (u₂ : Z₂ ≤ A₂ * (1 + E₂)) :
    A₁ ^ 2 / A₂ / (1 + E₂) ≤ Z₁ ^ 2 / Z₂ ∧ Z₁ ^ 2 / Z₂ ≤ A₁ ^ 2 / A₂ * (1 + E₁) ^ 2 := by
  have hZ₁ : 0 < Z₁ := lt_of_lt_of_le hA₁ l₁
  have hZ₂ : 0 < Z₂ := lt_of_lt_of_le hA₂ l₂
  constructor
  · rw [div_div, div_le_div_iff₀ (by positivity) hZ₂]
    have : A₁ ^ 2 ≤ Z₁ ^ 2 := pow_le_pow_left₀ hA₁.le l₁ 2
    nlinarith [mul_le_mul this u₂ hZ₂.le (by positivity)]
  · rw [div_le_iff₀ hZ₂]
    have h1 : Z₁ ^ 2 ≤ (A₁ * (1 + E₁)) ^ 2 := pow_le_pow_left₀ hZ₁.le u₁ 2
    have h2 : A₁ ^ 2 / A₂ * (1 + E₁) ^ 2 * A₂ = (A₁ * (1 + E₁)) ^ 2 := by field_simp; ring
    nlinarith [mul_le_mul_of_nonneg_left l₂ (by positivity : (0:ℝ) ≤ A₁ ^ 2 / A₂ * (1 + E₁) ^ 2)]

/-- Monotonicity of the monopole term: for `3 ≤ cN` (so `c > 0`), `N ≤ M` gives `M³e^{−cM} ≤ N³e^{−cN}`. -/
theorem cube_exp_antitone (c N M : ℝ) (hN : 0 < N) (hNM : N ≤ M) (h3 : 3 ≤ c * N) :
    M ^ 3 * rexp (-c * M) ≤ N ^ 3 * rexp (-c * N) := by
  have hM : 0 < M := lt_of_lt_of_le hN hNM
  have hlog : Real.log (M / N) ≤ M / N - 1 := Real.log_le_sub_one_of_pos (div_pos hM hN)
  have key : 3 * Real.log (M / N) ≤ c * (M - N) := by
    have : 3 * (M / N - 1) ≤ c * (M - N) := by
      rw [show M / N - 1 = (M - N) / N by field_simp]
      rw [mul_div_assoc', div_le_iff₀ hN]
      nlinarith [sub_nonneg.mpr hNM]
    linarith
  have e1 : M ^ 3 = N ^ 3 * rexp (3 * Real.log (M / N)) := by
    rw [show (3 : ℝ) * Real.log (M / N) = Real.log ((M / N) ^ 3) by rw [Real.log_pow]; norm_num,
      Real.exp_log (by positivity)]
    field_simp
  rw [e1, mul_assoc, ← Real.exp_add]
  apply mul_le_mul_of_nonneg_left _ (by positivity)
  apply Real.exp_le_exp.mpr
  linarith

/-- The denominator of the monopole term decreases: `u ≤ v` gives `1/(1 − e^{−3v}) ≤ 1/(1 − e^{−3u})`, `u > 0`. -/
theorem denom_antitone (u v : ℝ) (hu : 0 < u) (huv : u ≤ v) :
    1 / (1 - rexp (-3 * v)) ≤ 1 / (1 - rexp (-3 * u)) := by
  have a : rexp (-3 * u) < 1 := (Real.exp_lt_exp.mpr (by linarith)).trans_eq Real.exp_zero
  have b : rexp (-3 * v) ≤ rexp (-3 * u) := Real.exp_le_exp.mpr (by linarith)
  apply one_div_le_one_div_of_le (by linarith)
  linarith

end Villain

#print axioms Villain.sq_sub_one_ge
#print axioms Villain.term_le
#print axioms Villain.tail_le
#print axioms Villain.log_coth_le
#print axioms Villain.ratio_sandwich
#print axioms Villain.cube_exp_antitone
#print axioms Villain.denom_antitone
