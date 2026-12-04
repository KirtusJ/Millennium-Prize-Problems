import Mathlib

/-!
Three elementary real-analysis lemmas (Lean 4.12.0, Mathlib v4.12.0).

1. `contraction_of_doubling`  : a bounded sequence with x_k^2 ≤ c x_{k+1} has x_0 ≤ c.
   (`contraction_of_doubling_general` is the same without the hypothesis `0 ≤ x k`,
   which the proof does not use.)
2. `boost_energy_below`       : in 1+1 variables a boost brings the energy below m.
3. `tilt_bound`               : finite effective-mass (exponential tilt) bound.
-/

namespace YmGs

/-- Control: for y_0 = 3/2, y_{k+1} = y_k^2 one has y_k = (3/2)^(2^k);
y_3 = (3/2)^8 ≤ 100 < (3/2)^16 = y_4. -/
theorem control_doubling :
    ((3 / 2 : ℚ) ^ 8 = 6561 / 256) ∧ ((3 / 2 : ℚ) ^ 8 ≤ 100) ∧
      ((3 / 2 : ℚ) ^ 16 = 43046721 / 65536) ∧ (100 < (3 / 2 : ℚ) ^ 16) := by
  norm_num

/-! ### Lemma 1 -/

/-- General form: the hypothesis `0 ≤ x k` is not needed. -/
theorem contraction_of_doubling_general (x : ℕ → ℝ) (c M : ℝ) (hc : 0 ≤ c)
    (hM : ∀ k, x k ≤ M) (h : ∀ k, x k ^ 2 ≤ c * x (k + 1)) : x 0 ≤ c := by
  by_contra hcon
  push_neg at hcon
  rcases hc.eq_or_lt with hc0 | hcpos
  · -- c = 0
    have h0 := h 0
    rw [← hc0, zero_mul] at h0
    have h00 : x 0 = 0 := by nlinarith [sq_nonneg (x 0)]
    linarith
  · -- c > 0 : x k ≥ c + (k+1) (x 0 - c)
    have hdpos : 0 < x 0 - c := by linarith
    have key : ∀ k : ℕ, c + ((k : ℝ) + 1) * (x 0 - c) ≤ x k := by
      intro k
      induction k with
      | zero =>
        simp only [Nat.cast_zero, zero_add, one_mul]
        linarith
      | succ k ih =>
        have hk := h k
        have hkd : 0 ≤ (k : ℝ) * (x 0 - c) := by positivity
        have h1 : (c + ((k : ℝ) + 1) * (x 0 - c)) ^ 2 ≤ x k ^ 2 :=
          pow_le_pow_left (by positivity) ih 2
        have h2 : c * (c + 2 * (((k : ℝ) + 1) * (x 0 - c))) ≤ c * x (k + 1) := by
          nlinarith [sq_nonneg (((k : ℝ) + 1) * (x 0 - c))]
        have h3 := le_of_mul_le_mul_left h2 hcpos
        push_cast
        nlinarith
    obtain ⟨n, hn⟩ := exists_nat_gt ((M - c) / (x 0 - c))
    have h4 := key n
    have h5 := hM n
    rw [div_lt_iff hdpos] at hn
    nlinarith

/-- Lemma 1 exactly as stated in the task. -/
theorem contraction_of_doubling (x : ℕ → ℝ) (c M : ℝ) (hc : 0 ≤ c)
    (hx : ∀ k, 0 ≤ x k) (hM : ∀ k, x k ≤ M) (h : ∀ k, x k ^ 2 ≤ c * x (k + 1)) : x 0 ≤ c :=
  contraction_of_doubling_general x c M hc hM h

/-! ### Lemma 2 -/

/-- Comparing squares: a positive `N` with `N^2 < m^2 u` has `0 < N / √u < m`. -/
theorem div_sqrt_bounds (N m u : ℝ) (hN : 0 < N) (hm : 0 < m) (hu : 0 < u)
    (h : N ^ 2 < m ^ 2 * u) : 0 < N / Real.sqrt u ∧ N / Real.sqrt u < m := by
  have hs : 0 < Real.sqrt u := Real.sqrt_pos.mpr hu
  refine ⟨div_pos hN hs, ?_⟩
  rw [div_lt_iff hs]
  by_contra hcon
  push_neg at hcon
  have h1 : (m * Real.sqrt u) ^ 2 ≤ N ^ 2 := pow_le_pow_left (by positivity) hcon 2
  rw [mul_pow, Real.sq_sqrt hu.le] at h1
  linarith

/-- There is `w ∈ (0,1)` with `E^2 (1 - w) < m^2`. -/
theorem exists_rapidity (E m : ℝ) (hE : 0 < E) (hm : 0 < m) :
    ∃ w : ℝ, 0 < w ∧ w < 1 ∧ E ^ 2 * (1 - w) < m ^ 2 := by
  have hE2 : 0 < E ^ 2 := pow_pos hE 2
  have hm2 : 0 < m ^ 2 := pow_pos hm 2
  have hpos : 0 < E ^ 2 + m ^ 2 := by linarith
  refine ⟨E ^ 2 / (E ^ 2 + m ^ 2), div_pos hE2 hpos, ?_, ?_⟩
  · rw [div_lt_one hpos]
    linarith
  · have h1 : 1 - E ^ 2 / (E ^ 2 + m ^ 2) = m ^ 2 / (E ^ 2 + m ^ 2) := by
      field_simp
    rw [h1, ← mul_div_assoc, div_lt_iff hpos]
    nlinarith [mul_pos hm2 hm2]

