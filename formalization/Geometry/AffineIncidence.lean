/-!
# AX-AFFINE-INCIDENCE-001 — Two-sorted affine incidence geometry

Points and lines are separate types. Incidence is primitive.
No coordinates, field, order, metric, or distance are assumed.

The axioms are the standard synthetic affine-plane pattern:
non-degeneracy, unique joining lines, line extensionality, and
the Euclidean parallel axiom.
-/

universe u

namespace AffineIncidence

/-- A two-sorted affine incidence structure. -/
structure Geometry where
  PointType : Type u
  LineType : Type u
  Inc : PointType → LineType → Prop

  /-- Three pairwise distinct points not all incident with one line. -/
  nondegenerate :
    ∃ p q r : PointType,
      p ≠ q ∧ q ≠ r ∧ p ≠ r ∧
      ∀ l : LineType, ¬ (Inc p l ∧ Inc q l ∧ Inc r l)

  /-- Every two distinct points are incident with at least one line. -/
  join_exists :
    ∀ p q : PointType, p ≠ q →
      ∃ l : LineType, Inc p l ∧ Inc q l

  /-- The line through two distinct points is unique. -/
  join_unique :
    ∀ p q : PointType, p ≠ q →
      ∀ l m : LineType,
        (Inc p l ∧ Inc q l) →
        (Inc p m ∧ Inc q m) →
        l = m

  /-- Lines are extensional: their incident point sets determine them. -/
  line_extensionality :
    ∀ l m : LineType,
      (∀ p : PointType, Inc p l ↔ Inc p m) →
      l = m

  /--
  Euclidean parallel axiom:
  for a line and a point not on it, there exists a line through the point
  having no point in common with the original line.
  -/
  parallel_exists :
    ∀ l : LineType, ∀ p : PointType, ¬ Inc p l →
      ∃ m : LineType,
        Inc p m ∧
        ∀ x : PointType, ¬ (Inc x l ∧ Inc x m)

  /-- The parallel through an external point is unique. -/
  parallel_unique :
    ∀ l : LineType, ∀ p : PointType, ¬ Inc p l →
      ∀ m n : LineType,
        (Inc p m ∧ ∀ x : PointType, ¬ (Inc x l ∧ Inc x m)) →
        (Inc p n ∧ ∀ x : PointType, ¬ (Inc x l ∧ Inc x n)) →
        m = n

/-- The axioms imply that at least three distinct points exist. -/
theorem exists_three_distinct_points (G : Geometry) :
    ∃ p q r : Geometry.PointType G,
      p ≠ q ∧ q ≠ r ∧ p ≠ r := by
  obtain ⟨p, q, r, hpq, hqr, hpr, _⟩ :=
    Geometry.nondegenerate G
  exact ⟨p, q, r, hpq, hqr, hpr⟩

/-- In particular, at least two distinct points exist. -/
theorem exists_two_distinct_points (G : Geometry) :
    ∃ p q : Geometry.PointType G, p ≠ q := by
  obtain ⟨p, q, r, hpq, hqr, hpr⟩ :=
    exists_three_distinct_points G
  exact ⟨p, q, hpq⟩

/-- Two distinct points determine a line. -/
theorem line_through_two_points (G : Geometry)
    (p q : Geometry.PointType G) (hpq : p ≠ q) :
    ∃ l : Geometry.LineType G,
      Geometry.Inc G p l ∧ Geometry.Inc G q l :=
  Geometry.join_exists G p q hpq

/-- Two lines through the same two distinct points are equal. -/
theorem unique_line_through_two_points (G : Geometry)
    (p q : Geometry.PointType G) (hpq : p ≠ q)
    (l m : Geometry.LineType G)
    (hl : Geometry.Inc G p l ∧ Geometry.Inc G q l)
    (hm : Geometry.Inc G p m ∧ Geometry.Inc G q m) :
    l = m :=
  Geometry.join_unique G p q hpq l m hl hm

/-- A parallel line exists through every point external to a given line. -/
theorem parallel_through_external_point (G : Geometry)
    (l : Geometry.LineType G) (p : Geometry.PointType G)
    (hpl : ¬ Geometry.Inc G p l) :
    ∃ m : Geometry.LineType G,
      Geometry.Inc G p m ∧
      ∀ x : Geometry.PointType G,
        ¬ (Geometry.Inc G x l ∧ Geometry.Inc G x m) :=
  Geometry.parallel_exists G l p hpl

/-- The parallel line through an external point is unique. -/
theorem unique_parallel_through_external_point (G : Geometry)
    (l : Geometry.LineType G) (p : Geometry.PointType G)
    (hpl : ¬ Geometry.Inc G p l)
    (m n : Geometry.LineType G)
    (hm : Geometry.Inc G p m ∧
      ∀ x : Geometry.PointType G,
        ¬ (Geometry.Inc G x l ∧ Geometry.Inc G x m))
    (hn : Geometry.Inc G p n ∧
      ∀ x : Geometry.PointType G,
        ¬ (Geometry.Inc G x l ∧ Geometry.Inc G x n)) :
    m = n :=
  Geometry.parallel_unique G l p hpl m n hm hn

end AffineIncidence

/-!
## Mathematical status

This file axiomatizes a two-sorted Euclidean affine incidence plane.
It does not derive these axioms from AX-POINT-001.

The affine incidence axioms alone do not provide coordinates.
A separate coordinatization development is required. In the standard
theory, Desargues' theorem yields coordinatization by a division ring
for the associated projective plane; Pappus' theorem forces that
division ring to be commutative. An order on the resulting field
requires additional hypotheses and is not asserted here.

No field, ordered field, or infinitude theorem is postulated here.
-/