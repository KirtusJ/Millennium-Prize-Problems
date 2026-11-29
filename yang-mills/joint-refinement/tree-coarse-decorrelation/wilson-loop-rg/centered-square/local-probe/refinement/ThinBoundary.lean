import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Millennium.G4.ThinBoundary

/-- The moment loses a free coordinate unless every occupied layer is paired. -/
theorem pairedLayers (xs : List ℕ) (h : ∀ n ∈ xs, 2 ≤ n) :
    2*xs.length ≤ xs.sum ∧ (2*xs.length = xs.sum → ∀ n ∈ xs, n=2) := by
  induction xs with
  | nil => simp
  | cons k tail ih =>
    have hk : 2 ≤ k := h k (by simp)
    have ht : ∀ n ∈ tail, 2 ≤ n := fun n hn => h n (by simp [hn])
    obtain ⟨hsize,hpair⟩ := ih ht
    constructor
    · simp only [List.length_cons, List.sum_cons]
      omega
    · intro heq n hn
      simp only [List.length_cons, List.sum_cons] at heq
      rcases List.mem_cons.mp hn with hhead | htail
      · omega
      · exact hpair (by omega) n htail

/-- Twice the exponent in the count is strictly below three times the moment order. -/
theorem exceptionalCount (layers rows cols order : ℕ)
    (hl : 2*layers < order) (hr : rows+cols ≤ order) :
    2*(layers+rows+cols)+1 ≤ 3*order := by omega

/-- Add uniform errors when replacing one paired mark at a time, even if the pairs interact. -/
theorem replacePair (original remainder h moment err budget : ℝ)
    (h1 : |original - h*remainder| ≤ err) (h2 : |remainder - moment| ≤ budget)
    (hc : |h| ≤ 1) (hb : 0 ≤ budget) :
    |original - h*moment| ≤ err + budget := by
  calc
    |original - h*moment| = |(original-h*remainder)+h*(remainder-moment)| := by ring_nf
    _ ≤ |original-h*remainder| + |h*(remainder-moment)| := abs_add_le _ _
    _ ≤ err+budget := by
      rw [abs_mul]
      exact add_le_add h1 ((mul_le_mul_of_nonneg_left h2 (abs_nonneg h)).trans
        ((mul_le_mul_of_nonneg_right hc hb).trans_eq (one_mul budget)))

/-- Small uniform deviations of a probability give a variance bound proportional to its mean. -/
theorem rareCell {ι : Type*} [Fintype ι] (w u : ι → ℝ) (p δ : ℝ)
    (hw : ∀ i, 0 ≤ w i) (hu : ∀ i, 0 ≤ u i) (h : ∀ i, u i - p ≤ δ)
    (hm : ∑ i, w i*u i = p) :
    ∑ i, w i*(u i*(u i-p)) ≤ p*δ := by
  calc
    ∑ i, w i*(u i*(u i-p)) ≤ ∑ i, (w i*u i)*δ := by
      apply Finset.sum_le_sum
      intro i _
      rw [← mul_assoc]
      exact mul_le_mul_of_nonneg_left (h i) (mul_nonneg (hw i) (hu i))
    _ = p*δ := by rw [← Finset.sum_mul, hm]

/-- The intermediate reflection cut removes the single-loop counterterm from the error estimate. -/
theorem normalizedCut (cov mirror leakage κ : ℝ) (hk : 0 < κ)
    (h : cov^2 ≤ (κ^2*mirror)*leakage) :
    cov^2/κ^2 ≤ mirror*leakage := by
  apply (div_le_iff₀ (sq_pos_of_pos hk)).2
  nlinarith only [h]

#print axioms pairedLayers
#print axioms exceptionalCount
#print axioms replacePair
#print axioms rareCell
#print axioms normalizedCut
end Millennium.G4.ThinBoundary
