import Mathlib.Topology.MetricSpace.Isometry
import Mathlib.Logic.Function.Iterate
import Mathlib.Tactic.Linarith

namespace Millennium.G4.Tube

/-- A group translation repeated m times costs at most m single displacements. -/
theorem iterateMotion {E : Type*} [PseudoMetricSpace E] (f : E → E)
    (hf : Isometry f) (v : E) (m : ℕ) :
    dist (f^[m] v) v ≤ (m : ℝ) * dist (f v) v := by
  induction m with
  | zero => simp
  | succ m ih =>
    rw [Function.iterate_succ_apply', Nat.cast_succ]
    calc
      dist (f (f^[m] v)) v ≤ dist (f (f^[m] v)) (f v) + dist (f v) v :=
        dist_triangle _ _ _
      _ = dist (f^[m] v) v + dist (f v) v := by rw [hf.dist_eq]
      _ ≤ ((m : ℝ) + 1) * dist (f v) v := by linarith

#print axioms iterateMotion
end Millennium.G4.Tube
