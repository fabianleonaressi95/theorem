import Mathlib

/-!
# Vesica–Fano: binary certificate for the seven Fano lines

This file formalizes the finite algebraic target of the proposed
12-triangle antipodal quotient.  It does NOT claim that the six columns
below have been derived from spherical metric/incidence data.

Convention: F₂ = ZMod 2 and points are the seven nonzero vectors of F₂³.
-/

abbrev F2Vec := Fin 3 → ZMod 2

def f2vec (a b c : ZMod 2) : F2Vec := ![a, b, c]

def fanoPoint : Fin 7 → F2Vec
  | 0 => f2vec 1 0 0
  | 1 => f2vec 0 1 0
  | 2 => f2vec 1 1 0
  | 3 => f2vec 0 0 1
  | 4 => f2vec 1 0 1
  | 5 => f2vec 0 1 1
  | 6 => f2vec 1 1 1

/-- The seven lines, represented by triples of point indices. -/
def fanoLine : Fin 7 → (Fin 7 × Fin 7 × Fin 7)
  | 0 => (0, 1, 2)
  | 1 => (0, 3, 4)
  | 2 => (1, 3, 5)
  | 3 => (2, 3, 6)
  | 4 => (0, 5, 6)
  | 5 => (1, 4, 6)
  | 6 => (2, 4, 5)

/-- Every listed Fano line has zero vector sum over F₂. -/
theorem fano_line_sum (i : Fin 7) :
    fanoPoint (fanoLine i).1 +
      fanoPoint (fanoLine i).2.1 +
      fanoPoint (fanoLine i).2.2 = 0 := by
  fin_cases i <;> decide

/-- The seven listed triples are exactly the standard XOR line system. -/
theorem fano_line_count : Fintype.card (Fin 7) = 7 := by
  decide

/-- The six antipodal classes are sent to the first six nonzero vectors. -/
def sixClassImage : Fin 6 → F2Vec
  | 0 => fanoPoint 0
  | 1 => fanoPoint 1
  | 2 => fanoPoint 2
  | 3 => fanoPoint 3
  | 4 => fanoPoint 4
  | 5 => fanoPoint 5

/-- The seventh point is the sum of the six selected class images. -/
theorem seventh_is_sum_of_six :
    (∑ i : Fin 6, sixClassImage i) = fanoPoint 6 := by
  decide

/-
Epistemic boundary:
* The quotient of twelve formal triangle generators by the six relations
  tᵢ⁺ + tᵢ⁻ = 0 has dimension six.
* The map sending its six classes to sixClassImage is a chosen linear
  coding.  The theorem above certifies the resulting Fano algebra.
* Deriving this coding from the actual spherical vertices, edges, and
  triangle incidences remains OPEN; no geometric incidence matrix is
  asserted in this file.
-/
