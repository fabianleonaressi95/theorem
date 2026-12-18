/-!
# Models for AX-POINT-001

This file is a semantic companion to `formalization/Point/AXPoint.lean`.
It introduces no new geometric axiom and does not replace the adopted
universe-plus-predicate formulation.

The structure below packages an arbitrary interpretation of the
one-predicate language together with the sole requirement that at least
one point exists. Two concrete interpretations show that the
existence requirement is compatible both with uniqueness and with
non-uniqueness. Thus uniqueness is not forced by AX-POINT-001.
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

Both `singletonModel` and `threePointModel` satisfy the same
existence-only specification. The first has a unique point; the second
does not. Consequently, the existence axiom alone cannot entail
uniqueness in ordinary model semantics.

This is a countermodel result, not a derivation of a second point in
the adopted foundational theory. The existence of two distinct points
remains an additional assumption if it is desired later.
-/

end PointAxiomModels
