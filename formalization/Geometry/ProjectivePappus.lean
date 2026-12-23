/-!
# AX-PROJECTIVE-PAPPUS-001
Projective incidence planes and the Pappus property.

This module records the synthetic incidence hypotheses needed before
attempting a coordinatization theorem. It does not construct a field.
-/

universe u

namespace ProjectiveIncidence

/-- A projective plane in two-sorted incidence form. -/
structure Plane where
  Point : Type u
  Line : Type u
  Inc : Point → Line → Prop

  /-- Any two distinct points lie on exactly one common line. -/
  join_exists :
    ∀ a b : Point, a ≠ b →
      ∃ l : Line, Inc a l ∧ Inc b l

  join_unique :
    ∀ a b : Point, a ≠ b →
      ∀ l m : Line,
        (Inc a l ∧ Inc b l) →
        (Inc a m ∧ Inc b m) →
        l = m

  /-- Any two distinct lines meet in exactly one point. -/
  meet_exists :
    ∀ l m : Line, l ≠ m →
      ∃ p : Point, Inc p l ∧ Inc p m

  meet_unique :
    ∀ l m : Line, l ≠ m →
      ∀ p q : Point,
        (Inc p l ∧ Inc p m) →
        (Inc q l ∧ Inc q m) →
        p = q

  /-- Non-degeneracy: a quadrangle exists (four points, no three collinear). -/
  quadrangle_exists :
    ∃ a b c d : Point,
      a ≠ b ∧ a ≠ c ∧ a ≠ d ∧
      b ≠ c ∧ b ≠ d ∧ c ≠ d ∧
      (∀ l : Line, ¬ (Inc a l ∧ Inc b l ∧ Inc c l)) ∧
      (∀ l : Line, ¬ (Inc a l ∧ Inc b l ∧ Inc d l)) ∧
      (∀ l : Line, ¬ (Inc a l ∧ Inc c l ∧ Inc d l)) ∧
      (∀ l : Line, ¬ (Inc b l ∧ Inc c l ∧ Inc d l))

/-- Three points are collinear if they lie on a common line. -/
def Collinear (P : Plane) (a b c : P.Point) : Prop :=
  ∃ l : P.Line, P.Inc a l ∧ P.Inc b l ∧ P.Inc c l

/--
Pappus property in a projective plane.

Take two distinct lines, three pairwise distinct points on each, with
all six points distinct. Form the three cross-intersections:
  x = (a b') ∩ (a' b),
  y = (a c') ∩ (a' c),
  z = (b c') ∩ (b' c).
The property states that x, y, z are collinear.

The six joining lines and three intersection points are quantified
explicitly, so no choice of coordinates or field is hidden.
-/
def HasPappusProperty (P : Plane) : Prop :=
  ∀ (l m : P.Line), l ≠ m →
  ∀ (a b c a' b' c' : P.Point),
    a ≠ b ∧ a ≠ c ∧ b ≠ c ∧
    a' ≠ b' ∧ a' ≠ c' ∧ b' ≠ c' ∧
    a ≠ a' ∧ a ≠ b' ∧ a ≠ c' ∧
    b ≠ a' ∧ b ≠ b' ∧ b ≠ c' ∧
    c ≠ a' ∧ c ≠ b' ∧ c ≠ c' ∧
    P.Inc a l ∧ P.Inc b l ∧ P.Inc c l ∧
    P.Inc a' m ∧ P.Inc b' m ∧ P.Inc c' m →
    ∀ (ab' a'b ac' a'c bc' b'c : P.Line),
      (P.Inc a ab' ∧ P.Inc b' ab') →
      (P.Inc a' a'b ∧ P.Inc b a'b) →
      (P.Inc a ac' ∧ P.Inc c' ac') →
      (P.Inc a' a'c ∧ P.Inc c a'c) →
      (P.Inc b bc' ∧ P.Inc c' bc') →
      (P.Inc b' b'c ∧ P.Inc c b'c) →
      ∀ (x y z : P.Point),
        (P.Inc x ab' ∧ P.Inc x a'b) →
        (P.Inc y ac' ∧ P.Inc y a'c) →
        (P.Inc z bc' ∧ P.Inc z b'c) →
        Collinear P x y z

/-- A projective plane equipped with Pappus' incidence property. -/
structure PappianPlane extends Plane where
  pappus : HasPappusProperty toPlane

/-- The Pappus axiom is available as a theorem from a Pappian plane. -/
theorem pappus_collinearity (P : PappianPlane) :
    HasPappusProperty P.toPlane :=
  P.pappus

end ProjectiveIncidence

/-!
## Coordinatization boundary

The classical coordinatization theorem says that a Pappian projective
plane is coordinatizable by a commutative field, under the standard
projective-plane axioms. This file formalizes the incidence property
but does NOT yet formalize the construction of that field or the
isomorphism with a projective plane over the field.

An ordered field requires additional order structure and is not
a consequence of Pappus alone.
-/

namespace ProjectiveIncidence

/--
A chosen projective coordinate axis.

The point `infinity` is excluded from the scalar carrier.
The distinct points `zero` and `one` are the proposed additive
and multiplicative unit coordinates. No algebraic operations are
introduced by this definition.
-/
structure CoordinateAxis (P : Plane) where
  line : P.Line
  infinity : P.Point
  zero : P.Point
  one : P.Point
  infinity_on_line : P.Inc infinity line
  zero_on_line : P.Inc zero line
  one_on_line : P.Inc one line
  infinity_ne_zero : infinity ≠ zero
  infinity_ne_one : infinity ≠ one
  zero_ne_one : zero ≠ one

/--
The candidate scalar carrier associated with a chosen projective axis:
all points on the axis except its distinguished point at infinity.
This is only a set of geometric points; addition and multiplication
must still be constructed from incidence.
-/
def ScalarCarrier {P : Plane} (A : CoordinateAxis P) :=
  {x : P.Point // P.Inc x A.line ∧ x ≠ A.infinity}

/-- The chosen zero point belongs to the scalar carrier. -/
def scalarZero {P : Plane} (A : CoordinateAxis P) :
    ScalarCarrier A :=
  ⟨A.zero, ⟨A.zero_on_line, A.infinity_ne_zero.symm⟩⟩

/-- The chosen unit point belongs to the scalar carrier. -/
def scalarOne {P : Plane} (A : CoordinateAxis P) :
    ScalarCarrier A :=
  ⟨A.one, ⟨A.one_on_line, A.infinity_ne_one.symm⟩⟩

/-- The zero and one coordinate points are distinct. -/
theorem scalarZero_ne_scalarOne {P : Plane} (A : CoordinateAxis P) :
    scalarZero A ≠ scalarOne A := by
  intro h
  have hpoint : A.zero = A.one := congrArg Subtype.val h
  exact A.zero_ne_one hpoint

end ProjectiveIncidence

/-!
## Next coordinatization obligations

The scalar carrier above is constructed solely from the incidence plane
and a chosen projective axis. It is not yet a field.

The next geometric constructions must define:
1. addition on ScalarCarrier using a fixed projective frame and joins/
   intersections;
2. multiplication using the same frame;
3. proofs of additive and multiplicative identities and inverses;
4. distributivity and associativity;
5. commutativity of multiplication, where Pappus is essential.

Only after these constructions and proofs may a Lean `Field` instance
be built. No algebraic operation or field law is assumed in this file.
-/