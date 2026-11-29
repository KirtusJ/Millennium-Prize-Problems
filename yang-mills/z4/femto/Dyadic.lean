/-- Scaled dyadic telescoping: with S K = Σ_{k≤K} 2^(K-k) (2 a_k - a_{k+1}),
    S K = 2^(K+1) a_0 - a_{K+1}. Dividing by 2^(K+1) gives
    Σ_{k≤K} 2^(-k-1) (2 a_k - a_{k+1}) = a_0 - 2^(-K-1) a_{K+1}. -/
def S (a : Nat → Int) : Nat → Int
  | 0 => 2 * a 0 - a 1
  | K + 1 => 2 * S a K + (2 * a (K + 1) - a (K + 2))

theorem dyadic_telescope (a : Nat → Int) (K : Nat) :
    S a K = 2 ^ (K + 1) * a 0 - a (K + 1) := by
  induction K with
  | zero => simp [S]
  | succ K ih =>
    simp only [S, ih]
    have h : (2:Int) ^ (K + 1 + 1) = 2 * 2 ^ (K + 1) := by
      rw [Int.pow_succ, Int.mul_comm]
    have e : K + 1 + 1 = K + 2 := rfl
    rw [h, Int.mul_sub, ← Int.mul_assoc, e]
    omega

#print axioms dyadic_telescope
