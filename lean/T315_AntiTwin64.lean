import Mathlib

/-- Complement on the 64 Boolean states, using integer labels 0,...,63. -/
def antiTwin64 (v : Fin 64) : Fin 64 :=
  ⟨63 - v.val, by omega⟩

theorem antiTwin64_involutive (v : Fin 64) :
    antiTwin64 (antiTwin64 v) = v := by
  apply Fin.ext
  simp [antiTwin64]
  omega

theorem antiTwin64_has_no_fixed_points (v : Fin 64) :
    antiTwin64 v ≠ v := by
  intro h
  have hv := congrArg Fin.val h
  simp [antiTwin64] at hv
  omega

theorem antiTwin64_splits_into_lower_upper_halves (v : Fin 64) :
    v.val < 32 ∨ (antiTwin64 v).val < 32 := by
  simp [antiTwin64]
  omega
