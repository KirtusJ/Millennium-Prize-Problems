import Mathlib.Analysis.SpecialFunctions.Pow.Real

namespace MatchedModes

/-- Comparing a middle reading with its two adjacent readings on an event. -/
theorem reflectedEnds (x v y : ℝ) :
    v^2 ≤ 2*x*y + ((x-v)^2 + (y-v)^2) := by
  nlinarith [sq_nonneg (x+y-v)]

/-- Weight of exactly one failure in a finite list of independent trials. -/
def singleFailure : List ℝ → ℝ
  | [] => 0
  | x :: xs => (1-x)*xs.prod + x*singleFailure xs

/-- Uniform in the number of tensor factors, even at arbitrarily soft occupation. -/
theorem productBudget (xs : List ℝ) (h : ∀ x ∈ xs, 0 ≤ x ∧ x ≤ 1) :
    0 ≤ xs.prod ∧ 0 ≤ singleFailure xs ∧ xs.prod + singleFailure xs ≤ 1 := by
  induction xs with
  | nil => simp [singleFailure]
  | cons x xs ih =>
    have hx := h x (List.mem_cons_self)
    obtain ⟨hp, hs, hb⟩ := ih (fun u hu => h u (List.mem_cons_of_mem _ hu))
    simp only [List.prod_cons, singleFailure]
    refine ⟨mul_nonneg hx.1 hp, add_nonneg (mul_nonneg (sub_nonneg.mpr hx.2) hp)
      (mul_nonneg hx.1 hs), ?_⟩
    nlinarith [mul_nonneg (sub_nonneg.mpr hx.2) hs]

/-- Relative Rayleigh loss after deleting a projection with a Dirichlet-form bound. -/
theorem relativeCompression (d q e b : ℝ) (hq : 0 ≤ q) (hqhalf : q ≤ 1/2)
    (hd : 0 ≤ d) (hqd : q ≤ 2*b*d)
    (he : e ≤ d + (1-d)*q/(1-q)) : e ≤ (1+4*b)*d := by
  have den : 0 < 1-q := by linarith
  have hratio : (1-d)*q/(1-q) ≤ 2*q := by
    apply (div_le_iff₀ den).2
    nlinarith [mul_nonneg hd hq, mul_nonneg hq (show 0 ≤ 1-2*q by linarith)]
  linarith

#print axioms relativeCompression
#print axioms reflectedEnds
#print axioms productBudget
end MatchedModes
