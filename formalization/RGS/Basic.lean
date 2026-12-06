import Mathlib

/-!
# RGS basic formalization seed

This file intentionally starts with a small, explicit definition so that the
formalization workflow can be exercised before importing larger research claims.
The polynomial itself is a definition; the theorems below are proved by Lean.
-/

/-- The quadratic polynomial used in the RGS expression discussed in the
research notes. No physical interpretation is asserted by this definition. -/
def rgsPolynomial (x : ℝ) : ℝ :=
  (1 : ℝ) / 2 + x / 120 + x ^ 2 / 240

/-- The value of the RGS polynomial at the origin. -/
theorem rgsPolynomial_zero : rgsPolynomial 0 = (1 : ℝ) / 2 := by
  norm_num [rgsPolynomial]

/-- The polynomial is strictly positive on the nonnegative half-line. -/
theorem rgsPolynomial_pos_of_nonneg {x : ℝ} (hx : 0 ≤ x) :
    0 < rgsPolynomial x := by
  unfold rgsPolynomial
  positivity
