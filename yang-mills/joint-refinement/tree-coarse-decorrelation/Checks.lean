import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace Millennium.G4.Tree

/-- Two orthogonal components after a positive transfer is factored as B*B. -/
theorem twoComponentBound (a b x y : ℝ) :
    (a*x + b*y)^2 ≤ (a^2 + b^2)*(x^2 + y^2) := by
  nlinarith [sq_nonneg (a*y - b*x)]

/-- A row with 18 influences of this size rules out strict contraction. -/
theorem rowObstruction (weight m : ℝ)
    (scale : weight ≤ 51/10) (moment : 36/100 ≤ m)
    (coordinate : 0 < weight) : weight < 18*m := by
  linarith

#print axioms twoComponentBound
#print axioms rowObstruction
end Millennium.G4.Tree
