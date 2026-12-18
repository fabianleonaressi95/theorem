import Mathlib

namespace HilbertGeometry

/-- Struttura geometrica di base. -/
structure HilbertPlane : Type 2 where
  Point : Type
  Line : Type
  on : Point → Line → Prop
  bet : Point → Point → Point → Prop

/-- Tre punti sono collineari. -/
def Col (G : HilbertPlane)
    (A B C : G.Point) : Prop :=
  ∃ l : G.Line,
    G.on A l ∧ G.on B l ∧ G.on C l

/-- Semiretta di origine P passante per Q. -/
def Ray (G : HilbertPlane)
    (P Q X : G.Point) : Prop :=
  X = P ∨ X = Q ∨ G.bet P Q X

/-- Assiomi di congruenza dei segmenti e degli angoli. -/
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

  /-- Congruenza riflessiva dei segmenti. -/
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

  /-- III.3: addizione dei segmenti. -/
  segment_add :
    ∀ A B C D E F : G.Point,
      G.bet A B C →
      G.bet D E F →
      segCong A B D E →
      segCong B C E F →
      segCong A C D F

  /-- SAS: congruenza dei triangoli per due lati e angolo compreso. -/
  SAS :
    ∀ A B C D E F : G.Point,
      ¬ Col G A B C →
      ¬ Col G D E F →
      segCong A B D E →
      segCong A C D F →
      angleCong B A C E D F →
      angleCong A B C D E F ∧
      angleCong A C B D F E

/-- Insieme dei punti della semiretta di origine O passante per Q. -/
def raySet (G : HilbertPlane)
    (O Q : G.Point) : G.Point → Prop :=
  fun X => X = O ∨ X = Q ∨ G.bet O Q X

/-- Una semiretta contenuta in una retta. -/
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

/-- Trasporto e transitività della congruenza angolare. -/
structure HilbertAngleTransport (G : HilbertPlane) : Type 2
    extends HilbertCongruence G where

  /-- Il lato del piano delimitato da una retta. -/
  sideOfLine :
    G.Line → (G.Point → Prop) → Prop

  /-- Punto interno all'angolo individuato dalle due semirette. -/
  angleInterior :
    G.Point →
    (G.Point → Prop) →
    (G.Point → Prop) →
    G.Point → Prop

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
      sideOfLine l S →
      IsRayOn G O' l h' →
      ∃! k' : G.Point → Prop,
        (∃ m : G.Line,
          m ≠ l ∧
          IsRayOn G O' m k') ∧
        angleCongRays O h k O' h' k' ∧
        (∀ X : G.Point,
          angleInterior O' h' k' X → S X)

  /-- III.5: transitività della congruenza angolare. -/
  III5_angle_transitive :
    ∀ (O₁ O₂ O₃ : G.Point)
      (h₁ k₁ h₂ k₂ h₃ k₃ : G.Point → Prop),
      angleCongRays O₁ h₁ k₁ O₂ h₂ k₂ →
      angleCongRays O₂ h₂ k₂ O₃ h₃ k₃ →
      angleCongRays O₁ h₁ k₁ O₃ h₃ k₃

end HilbertGeometry
