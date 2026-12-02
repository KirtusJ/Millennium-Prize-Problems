import Mathlib.MeasureTheory.Integral.Bochner.Set
import Mathlib.Tactic.Linarith

open MeasureTheory Set

namespace PhaseAndBlock

/-- A continuous nonnegative source weight vanishes in the mixture exactly when
    it vanishes in every phase, including individual phases of measure zero. -/
theorem mixed_zero_iff {X : Type*} [MeasurableSpace X] [TopologicalSpace X]
    [OpensMeasurableSpace X] {μ : Measure X} [μ.IsOpenPosMeasure]
    {w : X → ℝ} (hc : Continuous w) (hi : Integrable w μ) (hn : 0 ≤ w) :
    (∫ x, w x ∂μ) = 0 ↔ ∀ x, w x = 0 := by
  constructor
  · intro h x
    by_contra hx
    have hp : 0 < ∫ x, w x ∂μ := integral_pos_of_integrable_nonneg_nonzero hc hi hn hx
    linarith
  · intro h
    simp [h]

/-- Once the spectrum is the closed union, absence on an open band is exactly
    absence on that band in all component spectra. -/
theorem open_band {X I : Type*} [TopologicalSpace X] (s : I → Set X)
    {u : Set X} (hu : IsOpen u) :
    (closure (⋃ i, s i) ∩ u).Nonempty ↔ ∃ i, (s i ∩ u).Nonempty := by
  rw [closure_inter_open_nonempty_iff hu]
  constructor
  · rintro ⟨x, h, hx⟩
    obtain ⟨i, hi⟩ := mem_iUnion.mp h
    exact ⟨i, x, hi, hx⟩
  · rintro ⟨i, x, hi, hx⟩
    exact ⟨x, mem_iUnion.mpr ⟨i, hi⟩, hx⟩

/-- The Schur constants from the exact oriented-plaquette certificate. -/
theorem block_constants (a b u v : ℝ) (h₃ : a ≤ 5 * (21/2) * b)
    (h₄ : u ≤ (91/8) * (57/2) * v) :
    (2/105) * a ≤ b ∧ (16/5187) * u ≤ v := by
  constructor <;> linarith

#print axioms mixed_zero_iff
#print axioms open_band
#print axioms block_constants
end PhaseAndBlock