theorem boost_energy_below (E p m : ℝ) (hE : 0 < E) (hp : |p| ≤ E) (hm : 0 < m)
    (hmass : E ^ 2 - p ^ 2 < m ^ 2) :
    ∃ v : ℝ, -1 < v ∧ v < 1 ∧ 0 < (E - v * p) / Real.sqrt (1 - v ^ 2) ∧
      (E - v * p) / Real.sqrt (1 - v ^ 2) < m := by
  obtain ⟨v, hv⟩ : ∃ v : ℝ, p = v * E := ⟨p / E, by field_simp⟩
  subst hv
  have hv1 : |v| ≤ 1 := by
    rw [abs_mul, abs_of_pos hE] at hp
    exact le_of_mul_le_mul_right (by linarith : |v| * E ≤ 1 * E) hE
  have hm2 : 0 < m ^ 2 := pow_pos hm 2
  rcases hv1.lt_or_eq with hlt | heq
  · -- timelike case: boost to the rest frame, v = p / E
    obtain ⟨hlo, hhi⟩ := abs_lt.mp hlt
    have hu : 0 < 1 - v ^ 2 := by nlinarith
    have hN : 0 < E - v * (v * E) := by
      have : E - v * (v * E) = E * (1 - v ^ 2) := by ring
      rw [this]
      exact mul_pos hE hu
    have h1 : E ^ 2 * (1 - v ^ 2) < m ^ 2 := by
      have : E ^ 2 * (1 - v ^ 2) = E ^ 2 - (v * E) ^ 2 := by ring
      rw [this]
      exact hmass
    have h2 := mul_lt_mul_of_pos_right h1 hu
    have hsq : (E - v * (v * E)) ^ 2 < m ^ 2 * (1 - v ^ 2) := by
      have : (E - v * (v * E)) ^ 2 = E ^ 2 * (1 - v ^ 2) * (1 - v ^ 2) := by ring
      rw [this]
      exact h2
    obtain ⟨g1, g2⟩ := div_sqrt_bounds _ m _ hN hm hu hsq
    exact ⟨v, hlo, hhi, g1, g2⟩
  · -- lightlike case: p = ± E, boost along p with speed w close to 1
    obtain ⟨w, hw0, hw1, hw⟩ := exists_rapidity E m hE hm
    have h1 : E ^ 2 * (1 - w) < m ^ 2 * (1 + w) := by nlinarith [mul_pos hm2 hw0]
    have h2 := mul_lt_mul_of_pos_right h1 (sub_pos.mpr hw1)
    have hvsq : v ^ 2 = 1 := by
      rcases (abs_eq zero_le_one).mp heq with h | h <;> rw [h] <;> norm_num
    have hu : 0 < 1 - (v * w) ^ 2 := by
      have : 1 - (v * w) ^ 2 = 1 - v ^ 2 * w ^ 2 := by ring
      rw [this, hvsq]
      nlinarith
    have hNeq : E - v * w * (v * E) = E * (1 - w) := by
      have : E - v * w * (v * E) = E * (1 - v ^ 2 * w) := by ring
      rw [this, hvsq, one_mul]
    have hN : 0 < E - v * w * (v * E) := by
      rw [hNeq]
      exact mul_pos hE (sub_pos.mpr hw1)
    have hsq : (E - v * w * (v * E)) ^ 2 < m ^ 2 * (1 - (v * w) ^ 2) := by
      have e1 : 1 - (v * w) ^ 2 = 1 - v ^ 2 * w ^ 2 := by ring
      rw [hNeq, e1, hvsq]
      nlinarith
    obtain ⟨g1, g2⟩ := div_sqrt_bounds _ m _ hN hm hu hsq
    have hvw : -1 < v * w ∧ v * w < 1 := by
      rcases (abs_eq zero_le_one).mp heq with h | h <;> rw [h] <;> constructor <;> linarith
    exact ⟨v * w, hvw.1, hvw.2, g1, g2⟩

/-! ### Lemma 3 -/

theorem tilt_bound {ι : Type*} [Fintype ι] (w e : ι → ℝ) (Δ s t : ℝ)
    (hw : ∀ i, 0 ≤ w i) (he : ∀ i, Δ ≤ e i) (ht : 0 ≤ t) :
    ∑ i, w i * Real.exp (-(s + t) * e i) ≤ Real.exp (-t * Δ) * ∑ i, w i * Real.exp (-s * e i) := by
  rw [Finset.mul_sum]
  apply Finset.sum_le_sum
  intro i _
  have h1 : Real.exp (-(s + t) * e i) = Real.exp (-t * e i) * Real.exp (-s * e i) := by
    rw [← Real.exp_add]
    congr 1
    ring
  have h2 : Real.exp (-t * e i) ≤ Real.exp (-t * Δ) := by
    apply Real.exp_le_exp.mpr
    nlinarith [mul_le_mul_of_nonneg_left (he i) ht]
  have h3 : 0 ≤ w i * Real.exp (-s * e i) := mul_nonneg (hw i) (Real.exp_pos _).le
  rw [h1]
  calc w i * (Real.exp (-t * e i) * Real.exp (-s * e i))
      = Real.exp (-t * e i) * (w i * Real.exp (-s * e i)) := by ring
    _ ≤ Real.exp (-t * Δ) * (w i * Real.exp (-s * e i)) := mul_le_mul_of_nonneg_right h2 h3

end YmGs

#print axioms YmGs.control_doubling
#print axioms YmGs.contraction_of_doubling_general
#print axioms YmGs.contraction_of_doubling
#print axioms YmGs.div_sqrt_bounds
#print axioms YmGs.exists_rapidity
#print axioms YmGs.boost_energy_below
#print axioms YmGs.tilt_bound
