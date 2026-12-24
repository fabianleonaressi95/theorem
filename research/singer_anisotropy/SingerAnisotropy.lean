import Mathlib

noncomputable section

namespace SingerAnisotropy

open Polynomial

abbrev K := ZMod 2
abbrev P := Polynomial K

def incidencePolynomial : P :=
  X ^ 3 + X + 1

def complementaryPolynomial : P :=
  X ^ 3 + X ^ 2 + 1

def linearFactor : P :=
  X + 1

def singerPolynomial : P :=
  X ^ 7 + 1

theorem two_eq_zero_K : (2 : K) = 0 := by
  decide

theorem two_eq_zero_P : (2 : P) = 0 := by
  change C (2 : K) = 0
  rw [two_eq_zero_K]
  simp

theorem four_eq_zero_P : (4 : P) = 0 := by
  calc
    (4 : P) = (2 : P) + 2 := by norm_num
    _ = 0 := by rw [two_eq_zero_P]; simp

theorem singer_factorization :
    singerPolynomial =
      linearFactor * incidencePolynomial *
        complementaryPolynomial := by
  simp only [singerPolynomial, linearFactor,
    incidencePolynomial, complementaryPolynomial]
  ring_nf
  rw [two_eq_zero_P, four_eq_zero_P]
  simp

/-- The complementary Singer cubic has no root over F₂. -/
theorem complementaryPolynomial_no_roots :
    ∀ x : K, eval x complementaryPolynomial ≠ 0 := by
  intro x
  fin_cases x <;> norm_num [complementaryPolynomial]

/-- The incidence Singer cubic has no root over F₂. -/
theorem incidencePolynomial_no_roots :
    ∀ x : K, eval x incidencePolynomial ≠ 0 := by
  intro x
  fin_cases x <;> norm_num [incidencePolynomial]

end SingerAnisotropy
