import Mathlib

namespace HilbertGeometry

/-- Piano geometrico con relazione di separazione rispetto alle rette. -/
structure HilbertPlane : Type 2 where
  Point : Type
  Line : Type
  on : Point → Line → Prop
  bet : Point → Point → Point → Prop

  /-- A e B appartengono allo stesso lato della retta l. -/
  sameSide : Line → Point → Point → Prop

  /-- Punti dello stesso lato non appartengono alla retta. -/
  sameSide_off_left :
    ∀ (l : Line) (A B : Point),
      sameSide l A B → ¬ on A l

  sameSide_off_right :
    ∀ (l : Line) (A B : Point),
      sameSide l A B → ¬ on B l

  /-- Riflessività sui punti esterni alla retta. -/
  sameSide_refl :
    ∀ (l : Line) (A : Point),
      ¬ on A l → sameSide l A A

  /-- Simmetria della relazione di stesso lato. -/
  sameSide_symm :
    ∀ (l : Line) (A B : Point),
      sameSide l A B → sameSide l B A

  /-- Transitività della relazione di stesso lato. -/
  sameSide_trans :
    ∀ (l : Line) (A B C : Point),
      sameSide l A B →
      sameSide l B C →
      sameSide l A C

  /-- Separazione: punti esterni su lati opposti
      hanno un punto del segmento sulla retta. -/
  line_separation :
    ∀ (l : Line) (A B : Point),
      ¬ on A l →
      ¬ on B l →
      ¬ sameSide l A B →
      ∃ X : Point, bet A X B ∧ on X l

/-- Tre punti sono collineari. -/
def Col (G : HilbertPlane)
    (A B C : G.Point) : Prop :=
  ∃ l : G.Line,
    G.on A l ∧ G.on B l ∧ G.on C l

/-- Semiretta di origine P passante per Q. -/
def Ray (G : HilbertPlane)
    (P Q X : G.Point) : Prop :=
  X = P ∨ X = Q ∨ G.bet P Q X

/-- Congruenza dei segmenti e degli angoli. -/
structure HilbertCongruence (G : HilbertPlane) : Type 2 where

  segCong :
    G.Point → G.Point → G.Point → G.Point → Prop

  angleCong :
    G.Point → G.Point → G.Point →
    G.Point → G.Point → G.Point → Prop

  /-- III.1: trasporto del segmento su una semiretta. -/
  segment_transport :
    ∀ A B P Q : G.Point,
      P ≠ Q →
      ∃! X : G.Point,
        Ray G P Q X ∧ segCong A B P X

  segment_refl :
    ∀ A B : G.Point,
      segCong A B A B

  segment_symm :
    ∀ A B C D : G.Point,
      segCong A B C D →
      segCong C D A B

  segment_trans :
    ∀ A B C D E F : G.Point,
      segCong A B C D →
      segCong C D E F →
      segCong A B E F

  /-- III.3: addizione dei segmenti. -/
  segment_add :
    ∀ A B C D E F : G.Point,
      G.bet A B C →
      G.bet D E F →
      segCong A B D E →
      segCong B C E F →
      segCong A C D F

  /-- SAS come campo assiomatico autonomo. -/
  SAS :
    ∀ A B C D E F : G.Point,
      ¬ Col G A B C →
      ¬ Col G D E F →
      segCong A B D E →
      segCong A C D F →
      angleCong B A C E D F →
      angleCong A B C D E F ∧
      angleCong A C B D F E

/-- Semiretta come insieme di punti. -/
def raySet (G : HilbertPlane)
    (O Q : G.Point) : G.Point → Prop :=
  fun X => X = O ∨ X = Q ∨ G.bet O Q X

/-- Semiretta contenuta in una retta. -/
def IsRayOn (G : HilbertPlane)
    (O : G.Point) (l : G.Line)
    (r : G.Point → Prop) : Prop :=
  ∃ Q : G.Point,
    O ≠ Q ∧
    (∀ X : G.Point, r X ↔ raySet G O Q X) ∧
    G.on O l ∧
    G.on Q l ∧
    (∀ X : G.Point,
      G.bet O Q X → G.on X l)

/-- Un insieme S è uno dei due semipiani delimitati da l.
    Il punto A determina quale dei due lati viene scelto. -/
def sideOfLine (G : HilbertPlane)
    (l : G.Line) (S : G.Point → Prop) : Prop :=
  ∃ A : G.Point,
    ¬ G.on A l ∧
    ∀ X : G.Point,
      S X ↔
        (¬ G.on X l ∧ G.sameSide l A X)

/-- Punti interni all'angolo convesso individuato da due semirette.
    L'interno è l'intersezione dei due semipiani contenenti
    ciascuna semiretta rispetto alla retta dell'altra. -/
def angleInterior (G : HilbertPlane)
    (O : G.Point)
    (h k : G.Point → Prop)
    (X : G.Point) : Prop :=
  ∃ (l₁ l₂ : G.Line) (Q₁ Q₂ : G.Point),
    IsRayOn G O l₁ h ∧
    IsRayOn G O l₂ k ∧
    G.on Q₁ l₁ ∧
    G.on Q₂ l₂ ∧
    ¬ G.on Q₂ l₁ ∧
    ¬ G.on Q₁ l₂ ∧
    G.sameSide l₁ Q₂ X ∧
    G.sameSide l₂ Q₁ X

/-- Trasporto e transitività della congruenza angolare. -/
structure HilbertAngleTransport (G : HilbertPlane) : Type 2
    extends HilbertCongruence G where

  /-- Congruenza di angoli individuati da semirette. -/
  angleCongRays :
    G.Point →
    (G.Point → Prop) →
    (G.Point → Prop) →
    G.Point →
    (G.Point → Prop) →
    (G.Point → Prop) → Prop

  /-- III.4: trasporto dell'angolo su un lato assegnato. -/
  III4_angle_transport :
    ∀ (O O' : G.Point)
      (l : G.Line)
      (h k h' : G.Point → Prop)
      (S : G.Point → Prop),
      (∃ l₁ l₂ : G.Line,
        l₁ ≠ l₂ ∧
        IsRayOn G O l₁ h ∧
        IsRayOn G O l₂ k) →
      sideOfLine G l S →
      IsRayOn G O' l h' →
      ∃! k' : G.Point → Prop,
        (∃ m : G.Line,
          m ≠ l ∧ IsRayOn G O' m k') ∧
        angleCongRays O h k O' h' k' ∧
        (∀ X : G.Point,
          angleInterior G O' h' k' X → S X)

  /-- III.5: transitività della congruenza angolare. -/
  III5_angle_transitive :
    ∀ (O₁ O₂ O₃ : G.Point)
      (h₁ k₁ h₂ k₂ h₃ k₃ : G.Point → Prop),
      angleCongRays O₁ h₁ k₁ O₂ h₂ k₂ →
      angleCongRays O₂ h₂ k₂ O₃ h₃ k₃ →
      angleCongRays O₁ h₁ k₁ O₃ h₃ k₃

end HilbertGeometry
