import Mathlib.Analysis.SpecialFunctions.Pow.Real

namespace Slab

/-- Poincaré for the two-colour chain implies the physical eigenvalue bound. -/
theorem bridge (r c : ℝ) (h : (1-2*c)*(1+r^2) ≤ (1-r)^2) :
    r ≤ c*(1+r^2) := by
  nlinarith

/-- The exceptional-boundary loss is charged to both orders of the form. -/
theorem wall (x y a b c d : ℝ) (h : a*x-b*x-c*y ≤ d*y) (hp : 0 < c+d) :
    ((a-b)/(c+d))*x ≤ y := by
  rw [div_mul_eq_mul_div, div_le_iff₀ hp]
  linarith only [show (a-b)*x = a*x-b*x by ring,
                 show y*(c+d) = c*y+d*y by ring, h]

/-- Probability-weighted oscillator threshold in the sharp bridge case. -/
theorem oscillator (r : ℝ) (h : r < 1) : 2*r < 1+r^2 := by
  nlinarith [sq_pos_of_pos (sub_pos.mpr h)]

#print axioms bridge
#print axioms wall
#print axioms oscillator
end Slab
