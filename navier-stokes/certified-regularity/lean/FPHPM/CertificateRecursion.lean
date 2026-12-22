/-
The discrete recursion of the a-posteriori certificate, with integer data.

On step `n` a directed-rounding program supplies three natural numbers `(a, b, c)`:

* `a / 2^40` bounds the integral over the step of the growth rate of the weighted distance `X`,
* `b / 2^80` bounds the integral over the step of the weighted residual,
* `c / 2^80` bounds the rounding jump at the end of the step,

so that  X (n+1) ≤ (X n + b/2^80) · exp (a/2^40) + c/2^80.
`foldl_bound` shows that the integer recursion `stepE` majorizes `X`; the integer recursion is evaluated by the kernel in
`Certificates.lean`.
-/
import Mathlib.Analysis.SpecialFunctions.ExpDeriv
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.GCongr
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

namespace FPHPM.NavierStokes

/-- One step of the integer majorant, units `2^-80`. -/
def stepE (E : ℕ) (p : ℕ × ℕ × ℕ) : ℕ :=
  ((E + p.2.1) * (2 ^ 120 + p.1 * 2 ^ 80 + p.1 ^ 2 * 2 ^ 39 + p.1 ^ 3)) / 2 ^ 120 + 1 + p.2.2

theorem exp_le_cubic {x : ℝ} (h0 : 0 ≤ x) (h1 : x ≤ 1) : Real.exp x ≤ 1 + x + x ^ 2 / 2 + x ^ 3 := by
  have h := Real.exp_bound' h0 h1 (n := 3) (by norm_num)
  have h2 : (∑ m ∈ Finset.range 3, x ^ m / (m.factorial : ℝ)) = 1 + x + x ^ 2 / 2 := by
    simp [Finset.sum_range_succ, Nat.factorial]
  rw [h2] at h
  have h3 : x ^ 3 * ((3 : ℕ) + 1) / (((3 : ℕ).factorial : ℝ) * (3 : ℕ)) ≤ x ^ 3 := by
    have : 0 ≤ x ^ 3 := by positivity
    simp only [Nat.factorial]
    norm_num
    linarith
  linarith

theorem stepE_bound {E : ℕ} {p : ℕ × ℕ × ℕ} (hp : p.1 ≤ 2 ^ 40) {x y : ℝ} (hx : x ≤ (E : ℝ) / 2 ^ 80)
    (hy : y ≤ (x + (p.2.1 : ℝ) / 2 ^ 80) * Real.exp ((p.1 : ℝ) / 2 ^ 40) + (p.2.2 : ℝ) / 2 ^ 80) :
    y ≤ (stepE E p : ℝ) / 2 ^ 80 := by
  obtain ⟨a, b, c⟩ := p
  simp only at hp hy ⊢
  have ha0 : (0 : ℝ) ≤ (a : ℝ) / 2 ^ 40 := by positivity
  have ha1 : (a : ℝ) / 2 ^ 40 ≤ 1 := by
    rw [div_le_one (by positivity)]; exact_mod_cast hp
  have he := exp_le_cubic ha0 ha1
  set num : ℕ := (E + b) * (2 ^ 120 + a * 2 ^ 80 + a ^ 2 * 2 ^ 39 + a ^ 3) with hnum
  have h1 : (x + (b : ℝ) / 2 ^ 80) * Real.exp ((a : ℝ) / 2 ^ 40)
      ≤ ((E : ℝ) / 2 ^ 80 + (b : ℝ) / 2 ^ 80) *
        (1 + (a : ℝ) / 2 ^ 40 + ((a : ℝ) / 2 ^ 40) ^ 2 / 2 + ((a : ℝ) / 2 ^ 40) ^ 3) := by
    calc (x + (b : ℝ) / 2 ^ 80) * Real.exp ((a : ℝ) / 2 ^ 40)
        ≤ ((E : ℝ) / 2 ^ 80 + (b : ℝ) / 2 ^ 80) * Real.exp ((a : ℝ) / 2 ^ 40) :=
          mul_le_mul_of_nonneg_right (by linarith) (Real.exp_pos _).le
      _ ≤ _ := mul_le_mul_of_nonneg_left he (by positivity)
  have h2 : ((E : ℝ) / 2 ^ 80 + (b : ℝ) / 2 ^ 80) *
        (1 + (a : ℝ) / 2 ^ 40 + ((a : ℝ) / 2 ^ 40) ^ 2 / 2 + ((a : ℝ) / 2 ^ 40) ^ 3)
      = ((num : ℝ) / 2 ^ 120) / 2 ^ 80 := by
    rw [hnum]; push_cast; ring
  have h3 : (num : ℝ) / 2 ^ 120 ≤ ((num / 2 ^ 120 : ℕ) : ℝ) + 1 := by
    have := Nat.lt_div_mul_add (a := num) (b := 2 ^ 120) (by positivity)
    rw [div_le_iff₀ (by positivity)]
    have h' : num ≤ (num / 2 ^ 120 + 1) * 2 ^ 120 := by
      rw [add_mul, one_mul]; exact this.le
    exact_mod_cast h'
  have h4 : (stepE E (a, b, c) : ℝ) = ((num / 2 ^ 120 : ℕ) : ℝ) + 1 + c := by
    rw [stepE, ← hnum]; push_cast; ring
  rw [h4]
  have h5 : ((num : ℝ) / 2 ^ 120) / 2 ^ 80 ≤ (((num / 2 ^ 120 : ℕ) : ℝ) + 1) / 2 ^ 80 :=
    div_le_div_of_nonneg_right h3 (by positivity)
  calc y ≤ _ := hy
    _ ≤ (((num / 2 ^ 120 : ℕ) : ℝ) + 1) / 2 ^ 80 + (c : ℝ) / 2 ^ 80 := by linarith
    _ = _ := by ring

