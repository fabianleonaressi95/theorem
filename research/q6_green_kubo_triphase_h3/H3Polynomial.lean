import Mathlib

namespace H3Polynomial

/-- The rational polynomial used in the H3 operator construction. -/
def f (x : ℚ) : ℚ :=
  (x ^ 2 + 2 * x + 120) / 240

theorem polynomial_expansion (x : ℚ) :
    f x = 1 / 2 + x / 120 + x ^ 2 / 240 := by
  unfold f
  ring

/-- Exact arithmetic certificate for the proposed H3 trace. -/
theorem h3_trace_certificate :
    (1440 + 2 * 360 + 120 * 120 : ℚ) / 240 = 69 := by
  norm_num

/-- The trace conclusion follows from the two stated moment identities. -/
theorem h3_trace_from_moments
    (trL trL2 : ℚ)
    (h1 : trL = 360)
    (h2 : trL2 = 1440) :
    (trL2 + 2 * trL + 120 * 120) / 240 = 69 := by
  rw [h1, h2]
  norm_num

end H3Polynomial
