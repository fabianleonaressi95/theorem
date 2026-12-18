import Mathlib

universe u v

/-- Affine incidence structure with distinct types for points and lines. -/
structure AffineIncidence where
  Point : Type u
  Line : Type v
  Inc : Point → Line → Prop

namespace AffineIncidence

variable (G : AffineIncidence)

/-! ## A1: two distinct points exist. -/

def A1 : Prop :=
  ∃ p q : G.Point, p ≠ q

/-! ## A2e: two distinct points lie on a common line. -/

def A2e : Prop :=
  ∀ p q : G.Point, p ≠ q →
    ∃ l : G.Line, G.Inc p l ∧ G.Inc q l

/-! ## A2u: the common line is unique. -/

def A2u : Prop :=
  ∀ p q : G.Point, p ≠ q →
    ∀ l m : G.Line,
      G.Inc p l → G.Inc q l →
      G.Inc p m → G.Inc q m →
      l = m

/-- Existence and uniqueness of the line through two distinct points. -/
def A2 : Prop := G.A2e ∧ G.A2u

/-! ## A3: three non-collinear points exist. -/

def A3 : Prop :=
  ∃ p q r : G.Point,
    p ≠ q ∧ q ≠ r ∧ p ≠ r ∧
    ∀ l : G.Line,
      ¬ (G.Inc p l ∧ G.Inc q l ∧ G.Inc r l)

/-! ## Parallelism -/

/-- Lines are parallel when they are equal or have no common incident point. -/
def Parallel (l m : G.Line) : Prop :=
  l = m ∨ ∀ p : G.Point, ¬ (G.Inc p l ∧ G.Inc p m)

/-! ## A4: Euclidean parallel axiom -/

/-- Through every point outside a line there is exactly one parallel line. -/
def A4 : Prop :=
  ∀ l : G.Line, ∀ p : G.Point,
    ¬ G.Inc p l →
    ∃! m : G.Line, G.Inc p m ∧ G.Parallel l m

/-! ## A5: extensionality of lines -/

/-- Lines with exactly the same incident points are equal. -/
def A5 : Prop :=
  ∀ l m : G.Line,
    (∀ p : G.Point, G.Inc p l ↔ G.Inc p m) →
    l = m

/-! ## Basic consequences -/

/-- Three non-collinear points imply the existence of two distinct points. -/
theorem A3_implies_A1 (h : G.A3) : G.A1 := by
  obtain ⟨p, q, r, hpq, hqr, hpr, hn⟩ := h
  exact ⟨p, q, hpq⟩

/-- Uniqueness of the line through two distinct points. -/
theorem unique_line_through_two_points
    (h : G.A2u)
    (p q : G.Point) (hpq : p ≠ q)
    (l m : G.Line)
    (hpl : G.Inc p l) (hql : G.Inc q l)
    (hpm : G.Inc p m) (hqm : G.Inc q m) :
    l = m := by
  exact h p q hpq l m hpl hql hpm hqm

/-- Parallelism is reflexive. -/
theorem parallel_refl (l : G.Line) :
    G.Parallel l l := by
  exact Or.inl rfl

/-- Parallelism is symmetric. -/
theorem parallel_symm {l m : G.Line}
    (h : G.Parallel l m) :
    G.Parallel m l := by
  rcases h with hEq | hDisj
  · exact Or.inl hEq.symm
  · right
    intro p hp
    exact hDisj p ⟨hp.2, hp.1⟩

/-- Distinct parallel lines have no common incident point. -/
theorem parallel_distinct_disjoint
    {l m : G.Line}
    (h : G.Parallel l m)
    (hne : l ≠ m) :
    ∀ p : G.Point, ¬ (G.Inc p l ∧ G.Inc p m) := by
  rcases h with hEq | hDisj
  · exact False.elim (hne hEq)
  · exact hDisj

/-- Under A4, parallelism is transitive. -/
theorem parallel_trans
    (hA4 : G.A4)
    {l m n : G.Line}
    (hlm : G.Parallel l m)
    (hmn : G.Parallel m n) :
    G.Parallel l n := by
  rcases hlm with hlmEq | hlmDisj
  · subst m
    exact hmn
  rcases hmn with hmnEq | hmnDisj
  · subst n
    exact Or.inr hlmDisj
  · by_cases hln : l = n
    · exact Or.inl hln
    · right
      intro p hp
      have hpm : ¬ G.Inc p m := by
        intro hpm
        exact hmnDisj p ⟨hpm, hp.2⟩
      obtain ⟨k, hk, huniq⟩ := hA4 m p hpm
      have hleft : G.Inc p l ∧ G.Parallel m l :=
        ⟨hp.1, parallel_symm (G := G) (Or.inr hlmDisj)⟩
      have hright : G.Inc p n ∧ G.Parallel m n :=
        ⟨hp.2, Or.inr hmnDisj⟩
      have hlk : l = k := huniq l hleft
      have hnk : n = k := huniq n hright
      exact hln (hlk.trans hnk.symm)

/-- A4 supplies uniqueness of a parallel through an external point. -/
theorem unique_parallel
    (h : G.A4)
    (l : G.Line) (p : G.Point)
    (hp : ¬ G.Inc p l)
    (m n : G.Line)
    (hm : G.Inc p m ∧ G.Parallel l m)
    (hn : G.Inc p n ∧ G.Parallel l n) :
    m = n := by
  obtain ⟨w, hw, huniq⟩ := h l p hp
  have hmw : m = w := huniq m hm
  have hnw : n = w := huniq n hn
  exact hmw.trans hnw.symm

/-- Extensionality identifies lines with the same incident points. -/
theorem same_incident_points_equal
    (h : G.A5)
    (l m : G.Line)
    (hinc : ∀ p : G.Point, G.Inc p l ↔ G.Inc p m) :
    l = m := by
  exact h l m hinc

end AffineIncidence
