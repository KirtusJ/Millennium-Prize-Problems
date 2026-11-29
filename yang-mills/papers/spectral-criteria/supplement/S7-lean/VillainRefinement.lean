import Mathlib.Analysis.SpecialFunctions.Arsinh
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Bounds
import Mathlib.Analysis.Convex.Deriv
import Mathlib.Analysis.SpecificLimits.Normed
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! Scalar estimates used in the compact three-dimensional Villain example. -/
namespace VillainRefinement
open Real Set

/-- Chord from the origin for the inverse hyperbolic sine on the nonnegative axis. -/
theorem arsinh_chord (r b : ℝ) (hr : 0 ≤ r) (hb : 0 < b) (hrb : r ≤ b) :
    r / b * arsinh b ≤ arsinh r := by
  have conc : ConcaveOn ℝ (Ici 0) arsinh := by
    apply AntitoneOn.concaveOn_of_deriv (convex_Ici 0)
      continuous_arsinh.continuousOn differentiable_arsinh.differentiableOn
    intro x hx y _ hxy
    have hx' : 0 ≤ x := interior_subset hx
    rw [(hasDerivAt_arsinh x).deriv, (hasDerivAt_arsinh y).deriv]
    apply inv_anti₀ (Real.sqrt_pos.2 (by positivity))
    apply Real.sqrt_le_sqrt
    nlinarith [mul_nonneg (sub_nonneg.2 hxy) (show 0 ≤ y+x by linarith)]
  have hdiv : r/b ≤ 1 := (div_le_one hb).2 hrb
  have hc := conc.2 (show (0:ℝ) ∈ Ici 0 by simp) (show b ∈ Ici 0 from hb.le)
    (sub_nonneg.2 hdiv) (div_nonneg hr hb.le) (by ring : 1-r/b+r/b=1)
  simpa [smul_eq_mul, div_mul_cancel₀ r hb.ne'] using hc

/-- The sine estimate for a nonnegative signed-grid coordinate up to Nyquist. -/
theorem sine_coordinate (N p : ℝ) (hN : 0 < N) (hp : 0 ≤ p) (hhalf : p ≤ N/2) :
    2*p ≤ N * sin (π*p/N) := by
  have hangle : π*p/N ≤ π/2 := (div_le_iff₀ hN).2 (by nlinarith [mul_nonneg pi_pos.le (sub_nonneg.2 hhalf)])
  have h := Real.mul_le_sin (div_nonneg (mul_nonneg pi_pos.le hp) hN.le) hangle
  calc
    2*p = N * (2/π * (π*p/N)) := by field_simp; ring
    _ ≤ _ := mul_le_mul_of_nonneg_left h hN.le

/-- One coordinate suffices for the square-shell photon estimate. -/
theorem photon_mode (N τ p r : ℝ) (hN : 0 < N) (hτ : 0 ≤ τ)
    (hp : 0 ≤ p) (hpN : p ≤ N/2) (hr : 0 ≤ r) (hcap : r ≤ √2)
    (hcomp : sin (π*p/N) ≤ r) :
    (4*arsinh (√2)/√2)*τ*p ≤ 2*τ*N*arsinh r := by
  have hb : (0:ℝ) < √2 := by positivity
  have hi := (sine_coordinate N p hN hp hpN).trans (mul_le_mul_of_nonneg_left hcomp hN.le)
  have hcoef : 0 ≤ (2*τ)*(arsinh (√2)/√2) := by
    exact mul_nonneg (by positivity) (div_nonneg (arsinh_nonneg_iff.2 hb.le) hb.le)
  have hc := mul_le_mul_of_nonneg_left (arsinh_chord r (√2) hr hb hcap) (show 0 ≤ 2*τ*N by positivity)
  calc
    _ = (2*τ)*(arsinh (√2)/√2)*(2*p) := by ring
    _ ≤ (2*τ)*(arsinh (√2)/√2)*(N*r) := mul_le_mul_of_nonneg_left hi hcoef
    _ = 2*τ*N*(r/√2*arsinh (√2)) := by ring
    _ ≤ _ := hc

/-- The logarithm of one photon factor, with x = exp(-n*omega). -/
theorem photon_log (x : ℝ) (hx : 0 ≤ x) (h1 : x < 1) :
    log ((1+x)/(1-x)) ≤ 2*x/(1-x) := by
  have h := log_le_sub_one_of_pos (div_pos (by linarith : 0 < 1+x) (sub_pos.2 h1))
  have hne : 1-x ≠ 0 := (sub_pos.2 h1).ne'
  calc
    _ ≤ (1+x)/(1-x)-1 := h
    _ = _ := by field_simp [hne]; ring

/-- Sum of the 8k-site square shells, including the logarithm's common prefactor. -/
theorem photon_shell_series (x : ℝ) (hx : 0 ≤ x) (h1 : x < 1) :
    (16/(1-x)) * (∑' k : ℕ, (k:ℝ)*x^k) = 16*x/(1-x)^3 := by
  have hnorm : ‖x‖ < 1 := by simpa [Real.norm_eq_abs, abs_of_nonneg hx] using h1
  rw [tsum_coe_mul_geometric_of_norm_lt_one hnorm]
  rw [div_mul_div_comm]
  congr 1
  ring

/-- Difference of the sizes of two successive signed-coordinate squares, k = j+1. -/
theorem shell_count (j : ℕ) : (2*j+3)^2 = (2*j+1)^2 + 8*(j+1) := by ring

/-- Integer charge cost above the first nonzero charge, indexed from 1. -/
theorem charge_tail (k : ℕ) : 1 + 3*k ≤ (k+1)^2 := by
  cases k with
  | zero => decide
  | succ n => nlinarith [Nat.zero_le (n*n)]

/-- Monotonicity of the full monopole remainder, with the denominator retained. -/
theorem monopole_tail (c x y : ℝ) (hc : 0 < c) (hstart : 3 ≤ c*x) (hxy : x ≤ y) :
    y^3*exp (-c*y)/(1-exp (-3*c*y)) ≤ x^3*exp (-c*x)/(1-exp (-3*c*x)) := by
  have hx : 0 < x := by
    by_contra hn
    have hbad := mul_nonpos_of_nonneg_of_nonpos hc.le (le_of_not_gt hn)
    linarith
  have hd (u : ℝ) : HasDerivAt (fun v : ℝ => v^3*exp (-c*v))
      (u^2*(3-c*u)*exp (-c*u)) u := by
    convert (((hasDerivAt_id u).pow 3).mul (((hasDerivAt_id u).const_mul (-c)).exp)) using 1
    simp
    ring
  have anti : AntitoneOn (fun v : ℝ => v^3*exp (-c*v)) (Ici (3/c)) := by
    apply antitoneOn_of_hasDerivWithinAt_nonpos (convex_Ici (3/c))
      (fun u _ => (hd u).continuousAt.continuousWithinAt)
      (fun u _ => (hd u).hasDerivWithinAt)
    intro u hu
    have hcut : 3/c ≤ u := interior_subset hu
    have hcu : 3 ≤ c*u := by simpa [mul_comm] using (div_le_iff₀ hc).mp hcut
    exact mul_nonpos_of_nonpos_of_nonneg
      (mul_nonpos_of_nonneg_of_nonpos (sq_nonneg _) (by linarith)) (exp_pos _).le
  have hcut : 3/c ≤ x := (div_le_iff₀ hc).2 (by simpa [mul_comm] using hstart)
  have hnum := anti hcut (hcut.trans hxy) hxy
  have hden : 0 < 1-exp (-3*c*x) := by
    apply sub_pos.2
    rw [← Real.exp_zero]
    apply Real.exp_lt_exp.2
    nlinarith
  have hinc : 1-exp (-3*c*x) ≤ 1-exp (-3*c*y) := by
    apply sub_le_sub_left
    exact Real.exp_le_exp.2 (by nlinarith [mul_nonneg hc.le (sub_nonneg.2 hxy)])
  exact div_le_div₀ (by positivity) hnum hden hinc

#print axioms arsinh_chord
#print axioms sine_coordinate
#print axioms photon_mode
#print axioms photon_log
#print axioms photon_shell_series
#print axioms shell_count
#print axioms charge_tail
#print axioms monopole_tail
end VillainRefinement
