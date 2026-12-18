import Mathlib

namespace HilbertGeometry

/-- Struttura primitiva del piano. -/
structure HilbertPlane : Type 2 where
  Point : Type
  Line : Type
  on : Point → Line → Prop
  bet : Point → Point → Point → Prop

/-- Tre punti allineati. -/
def Col (G : HilbertPlane) (A B C : G.Point) : Prop :=
  ∃ l : G.Line,
    G.on A l ∧ G.on B l ∧ G.on C l

/-- Semiretta da P passante per Q.
    bet P Q X significa che Q precede X. -/
def Ray (G : HilbertPlane) (P Q X : G.Point) : Prop :=
  X = P ∨ X = Q ∨ G.bet P Q X

/-- Congruenza dei segmenti e degli angoli su un piano astratto. -/
structure HilbertCongruence (G : HilbertPlane) : Type 2 where
  segCong : G.Point → G.Point → G.Point → G.Point → Prop

  angleCong :
    G.Point → G.Point → G.Point →
    G.Point → G.Point → G.Point → Prop

  /-- Trasporto univoco dei segmenti (schema verificato in Lean Web). -/
  segment_transport :
    ∀ A B P Q : G.Point,
      P ≠ Q →
      ∃! X : G.Point,
        Ray G P Q X ∧ segCong A B P X

  /-- Riflessività della congruenza dei segmenti. -/
  segment_refl :
    ∀ A B : G.Point,
      segCong A B A B

  /-- Simmetria della congruenza dei segmenti. -/
  segment_symm :
    ∀ A B C D : G.Point,
      segCong A B C D →
      segCong C D A B

  /-- Transitività della congruenza dei segmenti. -/
  segment_trans :
    ∀ A B C D E F : G.Point,
      segCong A B C D →
      segCong C D E F →
      segCong A B E F

  /-- Addizione dei segmenti su punti intermedi. -/
  segment_add :
    ∀ A B C D E F : G.Point,
      G.bet A B C →
      G.bet D E F →
      segCong A B D E →
      segCong B C E F →
      segCong A C D F

  /--
  SAS come campo assiomatico autonomo.
  La convenzione dei vertici è mantenuta come nello schema verificato.
  -/
  SAS :
    ∀ A B C D E F : G.Point,
      ¬ Col G A B C →
      ¬ Col G D E F →
      segCong A B D E →
      segCong A C D F →
      angleCong B A C E D F →
      angleCong A B C D E F ∧
      angleCong A C B D F E

end HilbertGeometry
