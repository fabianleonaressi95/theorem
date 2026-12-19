import Mathlib

namespace HilbertGeometry

/-- Piano astratto con punti, rette, incidenza e betweenness primitivi. -/
structure HilbertPlane : Type 2 where
  Point : Type
  Line : Type
  on : Point → Line → Prop
  bet : Point → Point → Point → Prop

/-- Tre punti sono allineati. -/
def Col (G : HilbertPlane) (A B C : G.Point) : Prop :=
  ∃ l : G.Line,
    G.on A l ∧ G.on B l ∧ G.on C l

/-- Congruenza dei segmenti e degli angoli su un piano astratto. -/
structure HilbertCongruence (G : HilbertPlane) : Type 2 where
  segCong : G.Point → G.Point → G.Point → G.Point → Prop

  angleCong :
    G.Point → G.Point → G.Point →
    G.Point → G.Point → G.Point → Prop

  /-- Riflessività della congruenza dei segmenti. -/
  seg_refl :
    ∀ A B : G.Point, segCong A B A B

  /-- Simmetria della congruenza dei segmenti. -/
  seg_symm :
    ∀ A B C D : G.Point,
      segCong A B C D → segCong C D A B

  /-- Transitività della congruenza dei segmenti. -/
  seg_trans :
    ∀ A B C D E F : G.Point,
      segCong A B C D →
      segCong C D E F →
      segCong A B E F

  /-- Addizione dei segmenti su punti intermedi. -/
  seg_add :
    ∀ A B C D E F : G.Point,
      G.bet A B C →
      G.bet D E F →
      segCong A B D E →
      segCong B C E F →
      segCong A C D F

  /-- Simmetria della congruenza angolare. -/
  angle_symm :
    ∀ A B C D E F : G.Point,
      angleCong A B C D E F →
      angleCong D E F A B C

  /--
  SAS come campo assiomatico autonomo.
  Questa è una formalizzazione schematica: l'ordinamento dei vertici
  e la convenzione sugli angoli devono ancora essere allineati
  alla formulazione scelta degli assiomi di Hilbert.
  -/
  SAS :
    ∀ A B C D E F : G.Point,
      ¬ Col G A B C →
      ¬ Col G D E F →
      segCong A B D E →
      segCong A C D F →
      angleCong B A C E D F →
      angleCong A B C D E F

end HilbertGeometry
