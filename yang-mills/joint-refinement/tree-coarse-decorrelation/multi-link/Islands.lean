import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Tactic.Ring

namespace Millennium.G4.Islands

/-- Raw mixed moment after two independent islands are integrated. -/
theorem twoIslandProduct (lp lm rp rm lpm rpm : ℝ) :
    lpm + rpm - lp * rm - rp * lm =
    (lpm - lp * lm) + (rpm - rp * rm) + (lp - rp) * (lm - rm) := by ring

/-- A common upper bound survives every fixed convex mixture of the pairs. -/
theorem mixtureBound {ι : Type*} (s : Finset ι) (w v : ι → ℝ) (c : ℝ)
    (hw : ∀ i ∈ s, 0 ≤ w i) (ht : ∑ i ∈ s, w i = 1)
    (hb : ∀ i ∈ s, v i ≤ c) :
    ∑ i ∈ s, w i * v i ≤ c := by
  calc
    _ ≤ ∑ i ∈ s, w i * c :=
      Finset.sum_le_sum fun i hi => mul_le_mul_of_nonneg_left (hb i hi) (hw i hi)
    _ = c := by rw [← Finset.sum_mul, ht, one_mul]

/-- A relative bound on each positive integral certifies the signed difference. -/
theorem truncatedGain (r iPlus iMinus wPlus wMinus : ℝ) (hr : 0 < r)
    (hPlus : iPlus ≤ wPlus) (hMinus : r * wMinus ≤ iMinus)
    (test : iMinus < r * iPlus) : wMinus < wPlus := by
  apply (mul_lt_mul_left hr).mp
  exact lt_of_le_of_lt hMinus (lt_of_lt_of_le test (mul_le_mul_of_nonneg_left hPlus hr.le))

#print axioms twoIslandProduct
#print axioms mixtureBound
#print axioms truncatedGain
end Millennium.G4.Islands
