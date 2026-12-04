import Mathlib

/-- Printed statement 1 of the appendix (step (a) of Theorem 5.2, bounded case); proof written by the challenger. -/
theorem contraction_of_doubling_general (x : ℕ → ℝ) (c M : ℝ) (hc : 0 ≤ c)
    (hM : ∀ k, x k ≤ M) (h : ∀ k, x k ^ 2 ≤ c * x (k + 1)) :
    x 0 ≤ c := by
  by_contra hlt
  push_neg at hlt
  have hpos : 0 < x 0 - c := by linarith
  have key : ∀ k : ℕ, c + ((k : ℝ) + 1) * (x 0 - c) ≤ x k := by
    intro k
    induction k with
    | zero => simp
    | succ k ih =>
      have hk := h k
      have hkpos : (0:ℝ) ≤ (k:ℝ) := Nat.cast_nonneg k
      have hxk : c < x k := by nlinarith
      rcases eq_or_lt_of_le hc with hc0 | hcpos
      · have h0 : x k ^ 2 ≤ 0 := by
          have := hk
          rw [← hc0] at this
          simpa using this
        nlinarith [sq_nonneg (x k)]
      · have h1 : c * (2 * x k - c) ≤ c * x (k + 1) := by nlinarith [sq_nonneg (x k - c)]
        have h2 : 2 * x k - c ≤ x (k + 1) := le_of_mul_le_mul_left h1 hcpos
        push_cast
        nlinarith
  obtain ⟨n, hn⟩ := exists_nat_gt ((M - c) / (x 0 - c))
  have h3 := key n
  have h4 := hM n
  have h5 : (M - c) < n * (x 0 - c) := by
    rwa [div_lt_iff hpos] at hn
  nlinarith

/-- Printed statement 3 (Proposition 5.5(b), finitely many atoms). -/
theorem tilt_bound {I : Type*} [Fintype I] (w e : I → ℝ) (D s t : ℝ)
    (hw : ∀ i, 0 ≤ w i) (he : ∀ i, D ≤ e i) (ht : 0 ≤ t) :
    ∑ i, w i * Real.exp (-(s + t) * e i)
      ≤ Real.exp (-t * D) * ∑ i, w i * Real.exp (-s * e i) := by
  rw [Finset.mul_sum]
  apply Finset.sum_le_sum
  intro i _
  have h1 : Real.exp (-(s + t) * e i) = Real.exp (-t * e i) * Real.exp (-s * e i) := by
    rw [← Real.exp_add]; ring_nf
  have h2 : Real.exp (-t * e i) ≤ Real.exp (-t * D) := by
    apply Real.exp_le_exp.mpr
    nlinarith [he i]
  have h3 : 0 ≤ Real.exp (-s * e i) := (Real.exp_pos _).le
  rw [h1]
  have := hw i
  nlinarith [mul_le_mul_of_nonneg_right h2 h3, mul_nonneg (hw i) h3]

