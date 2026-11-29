import Mathlib.Data.Nat.Basic

namespace Millennium.G4.Buffered

/-- Neither of the two retained anchor ranges can reach the erased interval,
including when the forward offset wraps around the periodic seam. -/
theorem supportAvoidsBridge (n r cut anchor offset : Nat)
    (hn : 0 < n) (hcut : r ≤ cut) (hsite : anchor + r ≤ n)
    (hside : anchor + 2*r ≤ cut ∨ cut + r ≤ anchor) (hoff : offset < 2*r) :
    (anchor + offset) % n < cut ∨ cut + r ≤ (anchor + offset) % n := by
  by_cases nowrap : anchor + offset < n
  · rw [Nat.mod_eq_of_lt nowrap]
    omega
  · have crossed : n ≤ anchor + offset := by omega
    have below : anchor + offset - n < n := by omega
    rw [Nat.mod_eq_sub_mod crossed, Nat.mod_eq_of_lt below]
    omega

#print axioms supportAvoidsBridge
end Millennium.G4.Buffered
