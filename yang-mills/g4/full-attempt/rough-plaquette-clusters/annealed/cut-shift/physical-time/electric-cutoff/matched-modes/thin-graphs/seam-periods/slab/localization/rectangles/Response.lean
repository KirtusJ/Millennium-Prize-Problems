import Mathlib.Analysis.SpecialFunctions.Pow.Real

namespace Response

/-- A single colour coordinate of the closed-cube quadratic cancellation.
The four adjacent squares contribute their mixed terms after polarization. -/
theorem cube (a b c d e f : ℝ) (closed : a+b+c+d+e+f=0) :
    ((a+c)^2-(b+c)^2 + ((a+d)^2-(b+d)^2) +
     ((a+e)^2-(b+e)^2) + ((a+f)^2-(b+f)^2)) / 2 -
      (a^2-b^2) = 0 := by
  calc
    _ = (a-b)*(a+b+c+d+e+f) := by ring
    _ = 0 := by rw [closed, mul_zero]

/-- The three evaluated colour-axis triples separate all cubic coefficients. -/
theorem cubic (u v w : ℝ) (a : -u-v=0) (b : u+w=0) (c : -v-w=0) :
    u=0 ∧ v=0 ∧ w=0 := by
  exact ⟨by linarith, by linarith, by linarith⟩

/-- Transferring a measured fractional deficit across a cut in spin.
Here s is the square root of the deficit. -/
theorem cutoff (s η q : ℝ) (hs : 0 ≤ s) (hη : η ≤ s/(2*(1+s)))
    (hq : s*(1-η)-η ≤ q) : s/2 ≤ q := by
  have hd : 0 < 2*(1+s) := by linarith
  have h := (le_div_iff₀ hd).mp hη
  nlinarith

#print axioms cube
#print axioms cubic
#print axioms cutoff
end Response
