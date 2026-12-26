import Mathlib

/-!
# Radial–direction decomposition

A small, standalone Lean formalization of the exact algebraic core of the
discrete–continuous bridge: every nonzero vector in a real normed space is
its positive norm times a unit direction.

This file deliberately does not formalize transitivity of SO(3), nor claim
that arbitrary finite incidence structures embed faithfully in the sphere.
-/

noncomputable def radialDirection
    {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]
    (v : E) : E :=
  (‖v‖⁻¹ : ℝ) • v

theorem radialDirection_has_unit_norm
    {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]
    (v : E) (hv : v ≠ 0) :
    ‖radialDirection v‖ = 1 := by
  have hnorm : ‖v‖ ≠ 0 := (norm_ne_zero_iff).2 hv
  rw [radialDirection, norm_smul, Real.norm_eq_abs]
  rw [abs_of_pos (inv_pos.mpr (norm_pos_iff.mpr hv))]
  exact inv_mul_cancel₀ hnorm

theorem radialDirection_reconstructs
    {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]
    (v : E) (hv : v ≠ 0) :
    ‖v‖ • radialDirection v = v := by
  have hnorm : ‖v‖ ≠ 0 := (norm_ne_zero_iff).2 hv
  rw [radialDirection, smul_smul]
  rw [mul_inv_cancel₀ hnorm, one_smul]

theorem nonzero_vector_radial_decomposition
    {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]
    (v : E) (hv : v ≠ 0) :
    v = ‖v‖ • radialDirection v := by
  exact (radialDirection_reconstructs v hv).symm

theorem radial_factor_is_positive
    {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]
    (v : E) (hv : v ≠ 0) :
    0 < ‖v‖ :=
  norm_pos_iff.mpr hv
