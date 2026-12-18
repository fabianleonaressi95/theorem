/-!
# AX-AFFINE-INCIDENCE-001 — Axiomatized affine incidence geometry

This module introduces an explicit geometric extension of AX-POINT-001.
It does NOT claim that affine incidence follows from the one-point axiom.

The universe contains objects; predicates distinguish points and lines.
Incidence is primitive. The axioms specify non-degeneracy, unique joining
lines, and the affine parallel postulate.

No coordinates, scalar field, distance, metric, or order are assumed.
The coordinatization problem is deliberately left open.
-/

universe u

namespace AffineIncidence

/--
An affine-incidence geometry over a general object universe.
Points and lines are predicates on objects, preserving the distinction
between the universe and its geometric sub-classes.
-/
structure Geometry where
  Object : Type u
  IsPoint : Object → Prop
  IsLine : Object → Prop
  Inc : Object → Object → Prop
  point_exists : ∃ p, IsPoint p
  /-- Three non-collinear, pairwise distinct points exist. -/
  nondegenerate :
    ∃ p q r,
      IsPoint p ∧ IsPoint q ∧ IsPoint r ∧
      p ≠ q ∧ q ≠ r ∧ p ≠ r ∧
      ∀ l, IsLine l →
        ¬ (Inc p l ∧ Inc q l ∧ Inc r l)
  /-- Any two distinct points lie on exactly one line. -/
  unique_joining_line :
    ∀ p q, IsPoint p → IsPoint q → p ≠ q →
      ∃! l, IsLine l ∧ Inc p l ∧ Inc q l
  /-- Parallel means that two lines have no common incident point. -/
  /-- Through an external point there is exactly one parallel line. -/
  parallel_postulate :
    ∀ l p, IsLine l → IsPoint p → ¬ Inc p l →
      ∃! m, IsLine m ∧ Inc p m ∧
        ∀ x, IsPoint x → ¬ (Inc x l ∧ Inc x m)

/-- The affine-incidence axioms imply the existence of two distinct points. -/
theorem exists_two_distinct_points (G : Geometry) :
    ∃ p q : G.Object,
      G.IsPoint p ∧ G.IsPoint q ∧ p ≠ q := by
  obtain ⟨p, q, r, hp, hq, hr, hpq, hqr, hpr, _⟩ := G.nondegenerate
  exact ⟨p, q, hp, hq, hpq⟩

/-- Two distinct points determine a line. -/
theorem line_through_two_points (G : Geometry)
    (p q : G.Object) (hp : G.IsPoint p) (hq : G.IsPoint q)
    (hpq : p ≠ q) :
    ∃ l : G.Object, G.IsLine l ∧ G.Inc p l ∧ G.Inc q l := by
  obtain ⟨l, hl, hline⟩ := G.unique_joining_line p q hp hq hpq
  exact ⟨l, hline⟩

/-- The non-degeneracy axiom supplies at least one point. -/
theorem point_exists (G : Geometry) : ∃ p, G.IsPoint p :=
  G.point_exists

/--
The structure is an extension of the point-existence theory, not a
consequence of it: its additional fields are explicit geometric axioms.
-/
def ExtendsPointExistence (G : Geometry) : Prop :=
  ∃ p, G.IsPoint p

theorem geometry_extends_point_existence (G : Geometry) :
    ExtendsPointExistence G :=
  G.point_exists

end AffineIncidence

/-!
## Coordinatization status

The axioms above define affine incidence geometry, but do not by
themselves provide a field in this file. A coordinatization theorem
requires an additional Desargues/Pappus-type condition (with the
precise hypotheses and construction to be formalized separately):
Desarguesian projective planes coordinatize over division rings;
the Pappus condition is what yields a commutative field.

Therefore the following remain OPEN here:

* construction of a coordinate ring/field from incidence;
* proof that the required Desargues/Pappus condition holds;
* construction of an ordered field (which needs further order axioms);
* consistency/model construction for this axiom package independent
  of an already-given field.

No field existence is asserted or hidden in this module.
-/
