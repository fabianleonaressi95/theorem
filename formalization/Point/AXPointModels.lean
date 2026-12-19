import Mathlib

/-!
# Models for AX-POINT-001

This file is a semantic companion to `formalization/Point/AXPoint.lean`.
It introduces no new geometric axiom and does not replace the adopted
universe-plus-predicate formulation.

The structure below packages an arbitrary interpretation of the
one-predicate language together with the sole requirement that at least
one point exists. Concrete interpretations show that the existence
requirement is compatible with both one point and multiple points.
-/

namespace PointAxiomModels

/-- An interpretation of the language with one primitive point predicate,
    satisfying only the existence axiom. -/
structure PointTheory where
  Carrier : Type
  isPoint : Carrier → Prop
  point_exists : ∃ x : Carrier, isPoint x

/-- Every point of the theory is equal to every other point. -/
def HasUniquePoint (T : PointTheory) : Prop :=
  ∀ x y : T.Carrier, T.isPoint x → T.isPoint y → x = y

/-- There are two distinct points in the theory. -/
def HasTwoDistinctPoints (T : PointTheory) : Prop :=
  ∃ x y : T.Carrier, T.isPoint x ∧ T.isPoint y ∧ x ≠ y

/-- A model in which the unique object is a point. -/
def singletonModel : PointTheory where
  Carrier := PUnit
  isPoint := fun _ => True
  point_exists := ⟨PUnit.unit, True.intro⟩

/-- In the singleton model, uniqueness holds. -/
theorem singletonModel_unique : HasUniquePoint singletonModel := by
  intro x y hx hy
  cases x
  cases y
  rfl

/-- The singleton model has no two distinct points. -/
theorem singletonModel_not_two_distinct :
    ¬ HasTwoDistinctPoints singletonModel := by
  intro h
  obtain ⟨x, y, hx, hy, hxy⟩ := h
  cases x
  cases y
  exact hxy rfl

/-- Three distinct objects, all interpreted as points. -/
inductive ThreeObjects
  | a | b | c
deriving DecidableEq, Repr

/-- A model of the same existence-only theory with three points. -/
def threePointModel : PointTheory where
  Carrier := ThreeObjects
  isPoint := fun _ => True
  point_exists := ⟨ThreeObjects.a, True.intro⟩

/-- The three-point model satisfies the point-existence requirement. -/
theorem threePointModel_has_points :
    threePointModel.isPoint ThreeObjects.a ∧
    threePointModel.isPoint ThreeObjects.b ∧
    threePointModel.isPoint ThreeObjects.c :=
  ⟨True.intro, True.intro, True.intro⟩

/-- The three-point model has two distinct points. -/
theorem threePointModel_has_two_distinct :
    HasTwoDistinctPoints threePointModel :=
  ⟨ThreeObjects.a, ThreeObjects.b, True.intro, True.intro, by decide⟩

/-- Uniqueness fails in a model satisfying the existence-only theory. -/
theorem threePointModel_not_unique : ¬ HasUniquePoint threePointModel := by
  intro h
  have hab : ThreeObjects.a = ThreeObjects.b :=
    h ThreeObjects.a ThreeObjects.b True.intro True.intro
  exact ThreeObjects.noConfusion hab

/-- Explicit witnesses that the three-point model has distinct points. -/
theorem threePointModel_distinct :
    ThreeObjects.a ≠ ThreeObjects.b ∧
    ThreeObjects.a ≠ ThreeObjects.c ∧
    ThreeObjects.b ≠ ThreeObjects.c := by
  exact ⟨by decide, by decide, by decide⟩

/-!
## Semantic conclusion

Both concrete models satisfy the same existence-only specification.
The singleton model has exactly one point; the three-object model has
three. Consequently, AX-POINT-001 alone forces neither uniqueness nor
the existence of two distinct points.

This is a countermodel result, not a derivation of a second point in
the adopted foundational theory. The existence of two distinct points
remains an additional assumption if it is desired later.
-/

end PointAxiomModels


/-!
## No-go result for a field on the primitive carrier

The singleton interpretation is also a countermodel to the claim that
AX-POINT-001 forces the primitive carrier itself to be a field.
This does not rule out constructing a *new* coordinate carrier after
adding suitable geometric structure. It rules out obtaining a field
structure on the original carrier from point-existence alone.
-/

/-- The singleton type cannot carry a field structure. -/
theorem noFieldStructureOnSingleton :
    ¬ Nonempty (Field PUnit) := by
  rintro ⟨inst⟩
  letI : Field PUnit := inst
  have h01 : (0 : PUnit) = 1 := Subsingleton.elim _ _
  exact zero_ne_one h01

/-- The singleton point model's carrier cannot be made into a field. -/
theorem singletonCarrier_not_field :
    ¬ Nonempty (Field singletonModel.Carrier) := by
  exact noFieldStructureOnSingleton

/-!
The theorem above is deliberately narrow: it concerns a field structure
on the same carrier as the points. A field used to coordinatize a line
would generally be a separate type, and its construction requires
additional incidence, order, and algebraic structure not present in
AX-POINT-001.
-/
