import Mathlib

/-!
# The Fano plane from the binary field

This file is self-contained: it imports Mathlib only.

Points are nonzero vectors in (ZMod 2)^3. Lines are nonzero
linear functionals, identified with vectors using the standard
dot product. Since F₂ has exactly one nonzero scalar, no
projective quotient by scalar multiplication is needed.

The finite incidence axioms below are checked on the complete
seven-point/seven-line model. This file does not claim that the
general Pappus-to-Desargues implication has been proved.
-/

namespace FanoFromF2

abbrev Vector := Fin 3 → ZMod 2

/-- A projective point is a nonzero binary vector. -/
abbrev Point := {v : Vector // v ≠ 0}

/-- A projective line is a nonzero covector, represented by a vector. -/
abbrev Line := {v : Vector // v ≠ 0}

/-- The standard bilinear pairing over F₂. -/
def dot (u v : Vector) : ZMod 2 :=
  ∑ i : Fin 3, u i * v i

/-- Incidence means that the point vector lies in the kernel of the covector. -/
def Inc (p : Point) (l : Line) : Prop :=
  dot p.1 l.1 = 0

/-- A two-sorted incidence geometry. -/
structure IncidenceGeometry where
  Point : Type
  Line : Type
  Inc : Point → Line → Prop

namespace IncidenceGeometry

variable (G : IncidenceGeometry)

/-- Any two distinct points lie on some line. -/
def JoinExists : Prop :=
  ∀ A B : G.Point, A ≠ B →
    ∃ l : G.Line, G.Inc A l ∧ G.Inc B l

/-- The line through two distinct points is unique. -/
def JoinUnique : Prop :=
  ∀ A B : G.Point, A ≠ B →
    ∀ l m : G.Line,
      G.Inc A l → G.Inc B l →
      G.Inc A m → G.Inc B m → l = m

/-- Any two distinct lines meet in some point. -/
def MeetExists : Prop :=
  ∀ l m : G.Line, l ≠ m →
    ∃ P : G.Point, G.Inc P l ∧ G.Inc P m

/-- The intersection of two distinct lines is unique. -/
def MeetUnique : Prop :=
  ∀ l m : G.Line, l ≠ m →
    ∀ P Q : G.Point,
      G.Inc P l → G.Inc P m →
      G.Inc Q l → G.Inc Q m → P = Q

/-- A quadrangle exists: four points, no three on one line. -/
def Nondegenerate : Prop :=
  ∃ A B C D : G.Point,
    A ≠ B ∧ A ≠ C ∧ A ≠ D ∧
    B ≠ C ∧ B ≠ D ∧ C ≠ D ∧
    ∀ l : G.Line,
      ¬ (G.Inc A l ∧ G.Inc B l ∧ G.Inc C l) ∧
      ¬ (G.Inc A l ∧ G.Inc B l ∧ G.Inc D l) ∧
      ¬ (G.Inc A l ∧ G.Inc C l ∧ G.Inc D l) ∧
      ¬ (G.Inc B l ∧ G.Inc C l ∧ G.Inc D l)

/-- The five incidence conditions used by the existing projective foundation. -/
def ProjectivePlaneCore : Prop :=
  G.JoinExists ∧ G.JoinUnique ∧
  G.MeetExists ∧ G.MeetUnique ∧ G.Nondegenerate

/-- Explicit order-two axiom: every line contains at least three points. -/
def LineHasThreePoints : Prop :=
  ∀ l : G.Line, ∃ A B C : G.Point,
    A ≠ B ∧ A ≠ C ∧ B ≠ C ∧
    G.Inc A l ∧ G.Inc B l ∧ G.Inc C l

/-- The dual order-two axiom: every point lies on at least three lines. -/
def PointHasThreeLines : Prop :=
  ∀ A : G.Point, ∃ l m n : G.Line,
    l ≠ m ∧ l ≠ n ∧ m ≠ n ∧
    G.Inc A l ∧ G.Inc A m ∧ G.Inc A n

end IncidenceGeometry

/-- The concrete Fano incidence geometry. -/
def geometry : IncidenceGeometry where
  Point := Point
  Line := Line
  Inc := Inc

/-- The seven points of PG(2,2). -/
theorem point_card : Fintype.card Point = 7 := by
  classical
  decide

/-- The seven lines of PG(2,2). -/
theorem line_card : Fintype.card Line = 7 := by
  classical
  decide

/-- Every pair of distinct Fano points determines a line. -/
theorem join_exists : geometry.JoinExists := by
  classical
  decide

/-- That line is unique. -/
theorem join_unique : geometry.JoinUnique := by
  classical
  decide

/-- Every pair of distinct Fano lines meets. -/
theorem meet_exists : geometry.MeetExists := by
  classical
  decide

/-- Their intersection point is unique. -/
theorem meet_unique : geometry.MeetUnique := by
  classical
  decide

/-- The Fano plane contains a quadrangle with no three collinear points. -/
theorem nondegenerate : geometry.Nondegenerate := by
  classical
  decide

/-- Each Fano line contains at least three points. -/
theorem line_has_three_points : geometry.LineHasThreePoints := by
  classical
  decide

/-- Each Fano point lies on at least three lines. -/
theorem point_has_three_lines : geometry.PointHasThreeLines := by
  classical
  decide

/-- The five axioms of the existing incidence foundation hold in PG(2,2). -/
theorem fano_projective_plane_core : geometry.ProjectivePlaneCore :=
  ⟨join_exists, join_unique, meet_exists, meet_unique, nondegenerate⟩

/--
The Fano model also satisfies the explicit order-two conditions.
These are stated separately because the earlier ProjectivePlaneCore
definition did not include line cardinality as a separate field.
-/
theorem fano_order_two :
    geometry.LineHasThreePoints ∧ geometry.PointHasThreeLines :=
  ⟨line_has_three_points, point_has_three_lines⟩

/-- Complete incidence foundation for the finite projective plane of order two. -/
theorem fano_projective_plane :
    geometry.ProjectivePlaneCore ∧
      geometry.LineHasThreePoints ∧
      geometry.PointHasThreeLines :=
  ⟨fano_projective_plane_core, line_has_three_points, point_has_three_lines⟩

end FanoFromF2