/-- Printed statement 2 (the boost of Lemma 5.11). -/
theorem boost_energy_below (E p m : ℝ) (hE : 0 < E) (hp : |p| ≤ E)
    (hm : 0 < m) (hmass : E ^ 2 - p ^ 2 < m ^ 2) :
    ∃ v : ℝ, -1 < v ∧ v < 1 ∧
      0 < (E - v * p) / Real.sqrt (1 - v ^ 2) ∧
      (E - v * p) / Real.sqrt (1 - v ^ 2) < m := by
  -- reduction: enough to find v in (-1,1) with 0 < E - v p and (E - v p)^2 < m^2 (1 - v^2)
  have red : ∀ v : ℝ, -1 < v → v < 1 → 0 < E - v * p → (E - v * p) ^ 2 < m ^ 2 * (1 - v ^ 2) →
      (0 < (E - v * p) / Real.sqrt (1 - v ^ 2) ∧ (E - v * p) / Real.sqrt (1 - v ^ 2) < m) := by
    intro v hv1 hv2 ha hsq
    have hw : 0 < 1 - v ^ 2 := by nlinarith
    have hs : 0 < Real.sqrt (1 - v ^ 2) := Real.sqrt_pos.mpr hw
    refine ⟨div_pos ha hs, ?_⟩
    rw [div_lt_iff hs]
    have hss : Real.sqrt (1 - v ^ 2) ^ 2 = 1 - v ^ 2 := Real.sq_sqrt hw.le
    have hms : 0 < m * Real.sqrt (1 - v ^ 2) := mul_pos hm hs
    have : (E - v * p) ^ 2 < (m * Real.sqrt (1 - v ^ 2)) ^ 2 := by
      rw [mul_pow, hss]; exact hsq
    exact lt_of_pow_lt_pow_left 2 hms.le this
  have hp' := abs_le.mp hp
  by_cases hlt : |p| < E
  · -- timelike: rest frame v = p / E
    have hp2 := abs_lt.mp hlt
    refine ⟨p / E, ?_, ?_, ?_⟩
    · rw [lt_div_iff hE]; linarith
    · rw [div_lt_iff hE]; linarith
    · have hdiff : 0 < E ^ 2 - p ^ 2 := by nlinarith
      apply red
      · rw [lt_div_iff hE]; linarith
      · rw [div_lt_iff hE]; linarith
      · have : E - p / E * p = (E ^ 2 - p ^ 2) / E := by field_simp; ring
        rw [this]; exact div_pos hdiff hE
      · have h1 : E - p / E * p = (E ^ 2 - p ^ 2) / E := by field_simp; ring
        have h2 : (1 - (p / E) ^ 2) = (E ^ 2 - p ^ 2) / E ^ 2 := by field_simp
        rw [h1, h2, div_pow, mul_div_assoc']
        apply div_lt_div_of_pos_right _ (by positivity)
        nlinarith
  · -- lightlike: |p| = E, v = ± E^2/(E^2+m^2)
    have habs : |p| = E := le_antisymm hp (not_lt.mp hlt)
    have hden : 0 < E ^ 2 + m ^ 2 := by positivity
    have hpp : p ^ 2 = E ^ 2 := by rw [← habs, sq_abs]
    refine ⟨p * E / (E ^ 2 + m ^ 2), ?_, ?_, ?_⟩
    · rw [lt_div_iff hden]; nlinarith [hp'.1, hp'.2, sq_nonneg (E + p), sq_pos_of_pos hm]
    · rw [div_lt_iff hden]; nlinarith [hp'.1, hp'.2, sq_nonneg (E - p), sq_pos_of_pos hm]
    · have hv1 : -1 < p * E / (E ^ 2 + m ^ 2) := by
        rw [lt_div_iff hden]; nlinarith [hp'.1, hp'.2, sq_nonneg (E + p), sq_pos_of_pos hm]
      have hv2 : p * E / (E ^ 2 + m ^ 2) < 1 := by
        rw [div_lt_iff hden]; nlinarith [hp'.1, hp'.2, sq_nonneg (E - p), sq_pos_of_pos hm]
      have h1 : E - p * E / (E ^ 2 + m ^ 2) * p = E * m ^ 2 / (E ^ 2 + m ^ 2) := by
        field_simp; nlinarith [hpp]
      have h2 : 1 - (p * E / (E ^ 2 + m ^ 2)) ^ 2 = m ^ 2 * (2 * E ^ 2 + m ^ 2) / (E ^ 2 + m ^ 2) ^ 2 := by
        field_simp; nlinarith [hpp]
      apply red _ hv1 hv2
      · rw [h1]; positivity
      · rw [h1, h2, div_pow, mul_div_assoc']
        apply div_lt_div_of_pos_right _ (by positivity)
        have hm2 : 0 < m ^ 2 := by positivity
        have hE2 : 0 < E ^ 2 := by positivity
        nlinarith [mul_pos hm2 hm2, mul_pos hE2 hm2, mul_pos (mul_pos hm2 hm2) hE2, mul_pos (mul_pos hm2 hm2) hm2]

#print axioms contraction_of_doubling_general
#print axioms tilt_bound
#print axioms boost_energy_below
