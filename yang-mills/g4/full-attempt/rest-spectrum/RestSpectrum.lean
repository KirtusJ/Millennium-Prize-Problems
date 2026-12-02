import Mathlib.Analysis.SpecialFunctions.Pow.Real

namespace RestSpectrum

/-- Least squares for symmetric predictions from the two endpoint slices,
evaluated on a transfer eigenfunction with eigenvalue r. -/
theorem prediction (g r : ℝ) :
    (1+r^2)*(1-4*r*g+2*(1+r^2)*g^2) =
      (1-r^2)+2*((1+r^2)*g-r)^2 := by ring

/-- Removing the common open partition normalization costs the same
squared endpoint tail in each symmetry-resolved upper bound. -/
theorem enclosure (m s r e : ℝ) (hm : 0 ≤ m) (hs : s ≤ 1)
    (ht : 1-e^2 ≤ s) (hl : m*s ≤ r) (hu : r ≤ m*s+e^2) :
    (1-e^2)*m ≤ r ∧ r ≤ m+e^2 := by
  constructor
  · nlinarith [mul_nonneg hm (sub_nonneg.mpr ht)]
  · nlinarith [mul_nonneg hm (sub_nonneg.mpr hs)]

/-- A strict energy excess in the moving ball gives a strictly positive
lower invariant-mass squared. -/
theorem moving (p E m : ℝ) (hp : 0 ≤ p) (hE : p < E)
    (h : E^2 ≤ p^2+m^2) : 0 < E^2-p^2 ∧ E^2-p^2 ≤ m^2 := by
  constructor
  · nlinarith [mul_pos (sub_pos.mpr hE) (show 0 < E+p by linarith)]
  · linarith

#print axioms prediction
#print axioms enclosure
#print axioms moving
end RestSpectrum
