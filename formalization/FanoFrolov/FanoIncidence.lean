import Mathlib

/-!
# Fano incidence core

A standalone finite encoding of PG(2,2). Points are numbered 0,...,6.
The seven triples are the lines of the Fano plane, with the convention
that the labels correspond to the seven nonzero vectors of F_2^3.
-/

abbrev FanoPoint := Fin 7
abbrev FanoLine := Fin 3 → FanoPoint

def fanoLines : Finset FanoLine :=
  {![0, 1, 2],
   ![0, 3, 4],
   ![0, 5, 6],
   ![1, 3, 5],
   ![1, 4, 6],
   ![2, 3, 6],
   ![2, 4, 5]}

def linePoints (L : FanoLine) : Finset FanoPoint :=
  Finset.univ.image L

def pointLineCount (p : FanoPoint) : Nat :=
  (fanoLines.filter fun L => p ∈ linePoints L).card

def pairLineCount (p q : FanoPoint) : Nat :=
  (fanoLines.filter fun L =>
    p ∈ linePoints L ∧ q ∈ linePoints L).card

theorem fano_line_count : fanoLines.card = 7 := by
  native_decide

theorem each_line_has_three_points :
    ∀ L ∈ fanoLines, (linePoints L).card = 3 := by
  native_decide

theorem each_point_lies_on_three_lines :
    ∀ p : FanoPoint, pointLineCount p = 3 := by
  native_decide

theorem each_distinct_pair_lies_on_one_line :
    ∀ p q : FanoPoint, p ≠ q → pairLineCount p q = 1 := by
  native_decide

theorem total_point_line_incidences :
    (∑ p : FanoPoint, pointLineCount p) = 21 := by
  native_decide