/-- The integer recursion majorizes the real one. -/
theorem foldl_bound : ∀ (tab : List (ℕ × ℕ × ℕ)) (_ : ∀ p ∈ tab, p.1 ≤ 2 ^ 40) (X : ℕ → ℝ) (E₀ : ℕ)
    (_ : X 0 ≤ (E₀ : ℝ) / 2 ^ 80)
    (_ : ∀ (n : ℕ) (h : n < tab.length), X (n + 1) ≤ (X n + ((tab[n]).2.1 : ℝ) / 2 ^ 80)
      * Real.exp (((tab[n]).1 : ℝ) / 2 ^ 40) + ((tab[n]).2.2 : ℝ) / 2 ^ 80),
    X tab.length ≤ ((tab.foldl stepE E₀ : ℕ) : ℝ) / 2 ^ 80
  | [], _, _, _, h0, _ => by simpa using h0
  | p :: tab, hs, X, E₀, h0, hstep => by
    have h1 : X 1 ≤ (stepE E₀ p : ℝ) / 2 ^ 80 :=
      stepE_bound (hs p List.mem_cons_self) h0 (hstep 0 (Nat.succ_pos _))
    have := foldl_bound tab (fun q hq => hs q (List.mem_cons_of_mem _ hq)) (fun n => X (n + 1)) (stepE E₀ p) h1
      (fun n hn => hstep (n + 1) (Nat.succ_lt_succ hn))
    simpa using this

/-- The integer majorant never decreases, so its final value bounds every intermediate value. -/
theorem le_stepE (E : ℕ) (p : ℕ × ℕ × ℕ) : E ≤ stepE E p := by
  have h1 : E * 2 ^ 120 ≤ (E + p.2.1) * (2 ^ 120 + p.1 * 2 ^ 80 + p.1 ^ 2 * 2 ^ 39 + p.1 ^ 3) :=
    Nat.mul_le_mul (Nat.le_add_right _ _) (by omega)
  have h2 : E ≤ (E + p.2.1) * (2 ^ 120 + p.1 * 2 ^ 80 + p.1 ^ 2 * 2 ^ 39 + p.1 ^ 3) / 2 ^ 120 :=
    (Nat.le_div_iff_mul_le (by positivity)).2 h1
  unfold stepE
  omega

end FPHPM.NavierStokes
