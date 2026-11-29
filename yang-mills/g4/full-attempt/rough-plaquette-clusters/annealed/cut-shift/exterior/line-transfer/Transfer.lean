import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

namespace LineTransfer

/-- The absorbed kinetic coupling leaves a high-sector gap. -/
theorem absorb (q g x e : ℝ) (h : e ≤ g/4+x) (gap : g ≤ q) :
    q-e ≥ q/4+g/2-x := by linarith

/-- Additive errors in the two group squares and the original cross term. -/
theorem response_split (a b c d e f : ℝ) :
    (a+b+c)-(d+e+f) = (a-d)+(b-e)+(c-f) := by ring

/-- Two ground weights plus excited weight force inverse purity above two. -/
theorem two_wells (z s : ℝ) (hz : 2 < z) (hp : 0 < s) (hs : s ≤ z) :
    2 < z^2/s := by
  apply (lt_div_iff₀ hp).2
  nlinarith [mul_pos (show 0 < z-2 by linarith) (show 0 < z by linarith)]

#print axioms absorb
#print axioms response_split
#print axioms two_wells
end LineTransfer
