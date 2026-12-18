import Mathlib

universe u v

/-
  PAPPUS — FONDAZIONE SINTETICA
  Configurazione standard e costruzioni canoniche.
  Stato del teorema: OPEN.
-/

structure ProjectiveIncidence where
  Point : Type u
  Line : Type v
  Inc : Point → Line → Prop

namespace ProjectiveIncidence

variable (G : ProjectiveIncidence.{u, v})

def JoinExists : Prop :=
  ∀ A B : G.Point, A ≠ B →
    ∃ l : G.Line, G.Inc A l ∧ G.Inc B l

def JoinUnique : Prop :=
  ∀ A B : G.Point, A ≠ B →
    ∀ l m : G.Line,
      G.Inc A l → G.Inc B l →
      G.Inc A m → G.Inc B m →
      l = m

def MeetExists : Prop :=
  ∀ l m : G.Line, l ≠ m →
    ∃ P : G.Point, G.Inc P l ∧ G.Inc P m

def MeetUnique : Prop :=
  ∀ l m : G.Line, l ≠ m →
    ∀ P Q : G.Point,
      G.Inc P l → G.Inc P m →
      G.Inc Q l → G.Inc Q m →
      P = Q

def Nondegenerate : Prop :=
  ∃ A B C D : G.Point,
    A ≠ B ∧ A ≠ C ∧ A ≠ D ∧
    B ≠ C ∧ B ≠ D ∧ C ≠ D ∧
    ∀ line : G.Line,
      ¬ (G.Inc A line ∧ G.Inc B line ∧ G.Inc C line) ∧
      ¬ (G.Inc A line ∧ G.Inc B line ∧ G.Inc D line) ∧
      ¬ (G.Inc A line ∧ G.Inc C line ∧ G.Inc D line) ∧
      ¬ (G.Inc B line ∧ G.Inc C line ∧ G.Inc D line)

def ProjectivePlane : Prop :=
  G.JoinExists ∧ G.JoinUnique ∧
  G.MeetExists ∧ G.MeetUnique ∧ G.Nondegenerate

noncomputable def joinLine
    (hJoin : G.JoinExists)
    (A B : G.Point)
    (hAB : A ≠ B) : G.Line :=
  Classical.choose (hJoin A B hAB)

theorem joinLine_left
    (hJoin : G.JoinExists)
    (A B : G.Point)
    (hAB : A ≠ B) :
    G.Inc A (joinLine G hJoin A B hAB) :=
  (Classical.choose_spec (hJoin A B hAB)).1

theorem joinLine_right
    (hJoin : G.JoinExists)
    (A B : G.Point)
    (hAB : A ≠ B) :
    G.Inc B (joinLine G hJoin A B hAB) :=
  (Classical.choose_spec (hJoin A B hAB)).2


/-- Ogni retta che contiene A e B coincide con la retta canonica AB. -/
theorem joinLine_eq_of_inc
    (hJoin : G.JoinExists)
    (hUnique : G.JoinUnique)
    (A B : G.Point)
    (hAB : A ≠ B)
    (l : G.Line)
    (hA : G.Inc A l)
    (hB : G.Inc B l) :
    l = joinLine G hJoin A B hAB := by
  apply hUnique A B hAB l (joinLine G hJoin A B hAB)
  · exact hA
  · exact hB
  · exact joinLine_left G hJoin A B hAB
  · exact joinLine_right G hJoin A B hAB

noncomputable def meetPoint
    (hMeet : G.MeetExists)
    (l m : G.Line)
    (hlm : l ≠ m) : G.Point :=
  Classical.choose (hMeet l m hlm)

theorem meetPoint_left
    (hMeet : G.MeetExists)
    (l m : G.Line)
    (hlm : l ≠ m) :
    G.Inc (meetPoint G hMeet l m hlm) l :=
  (Classical.choose_spec (hMeet l m hlm)).1

theorem meetPoint_right
    (hMeet : G.MeetExists)
    (l m : G.Line)
    (hlm : l ≠ m) :
    G.Inc (meetPoint G hMeet l m hlm) m :=
  (Classical.choose_spec (hMeet l m hlm)).2


/-- Ogni punto comune a due rette distinte coincide con la loro intersezione canonica. -/
theorem meetPoint_eq_of_inc
    (hMeet : G.MeetExists)
    (hUnique : G.MeetUnique)
    (l m : G.Line)
    (hlm : l ≠ m)
    (P : G.Point)
    (hPl : G.Inc P l)
    (hPm : G.Inc P m) :
    P = meetPoint G hMeet l m hlm := by
  apply hUnique l m hlm P (meetPoint G hMeet l m hlm)
  · exact hPl
  · exact hPm
  · exact meetPoint_left G hMeet l m hlm
  · exact meetPoint_right G hMeet l m hlm



/--
Trasferimento d'incidenza da una retta canonica AB a qualunque
retta che contenga gli stessi due punti distinti A e B.
-/
theorem joinLine_inc_iff_of_inc
    (hJoin : G.JoinExists)
    (hUnique : G.JoinUnique)
    (A B : G.Point)
    (hAB : A ≠ B)
    (l : G.Line)
    (hA : G.Inc A l)
    (hB : G.Inc B l)
    (P : G.Point) :
    G.Inc P (joinLine G hJoin A B hAB) ↔ G.Inc P l := by
  have hEq :=
    joinLine_eq_of_inc G hJoin hUnique A B hAB l hA hB
  constructor
  · intro hP
    rw [← hEq] at hP
    exact hP
  · intro hP
    rw [hEq] at hP
    exact hP

/--
Trasferimento d'incidenza dal punto canonico l ∩ m a qualunque
punto P che appartenga a entrambe le rette distinte.
-/
theorem meetPoint_inc_iff_of_common
    (hMeet : G.MeetExists)
    (hUnique : G.MeetUnique)
    (l m : G.Line)
    (hlm : l ≠ m)
    (P : G.Point)
    (hPl : G.Inc P l)
    (hPm : G.Inc P m)
    (n : G.Line) :
    G.Inc P n ↔
      G.Inc (meetPoint G hMeet l m hlm) n := by
  have hEq :=
    meetPoint_eq_of_inc G hMeet hUnique l m hlm P hPl hPm
  constructor
  · intro hPn
    rw [hEq] at hPn
    exact hPn
  · intro hPn
    rw [← hEq] at hPn
    exact hPn

end ProjectiveIncidence

/-- Dati di base della configurazione standard di Pappo. -/
structure PappusBase (G : ProjectiveIncidence.{u, v}) where
  A : G.Point
  B : G.Point
  C : G.Point
  Aprime : G.Point
  Bprime : G.Point
  Cprime : G.Point

  l : G.Line
  m : G.Line
  base_distinct : l ≠ m

  A_on_l : G.Inc A l
  B_on_l : G.Inc B l
  C_on_l : G.Inc C l

  Aprime_on_m : G.Inc Aprime m
  Bprime_on_m : G.Inc Bprime m
  Cprime_on_m : G.Inc Cprime m

  A_ne_B : A ≠ B
  A_ne_C : A ≠ C
  B_ne_C : B ≠ C

  Aprime_ne_Bprime : Aprime ≠ Bprime
  Aprime_ne_Cprime : Aprime ≠ Cprime
  Bprime_ne_Cprime : Bprime ≠ Cprime

  A_ne_Aprime : A ≠ Aprime
  A_ne_Bprime : A ≠ Bprime
  A_ne_Cprime : A ≠ Cprime
  B_ne_Aprime : B ≠ Aprime
  B_ne_Bprime : B ≠ Bprime
  B_ne_Cprime : B ≠ Cprime
  C_ne_Aprime : C ≠ Aprime
  C_ne_Bprime : C ≠ Bprime
  C_ne_Cprime : C ≠ Cprime

namespace PappusBase

variable {G : ProjectiveIncidence.{u, v}}

/-- Le sei coppie di punti sono distinte: la configurazione è genuinamente a sei punti. -/
theorem sixPointsPairwiseDistinct (cfg : PappusBase G) :
    cfg.A ≠ cfg.B ∧ cfg.A ≠ cfg.C ∧ cfg.A ≠ cfg.Aprime ∧
    cfg.A ≠ cfg.Bprime ∧ cfg.A ≠ cfg.Cprime ∧
    cfg.B ≠ cfg.C ∧ cfg.B ≠ cfg.Aprime ∧
    cfg.B ≠ cfg.Bprime ∧ cfg.B ≠ cfg.Cprime ∧
    cfg.C ≠ cfg.Aprime ∧ cfg.C ≠ cfg.Bprime ∧
    cfg.C ≠ cfg.Cprime ∧
    cfg.Aprime ≠ cfg.Bprime ∧
    cfg.Aprime ≠ cfg.Cprime ∧
    cfg.Bprime ≠ cfg.Cprime := by
  exact ⟨cfg.A_ne_B, cfg.A_ne_C, cfg.A_ne_Aprime,
    cfg.A_ne_Bprime, cfg.A_ne_Cprime,
    cfg.B_ne_C, cfg.B_ne_Aprime, cfg.B_ne_Bprime,
    cfg.B_ne_Cprime, cfg.C_ne_Aprime, cfg.C_ne_Bprime,
    cfg.C_ne_Cprime, cfg.Aprime_ne_Bprime,
    cfg.Aprime_ne_Cprime, cfg.Bprime_ne_Cprime⟩

end PappusBase

namespace PappusBase

variable {G : ProjectiveIncidence.{u, v}}

noncomputable def ABprimeLine
    (cfg : PappusBase G)
    (hJoin : G.JoinExists) : G.Line :=
  ProjectiveIncidence.joinLine G hJoin
    cfg.A cfg.Bprime cfg.A_ne_Bprime

noncomputable def AprimeBLine
    (cfg : PappusBase G)
    (hJoin : G.JoinExists) : G.Line :=
  ProjectiveIncidence.joinLine G hJoin
    cfg.Aprime cfg.B cfg.B_ne_Aprime.symm

noncomputable def ACprimeLine
    (cfg : PappusBase G)
    (hJoin : G.JoinExists) : G.Line :=
  ProjectiveIncidence.joinLine G hJoin
    cfg.A cfg.Cprime cfg.A_ne_Cprime

noncomputable def AprimeCLine
    (cfg : PappusBase G)
    (hJoin : G.JoinExists) : G.Line :=
  ProjectiveIncidence.joinLine G hJoin
    cfg.Aprime cfg.C cfg.C_ne_Aprime.symm

noncomputable def BCprimeLine
    (cfg : PappusBase G)
    (hJoin : G.JoinExists) : G.Line :=
  ProjectiveIncidence.joinLine G hJoin
    cfg.B cfg.Cprime cfg.B_ne_Cprime

noncomputable def BprimeCLine
    (cfg : PappusBase G)
    (hJoin : G.JoinExists) : G.Line :=
  ProjectiveIncidence.joinLine G hJoin
    cfg.Bprime cfg.C cfg.C_ne_Bprime.symm

theorem ABprimeLine_left
    (cfg : PappusBase G) (hJoin : G.JoinExists) :
    G.Inc cfg.A (cfg.ABprimeLine hJoin) :=
  ProjectiveIncidence.joinLine_left G hJoin
    cfg.A cfg.Bprime cfg.A_ne_Bprime

theorem ABprimeLine_right
    (cfg : PappusBase G) (hJoin : G.JoinExists) :
    G.Inc cfg.Bprime (cfg.ABprimeLine hJoin) :=
  ProjectiveIncidence.joinLine_right G hJoin
    cfg.A cfg.Bprime cfg.A_ne_Bprime

theorem AprimeBLine_left
    (cfg : PappusBase G) (hJoin : G.JoinExists) :
    G.Inc cfg.Aprime (cfg.AprimeBLine hJoin) :=
  ProjectiveIncidence.joinLine_left G hJoin
    cfg.Aprime cfg.B cfg.B_ne_Aprime.symm

theorem AprimeBLine_right
    (cfg : PappusBase G) (hJoin : G.JoinExists) :
    G.Inc cfg.B (cfg.AprimeBLine hJoin) :=
  ProjectiveIncidence.joinLine_right G hJoin
    cfg.Aprime cfg.B cfg.B_ne_Aprime.symm

theorem ACprimeLine_left
    (cfg : PappusBase G) (hJoin : G.JoinExists) :
    G.Inc cfg.A (cfg.ACprimeLine hJoin) :=
  ProjectiveIncidence.joinLine_left G hJoin
    cfg.A cfg.Cprime cfg.A_ne_Cprime

theorem ACprimeLine_right
    (cfg : PappusBase G) (hJoin : G.JoinExists) :
    G.Inc cfg.Cprime (cfg.ACprimeLine hJoin) :=
  ProjectiveIncidence.joinLine_right G hJoin
    cfg.A cfg.Cprime cfg.A_ne_Cprime

theorem AprimeCLine_left
    (cfg : PappusBase G) (hJoin : G.JoinExists) :
    G.Inc cfg.Aprime (cfg.AprimeCLine hJoin) :=
  ProjectiveIncidence.joinLine_left G hJoin
    cfg.Aprime cfg.C cfg.C_ne_Aprime.symm

theorem AprimeCLine_right
    (cfg : PappusBase G) (hJoin : G.JoinExists) :
    G.Inc cfg.C (cfg.AprimeCLine hJoin) :=
  ProjectiveIncidence.joinLine_right G hJoin
    cfg.Aprime cfg.C cfg.C_ne_Aprime.symm

theorem BCprimeLine_left
    (cfg : PappusBase G) (hJoin : G.JoinExists) :
    G.Inc cfg.B (cfg.BCprimeLine hJoin) :=
  ProjectiveIncidence.joinLine_left G hJoin
    cfg.B cfg.Cprime cfg.B_ne_Cprime

theorem BCprimeLine_right
    (cfg : PappusBase G) (hJoin : G.JoinExists) :
    G.Inc cfg.Cprime (cfg.BCprimeLine hJoin) :=
  ProjectiveIncidence.joinLine_right G hJoin
    cfg.B cfg.Cprime cfg.B_ne_Cprime

theorem BprimeCLine_left
    (cfg : PappusBase G) (hJoin : G.JoinExists) :
    G.Inc cfg.Bprime (cfg.BprimeCLine hJoin) :=
  ProjectiveIncidence.joinLine_left G hJoin
    cfg.Bprime cfg.C cfg.C_ne_Bprime.symm

theorem BprimeCLine_right
    (cfg : PappusBase G) (hJoin : G.JoinExists) :
    G.Inc cfg.C (cfg.BprimeCLine hJoin) :=
  ProjectiveIncidence.joinLine_right G hJoin
    cfg.Bprime cfg.C cfg.C_ne_Bprime.symm

end PappusBase

/-! =========================================================
    PAPPUS — CONFIGURAZIONE CANONICA E ASSIOMA AGGIUNTIVO
========================================================= -/

namespace PappusConfiguration

variable {G : ProjectiveIncidence.{u, v}}

/--
Configurazione di Pappo non degenere rispetto alle sei rette
di congiungimento.

Le disuguaglianze fra rette sono ipotesi esplicite: non vengono
dedotte automaticamente dalla sola distinzione dei sei punti.
-/
structure Data
    (G : ProjectiveIncidence.{u, v})
    (hJoin : G.JoinExists) where

  base : PappusBase G

  ABprime_ne_AprimeB :
    base.ABprimeLine hJoin ≠ base.AprimeBLine hJoin

  ACprime_ne_AprimeC :
    base.ACprimeLine hJoin ≠ base.AprimeCLine hJoin

  BCprime_ne_BprimeC :
    base.BCprimeLine hJoin ≠ base.BprimeCLine hJoin

variable {hJoin : G.JoinExists}

/-- Primo punto canonico: AB' ∩ A'B. -/
noncomputable def X
    (cfg : Data G hJoin)
    (hMeet : G.MeetExists) : G.Point :=
  ProjectiveIncidence.meetPoint G hMeet
    (cfg.base.ABprimeLine hJoin)
    (cfg.base.AprimeBLine hJoin)
    cfg.ABprime_ne_AprimeB

/-- Secondo punto canonico: AC' ∩ A'C. -/
noncomputable def Y
    (cfg : Data G hJoin)
    (hMeet : G.MeetExists) : G.Point :=
  ProjectiveIncidence.meetPoint G hMeet
    (cfg.base.ACprimeLine hJoin)
    (cfg.base.AprimeCLine hJoin)
    cfg.ACprime_ne_AprimeC

/-- Terzo punto canonico: BC' ∩ B'C. -/
noncomputable def Z
    (cfg : Data G hJoin)
    (hMeet : G.MeetExists) : G.Point :=
  ProjectiveIncidence.meetPoint G hMeet
    (cfg.base.BCprimeLine hJoin)
    (cfg.base.BprimeCLine hJoin)
    cfg.BCprime_ne_BprimeC

/-- Incidenza di X sulla retta AB'. -/
theorem X_on_ABprime
    (cfg : Data G hJoin)
    (hMeet : G.MeetExists) :
    G.Inc (X cfg hMeet) (cfg.base.ABprimeLine hJoin) :=
  ProjectiveIncidence.meetPoint_left G hMeet
    _ _ cfg.ABprime_ne_AprimeB

/-- Incidenza di X sulla retta A'B. -/
theorem X_on_AprimeB
    (cfg : Data G hJoin)
    (hMeet : G.MeetExists) :
    G.Inc (X cfg hMeet) (cfg.base.AprimeBLine hJoin) :=
  ProjectiveIncidence.meetPoint_right G hMeet
    _ _ cfg.ABprime_ne_AprimeB

/-- Incidenza di Y sulla retta AC'. -/
theorem Y_on_ACprime
    (cfg : Data G hJoin)
    (hMeet : G.MeetExists) :
    G.Inc (Y cfg hMeet) (cfg.base.ACprimeLine hJoin) :=
  ProjectiveIncidence.meetPoint_left G hMeet
    _ _ cfg.ACprime_ne_AprimeC

/-- Incidenza di Y sulla retta A'C. -/
theorem Y_on_AprimeC
    (cfg : Data G hJoin)
    (hMeet : G.MeetExists) :
    G.Inc (Y cfg hMeet) (cfg.base.AprimeCLine hJoin) :=
  ProjectiveIncidence.meetPoint_right G hMeet
    _ _ cfg.ACprime_ne_AprimeC

/-- Incidenza di Z sulla retta BC'. -/
theorem Z_on_BCprime
    (cfg : Data G hJoin)
    (hMeet : G.MeetExists) :
    G.Inc (Z cfg hMeet) (cfg.base.BCprimeLine hJoin) :=
  ProjectiveIncidence.meetPoint_left G hMeet
    _ _ cfg.BCprime_ne_BprimeC

/-- Incidenza di Z sulla retta B'C. -/
theorem Z_on_BprimeC
    (cfg : Data G hJoin)
    (hMeet : G.MeetExists) :
    G.Inc (Z cfg hMeet) (cfg.base.BprimeCLine hJoin) :=
  ProjectiveIncidence.meetPoint_right G hMeet
    _ _ cfg.BCprime_ne_BprimeC

/-- I tre punti canonici sono collineari. -/
def Collinear
    (cfg : Data G hJoin)
    (hMeet : G.MeetExists) : Prop :=
  ∃ n : G.Line,
    G.Inc (X cfg hMeet) n ∧
    G.Inc (Y cfg hMeet) n ∧
    G.Inc (Z cfg hMeet) n

end PappusConfiguration

namespace ProjectiveIncidence

/--
Proprietà di Pappo: è un'assunzione aggiuntiva rispetto
agli assiomi di piano proiettivo.
-/
def PappusTheorem
    (G : ProjectiveIncidence.{u, v}) : Prop :=
  ∀ (hJoin : G.JoinExists),
    ∀ (hMeet : G.MeetExists),
      ∀ cfg : PappusConfiguration.Data G hJoin,
        PappusConfiguration.Collinear cfg hMeet

/--
Un piano proiettivo pappiano: struttura di piano proiettivo
più la proprietà di Pappo.
-/
structure PappianProjectivePlane
    (G : ProjectiveIncidence.{u, v}) where

  projective : G.ProjectivePlane

  pappus : G.PappusTheorem

/-- Pappo si applica direttamente a una configurazione valida. -/
theorem pappus_collinearity
    (G : ProjectiveIncidence.{u, v})
    (P : PappianProjectivePlane G)
    (hJoin : G.JoinExists)
    (hMeet : G.MeetExists)
    (cfg : PappusConfiguration.Data G hJoin) :
    PappusConfiguration.Collinear cfg hMeet :=
  P.pappus hJoin hMeet cfg

end ProjectiveIncidence


/-! =========================================================
    DESARGUES — CONFIGURAZIONE SINTETICA
========================================================= -/

namespace DesarguesConfiguration

variable {G : ProjectiveIncidence.{u, v}}
variable {hJoin : G.JoinExists}
variable {hMeet : G.MeetExists}

/--
Dati di una configurazione di Desargues.
I triangoli (A,B,C) e (A',B',C') sono prospettivi da O:
le tre rette AA', BB', CC' passano per O.
Le intersezioni dei lati corrispondenti sono definite solo quando
le rispettive rette sono distinte; tali condizioni sono esplicite.
-/
structure Data
    (G : ProjectiveIncidence.{u, v})
    (hJoin : G.JoinExists)
    (hMeet : G.MeetExists) where

  A : G.Point
  B : G.Point
  C : G.Point
  Aprime : G.Point
  Bprime : G.Point
  Cprime : G.Point
  O : G.Point

  A_ne_B : A ≠ B
  A_ne_C : A ≠ C
  B_ne_C : B ≠ C
  Aprime_ne_Bprime : Aprime ≠ Bprime
  Aprime_ne_Cprime : Aprime ≠ Cprime
  Bprime_ne_Cprime : Bprime ≠ Cprime

  A_ne_Aprime : A ≠ Aprime
  B_ne_Bprime : B ≠ Bprime
  C_ne_Cprime : C ≠ Cprime

  AB_ne_AprimeBprime :
    ProjectiveIncidence.joinLine G hJoin A B A_ne_B ≠
    ProjectiveIncidence.joinLine G hJoin Aprime Bprime Aprime_ne_Bprime

  AC_ne_AprimeCprime :
    ProjectiveIncidence.joinLine G hJoin A C A_ne_C ≠
    ProjectiveIncidence.joinLine G hJoin Aprime Cprime Aprime_ne_Cprime

  BC_ne_BprimeCprime :
    ProjectiveIncidence.joinLine G hJoin B C B_ne_C ≠
    ProjectiveIncidence.joinLine G hJoin Bprime Cprime Bprime_ne_Cprime

  center_on_AAprime :
    G.Inc O (ProjectiveIncidence.joinLine G hJoin A Aprime A_ne_Aprime)

  center_on_BBprime :
    G.Inc O (ProjectiveIncidence.joinLine G hJoin B Bprime B_ne_Bprime)

  center_on_CCprime :
    G.Inc O (ProjectiveIncidence.joinLine G hJoin C Cprime C_ne_Cprime)

/-- Intersezione dei lati AB e A'B'. -/
noncomputable def X
    (cfg : Data G hJoin hMeet) : G.Point :=
  ProjectiveIncidence.meetPoint G hMeet
    (ProjectiveIncidence.joinLine G hJoin cfg.A cfg.B cfg.A_ne_B)
    (ProjectiveIncidence.joinLine G hJoin cfg.Aprime cfg.Bprime cfg.Aprime_ne_Bprime)
    cfg.AB_ne_AprimeBprime

/-- Intersezione dei lati AC e A'C'. -/
noncomputable def Y
    (cfg : Data G hJoin hMeet) : G.Point :=
  ProjectiveIncidence.meetPoint G hMeet
    (ProjectiveIncidence.joinLine G hJoin cfg.A cfg.C cfg.A_ne_C)
    (ProjectiveIncidence.joinLine G hJoin cfg.Aprime cfg.Cprime cfg.Aprime_ne_Cprime)
    cfg.AC_ne_AprimeCprime

/-- Intersezione dei lati BC e B'C'. -/
noncomputable def Z
    (cfg : Data G hJoin hMeet) : G.Point :=
  ProjectiveIncidence.meetPoint G hMeet
    (ProjectiveIncidence.joinLine G hJoin cfg.B cfg.C cfg.B_ne_C)
    (ProjectiveIncidence.joinLine G hJoin cfg.Bprime cfg.Cprime cfg.Bprime_ne_Cprime)
    cfg.BC_ne_BprimeCprime

/-! Incidenze canoniche dei tre punti di intersezione. -/

/-- X appartiene al lato AB. -/
theorem X_on_AB (cfg : Data G hJoin hMeet) :
    G.Inc (X cfg)
      (ProjectiveIncidence.joinLine G hJoin cfg.A cfg.B cfg.A_ne_B) :=
  ProjectiveIncidence.meetPoint_left G hMeet _ _
    cfg.AB_ne_AprimeBprime

/-- X appartiene al lato A'B'. -/
theorem X_on_AprimeBprime (cfg : Data G hJoin hMeet) :
    G.Inc (X cfg)
      (ProjectiveIncidence.joinLine G hJoin cfg.Aprime cfg.Bprime
        cfg.Aprime_ne_Bprime) :=
  ProjectiveIncidence.meetPoint_right G hMeet _ _
    cfg.AB_ne_AprimeBprime


/--
Ogni punto comune ai lati AB e A'B' coincide
con il punto canonico X.
-/
theorem X_eq_of_inc
    (cfg : Data G hJoin hMeet)
    (hMeetUnique : G.MeetUnique)
    (P : G.Point)
    (hP_AB :
      G.Inc P
        (ProjectiveIncidence.joinLine G hJoin
          cfg.A cfg.B cfg.A_ne_B))
    (hP_AprimeBprime :
      G.Inc P
        (ProjectiveIncidence.joinLine G hJoin
          cfg.Aprime cfg.Bprime cfg.Aprime_ne_Bprime)) :
    P = X cfg := by
  simpa [X] using
    (ProjectiveIncidence.meetPoint_eq_of_inc
      G hMeet hMeetUnique
      (ProjectiveIncidence.joinLine G hJoin
        cfg.A cfg.B cfg.A_ne_B)
      (ProjectiveIncidence.joinLine G hJoin
        cfg.Aprime cfg.Bprime cfg.Aprime_ne_Bprime)
      cfg.AB_ne_AprimeBprime
      P hP_AB hP_AprimeBprime)

/-- Y appartiene al lato AC. -/
theorem Y_on_AC (cfg : Data G hJoin hMeet) :
    G.Inc (Y cfg)
      (ProjectiveIncidence.joinLine G hJoin cfg.A cfg.C cfg.A_ne_C) :=
  ProjectiveIncidence.meetPoint_left G hMeet _ _
    cfg.AC_ne_AprimeCprime

/-- Y appartiene al lato A'C'. -/
theorem Y_on_AprimeCprime (cfg : Data G hJoin hMeet) :
    G.Inc (Y cfg)
      (ProjectiveIncidence.joinLine G hJoin cfg.Aprime cfg.Cprime
        cfg.Aprime_ne_Cprime) :=
  ProjectiveIncidence.meetPoint_right G hMeet _ _
    cfg.AC_ne_AprimeCprime

/-- Z appartiene al lato BC. -/
theorem Z_on_BC (cfg : Data G hJoin hMeet) :
    G.Inc (Z cfg)
      (ProjectiveIncidence.joinLine G hJoin cfg.B cfg.C cfg.B_ne_C) :=
  ProjectiveIncidence.meetPoint_left G hMeet _ _
    cfg.BC_ne_BprimeCprime

/-- Z appartiene al lato B'C'. -/
theorem Z_on_BprimeCprime (cfg : Data G hJoin hMeet) :
    G.Inc (Z cfg)
      (ProjectiveIncidence.joinLine G hJoin cfg.Bprime cfg.Cprime
        cfg.Bprime_ne_Cprime) :=
  ProjectiveIncidence.meetPoint_right G hMeet _ _
    cfg.BC_ne_BprimeCprime

/-! Incidenze dei vertici e del centro sulle rette di prospettività. -/

/-- A appartiene alla retta AA'. -/
theorem A_on_Aprime (cfg : Data G hJoin hMeet) :
    G.Inc cfg.A
      (ProjectiveIncidence.joinLine G hJoin cfg.A cfg.Aprime cfg.A_ne_Aprime) :=
  ProjectiveIncidence.joinLine_left G hJoin
    cfg.A cfg.Aprime cfg.A_ne_Aprime

/-- B appartiene alla retta BB'. -/
theorem B_on_Bprime (cfg : Data G hJoin hMeet) :
    G.Inc cfg.B
      (ProjectiveIncidence.joinLine G hJoin cfg.B cfg.Bprime cfg.B_ne_Bprime) :=
  ProjectiveIncidence.joinLine_left G hJoin
    cfg.B cfg.Bprime cfg.B_ne_Bprime

/-- C appartiene alla retta CC'. -/
theorem C_on_Cprime (cfg : Data G hJoin hMeet) :
    G.Inc cfg.C
      (ProjectiveIncidence.joinLine G hJoin cfg.C cfg.Cprime cfg.C_ne_Cprime) :=
  ProjectiveIncidence.joinLine_left G hJoin
    cfg.C cfg.Cprime cfg.C_ne_Cprime

/-- Il centro O appartiene alla retta AA'. -/
theorem O_on_AAprime (cfg : Data G hJoin hMeet) :
    G.Inc cfg.O
      (ProjectiveIncidence.joinLine G hJoin cfg.A cfg.Aprime cfg.A_ne_Aprime) :=
  cfg.center_on_AAprime

/-- Il centro O appartiene alla retta BB'. -/
theorem O_on_BBprime (cfg : Data G hJoin hMeet) :
    G.Inc cfg.O
      (ProjectiveIncidence.joinLine G hJoin cfg.B cfg.Bprime cfg.B_ne_Bprime) :=
  cfg.center_on_BBprime

/-- Il centro O appartiene alla retta CC'. -/
theorem O_on_CCprime (cfg : Data G hJoin hMeet) :
    G.Inc cfg.O
      (ProjectiveIncidence.joinLine G hJoin cfg.C cfg.Cprime cfg.C_ne_Cprime) :=
  cfg.center_on_CCprime


/-! Unicità del centro, quando le rette di prospettività considerate
    sono distinte. La distinzione è esplicita: non segue dai soli dati
    della configurazione. -/

/-- Ogni punto comune alle rette AA' e BB' coincide con O,
    se tali rette sono distinte e vale l'unicità delle intersezioni. -/
theorem center_unique_from_AA_BB
    (cfg : Data G hJoin hMeet)
    (hMeetUnique : G.MeetUnique)
    (hAA_ne_BB :
      ProjectiveIncidence.joinLine G hJoin
        cfg.A cfg.Aprime cfg.A_ne_Aprime ≠
      ProjectiveIncidence.joinLine G hJoin
        cfg.B cfg.Bprime cfg.B_ne_Bprime)
    (P : G.Point)
    (hP_AA :
      G.Inc P
        (ProjectiveIncidence.joinLine G hJoin
          cfg.A cfg.Aprime cfg.A_ne_Aprime))
    (hP_BB :
      G.Inc P
        (ProjectiveIncidence.joinLine G hJoin
          cfg.B cfg.Bprime cfg.B_ne_Bprime)) :
    P = cfg.O := by
  have hP :=
    ProjectiveIncidence.meetPoint_eq_of_inc
      G hMeet hMeetUnique
      (ProjectiveIncidence.joinLine G hJoin
        cfg.A cfg.Aprime cfg.A_ne_Aprime)
      (ProjectiveIncidence.joinLine G hJoin
        cfg.B cfg.Bprime cfg.B_ne_Bprime)
      hAA_ne_BB P hP_AA hP_BB
  have hO :=
    ProjectiveIncidence.meetPoint_eq_of_inc
      G hMeet hMeetUnique
      (ProjectiveIncidence.joinLine G hJoin
        cfg.A cfg.Aprime cfg.A_ne_Aprime)
      (ProjectiveIncidence.joinLine G hJoin
        cfg.B cfg.Bprime cfg.B_ne_Bprime)
      hAA_ne_BB cfg.O
      cfg.center_on_AAprime cfg.center_on_BBprime
  exact hP.trans hO.symm

/-- Versione simmetrica: le rette AA' e CC' determinano O. -/
theorem center_unique_from_AA_CC
    (cfg : Data G hJoin hMeet)
    (hMeetUnique : G.MeetUnique)
    (hAA_ne_CC :
      ProjectiveIncidence.joinLine G hJoin
        cfg.A cfg.Aprime cfg.A_ne_Aprime ≠
      ProjectiveIncidence.joinLine G hJoin
        cfg.C cfg.Cprime cfg.C_ne_Cprime)
    (P : G.Point)
    (hP_AA :
      G.Inc P
        (ProjectiveIncidence.joinLine G hJoin
          cfg.A cfg.Aprime cfg.A_ne_Aprime))
    (hP_CC :
      G.Inc P
        (ProjectiveIncidence.joinLine G hJoin
          cfg.C cfg.Cprime cfg.C_ne_Cprime)) :
    P = cfg.O := by
  have hP :=
    ProjectiveIncidence.meetPoint_eq_of_inc
      G hMeet hMeetUnique
      (ProjectiveIncidence.joinLine G hJoin
        cfg.A cfg.Aprime cfg.A_ne_Aprime)
      (ProjectiveIncidence.joinLine G hJoin
        cfg.C cfg.Cprime cfg.C_ne_Cprime)
      hAA_ne_CC P hP_AA hP_CC
  have hO :=
    ProjectiveIncidence.meetPoint_eq_of_inc
      G hMeet hMeetUnique
      (ProjectiveIncidence.joinLine G hJoin
        cfg.A cfg.Aprime cfg.A_ne_Aprime)
      (ProjectiveIncidence.joinLine G hJoin
        cfg.C cfg.Cprime cfg.C_ne_Cprime)
      hAA_ne_CC cfg.O
      cfg.center_on_AAprime cfg.center_on_CCprime
  exact hP.trans hO.symm

/-- Versione simmetrica: le rette BB' e CC' determinano O. -/
theorem center_unique_from_BB_CC
    (cfg : Data G hJoin hMeet)
    (hMeetUnique : G.MeetUnique)
    (hBB_ne_CC :
      ProjectiveIncidence.joinLine G hJoin
        cfg.B cfg.Bprime cfg.B_ne_Bprime ≠
      ProjectiveIncidence.joinLine G hJoin
        cfg.C cfg.Cprime cfg.C_ne_Cprime)
    (P : G.Point)
    (hP_BB :
      G.Inc P
        (ProjectiveIncidence.joinLine G hJoin
          cfg.B cfg.Bprime cfg.B_ne_Bprime))
    (hP_CC :
      G.Inc P
        (ProjectiveIncidence.joinLine G hJoin
          cfg.C cfg.Cprime cfg.C_ne_Cprime)) :
    P = cfg.O := by
  have hP :=
    ProjectiveIncidence.meetPoint_eq_of_inc
      G hMeet hMeetUnique
      (ProjectiveIncidence.joinLine G hJoin
        cfg.B cfg.Bprime cfg.B_ne_Bprime)
      (ProjectiveIncidence.joinLine G hJoin
        cfg.C cfg.Cprime cfg.C_ne_Cprime)
      hBB_ne_CC P hP_BB hP_CC
  have hO :=
    ProjectiveIncidence.meetPoint_eq_of_inc
      G hMeet hMeetUnique
      (ProjectiveIncidence.joinLine G hJoin
        cfg.B cfg.Bprime cfg.B_ne_Bprime)
      (ProjectiveIncidence.joinLine G hJoin
        cfg.C cfg.Cprime cfg.C_ne_Cprime)
      hBB_ne_CC cfg.O
      cfg.center_on_BBprime cfg.center_on_CCprime
  exact hP.trans hO.symm

/-- I tre punti d'intersezione dei lati corrispondenti sono collineari. -/
def Collinear (cfg : Data G hJoin hMeet) : Prop :=
  ∃ axis : G.Line,
    G.Inc (X cfg) axis ∧
    G.Inc (Y cfg) axis ∧
    G.Inc (Z cfg) axis

end DesarguesConfiguration

namespace ProjectiveIncidence

/--
Proprietà di Desargues nella forma prospettiva-da-un-punto:
se due triangoli sono prospettivi da O, le intersezioni dei lati
corrispondenti sono collineari.
-/
def DesarguesTheorem
    (G : ProjectiveIncidence.{u, v}) : Prop :=
  ∀ (hJoin : G.JoinExists) (hMeet : G.MeetExists),
    ∀ cfg : DesarguesConfiguration.Data G hJoin hMeet,
      DesarguesConfiguration.Collinear cfg

/--
Enunciato-obiettivo di Hessenberg nella forma corretta:
in un piano proiettivo, la proprietà di Pappo implica quella
di Desargues. La dimostrazione sintetica resta OPEN.
-/
def PappusImpliesDesargues (G : ProjectiveIncidence.{u, v}) : Prop :=
  G.ProjectivePlane → G.PappusTheorem → G.DesarguesTheorem

/--
Applicazione esplicita dell'implicazione di Hessenberg.
Questo lemma usa l'implicazione come ipotesi: non ne dimostra
ancora la validità, che resta OPEN.
-/
theorem pappus_implies_desargues_statement
    (G : ProjectiveIncidence.{u, v})
    (hPlane : G.ProjectivePlane)
    (hPappus : G.PappusTheorem)
    (hImp : G.PappusImpliesDesargues) :
    G.DesarguesTheorem :=
  hImp hPlane hPappus

/--
Versione packaged del passaggio di Hessenberg per una struttura
PappianProjectivePlane. La dipendenza dall'implicazione resta
esplicita: questa costruzione non prova da sola Hessenberg.
-/
theorem pappianProjectivePlane_desargues
    (G : ProjectiveIncidence.{u, v})
    (P : PappianProjectivePlane G)
    (hImp : G.PappusImpliesDesargues) :
    G.DesarguesTheorem :=
  hImp P.projective P.pappus

end ProjectiveIncidence

/-!
# Hessenberg reduction: Pappus to Desargues

This module isolates the geometric construction still needed for a
synthetic proof of Hessenberg's theorem.

A reduction must turn every perspective Desargues configuration into
a Pappus configuration, and must prove that the resulting Pappus
collinearity yields the required Desargues collinearity.

No such reduction is postulated as an axiom, and no proof of
Hessenberg is claimed here.
-/

namespace HessenbergReduction

open ProjectiveIncidence

/--
The missing geometric bridge.

For each Desargues configuration, construct a Pappus configuration.
The preservation field states that collinearity of the three Pappus
intersection points implies collinearity of the three Desargues
intersection points.

This structure is a proof obligation, not an assumed instance.
-/
structure PappusReduction
    (G : ProjectiveIncidence.{u, v})
    (hJoin : G.JoinExists)
    (hMeet : G.MeetExists) where

  toPappus :
    DesarguesConfiguration.Data G hJoin hMeet →
      PappusConfiguration.Data G hJoin

  collinear_of_pappus :
    ∀ cfg : DesarguesConfiguration.Data G hJoin hMeet,
      PappusConfiguration.Collinear (toPappus cfg) hMeet →
        DesarguesConfiguration.Collinear cfg

/--
Conditional Hessenberg step.

Once the geometric reduction is constructed, Pappus collinearity
immediately supplies Desargues collinearity for every configuration.
-/
theorem desargues_of_pappus
    (G : ProjectiveIncidence.{u, v})
    (hJoin : G.JoinExists)
    (hMeet : G.MeetExists)
    (hPappus : G.PappusTheorem)
    (R : PappusReduction G hJoin hMeet) :
    ∀ cfg : DesarguesConfiguration.Data G hJoin hMeet,
      DesarguesConfiguration.Collinear cfg := by
  intro cfg
  apply R.collinear_of_pappus cfg
  exact hPappus hJoin hMeet (R.toPappus cfg)

/--
The remaining theorem-level obligation for Hessenberg in this
formalization: construct PappusReduction from the projective-plane
and Pappus hypotheses. This proposition is deliberately not proved
in this module.
-/
def HessenbergReductionObligation
    (G : ProjectiveIncidence.{u, v}) : Prop :=
  ∀ (hJoin : G.JoinExists) (hMeet : G.MeetExists),
    G.ProjectivePlane →
    G.PappusTheorem →
    Nonempty (PappusReduction G hJoin hMeet)

end HessenbergReduction


/-! =========================================================
    HESSENBERG — LEMMI AUSILIARI DI COLLINEARITÀ
========================================================= -/

/-
  Trasferimento iniziale della struttura usata nella prova AFP
  di Hessenberg: una volta fissata la retta AB, ogni punto
  collineare con A e B appartiene alla retta canonica AB.

  Questi lemmi sono dimostrati dai JoinExists/JoinUnique già
  presenti. Non assumono Pappo e non anticipano il teorema
  di Hessenberg.
-/

namespace HessenbergReduction

open ProjectiveIncidence

variable {G : ProjectiveIncidence.{u, v}}

/-- Tre punti sono collineari se appartengono a una stessa retta. -/
def Collinear3
    (A B C : G.Point) : Prop :=
  ∃ l : G.Line,
    G.Inc A l ∧ G.Inc B l ∧ G.Inc C l

/--
Se A e B sono distinti, la collinearità di A,B,C trasferisce
l'incidenza di C alla retta canonica costruita come join AB.
-/
theorem collinear3_point_on_join
    (hJoin : G.JoinExists)
    (hUnique : G.JoinUnique)
    (A B C : G.Point)
    (hAB : A ≠ B)
    (hCol : Collinear3 A B C) :
    G.Inc C (ProjectiveIncidence.joinLine G hJoin A B hAB) := by
  rcases hCol with ⟨l, hA, hB, hC⟩
  have hEq :=
    ProjectiveIncidence.joinLine_eq_of_inc
      G hJoin hUnique A B hAB l hA hB
  rw [hEq] at hC
  exact hC

/--
Versione simmetrica: la collinearità di A,B,C e la distinzione
A ≠ B permettono di trasferire anche l'incidenza di A e B
alla retta canonica AB.
-/
theorem collinear3_all_on_join
    (hJoin : G.JoinExists)
    (hUnique : G.JoinUnique)
    (A B C : G.Point)
    (hAB : A ≠ B)
    (hCol : Collinear3 A B C) :
    G.Inc A (ProjectiveIncidence.joinLine G hJoin A B hAB) ∧
    G.Inc B (ProjectiveIncidence.joinLine G hJoin A B hAB) ∧
    G.Inc C (ProjectiveIncidence.joinLine G hJoin A B hAB) := by
  rcases hCol with ⟨l, hA, hB, hC⟩
  have hEq :=
    ProjectiveIncidence.joinLine_eq_of_inc
      G hJoin hUnique A B hAB l hA hB
  rw [hEq] at hA hB hC
  exact ⟨hA, hB, hC⟩

/--
Lemma di unicità della retta: se A,B,C sono collineari,
A ≠ B e B ≠ C, allora le rette canoniche AB e BC coincidono.
Corrisponde ai lemmi `col_line_eq_1/2` della formalizzazione AFP.
-/
theorem collinear3_join_eq
    (hJoin : G.JoinExists)
    (hUnique : G.JoinUnique)
    (A B C : G.Point)
    (hAB : A ≠ B)
    (hBC : B ≠ C)
    (hCol : Collinear3 A B C) :
    ProjectiveIncidence.joinLine G hJoin A B hAB =
      ProjectiveIncidence.joinLine G hJoin B C hBC := by
  have hC :=
    collinear3_point_on_join
      hJoin hUnique A B C hAB hCol
  exact
    (ProjectiveIncidence.joinLine_eq_of_inc
      G hJoin hUnique B C hBC
      (ProjectiveIncidence.joinLine G hJoin A B hAB)
      (ProjectiveIncidence.joinLine_right G hJoin A B hAB)
      hC)

/--
Se A,B,C e A,B,D sono collineari, con A ≠ B,
allora B,C,D sono collineari.
È il primo lemma di propagazione della collinearità
impiegato nella prova di Hessenberg.
-/
theorem collinear3_ABC_ABD
    (hJoin : G.JoinExists)
    (hUnique : G.JoinUnique)
    (A B C D : G.Point)
    (hAB : A ≠ B)
    (hABC : Collinear3 A B C)
    (hABD : Collinear3 A B D) :
    Collinear3 B C D := by
  have hC :=
    collinear3_point_on_join
      hJoin hUnique A B C hAB hABC
  have hD :=
    collinear3_point_on_join
      hJoin hUnique A B D hAB hABD
  exact ⟨ProjectiveIncidence.joinLine G hJoin A B hAB,
    ProjectiveIncidence.joinLine_right G hJoin A B hAB,
    hC, hD⟩

/--
Se A,B,C e A,B,D sono collineari, con A ≠ B,
allora A,C,D sono collineari.
-/
theorem collinear3_ABC_ABD_left
    (hJoin : G.JoinExists)
    (hUnique : G.JoinUnique)
    (A B C D : G.Point)
    (hAB : A ≠ B)
    (hABC : Collinear3 A B C)
    (hABD : Collinear3 A B D) :
    Collinear3 A C D := by
  have hC :=
    collinear3_point_on_join
      hJoin hUnique A B C hAB hABC
  have hD :=
    collinear3_point_on_join
      hJoin hUnique A B D hAB hABD
  exact ⟨ProjectiveIncidence.joinLine G hJoin A B hAB,
    ProjectiveIncidence.joinLine_left G hJoin A B hAB,
    hC, hD⟩

end HessenbergReduction


/-! =========================================================
    HESSENBERG — ESCLUSIONE DELLE CONFIGURAZIONI DEGENERI
========================================================= -/

namespace HessenbergReduction

open ProjectiveIncidence

variable {G : ProjectiveIncidence.{u, v}}
variable {hMeet : G.MeetExists}

/--
Una conseguenza strutturale della configurazione prospettiva:
se O appartiene ad AA' e BB', se A,A' e O,B' sono coppie
distinte, e se le rette AA' e BB' sono distinte, allora
A,A',B' non possono essere collineari.

È il nucleo geometrico del primo lemma
`desargues_config_not_col_1` della prova AFP.
Le ipotesi di distinzione sono esplicite: non vengono nascoste
dentro una nozione informale di configurazione.
-/
theorem not_collinear_A_Aprime_Bprime
    (hJoin : G.JoinExists)
    (hUnique : G.JoinUnique)
    (A Aprime B Bprime O : G.Point)
    (hAA' : A ≠ Aprime)
    (hOB' : O ≠ Bprime)
    (hBB' : B ≠ Bprime)
    (hO_AA' :
      G.Inc O
        (ProjectiveIncidence.joinLine G hJoin A Aprime hAA'))
    (hO_BB' :
      G.Inc O
        (ProjectiveIncidence.joinLine G hJoin B Bprime hBB'))
    (hLines :
      ProjectiveIncidence.joinLine G hJoin A Aprime hAA' ≠
      ProjectiveIncidence.joinLine G hJoin B Bprime hBB')
    : ¬ Collinear3 A Aprime Bprime := by
  intro hCol
  have hBprimeAA' :=
    collinear3_point_on_join
      hJoin hUnique A Aprime Bprime hAA' hCol
  let lOB := ProjectiveIncidence.joinLine G hJoin O Bprime hOB'
  have hAA_eq_lOB :
      ProjectiveIncidence.joinLine G hJoin A Aprime hAA' = lOB := by
    exact ProjectiveIncidence.joinLine_eq_of_inc
      G hJoin hUnique O Bprime hOB'
      (ProjectiveIncidence.joinLine G hJoin A Aprime hAA')
      hO_AA' hBprimeAA'
  have hBprimeBB' :
      G.Inc Bprime
        (ProjectiveIncidence.joinLine G hJoin B Bprime hBB') :=
    ProjectiveIncidence.joinLine_right G hJoin B Bprime hBB'
  have hBB_eq_lOB :
      ProjectiveIncidence.joinLine G hJoin B Bprime hBB' = lOB := by
    exact ProjectiveIncidence.joinLine_eq_of_inc
      G hJoin hUnique O Bprime hOB'
      (ProjectiveIncidence.joinLine G hJoin B Bprime hBB')
      hO_BB' hBprimeBB'
  exact hLines (hAA_eq_lOB.trans hBB_eq_lOB.symm)

/--
Versione con ipotesi di distinzione raccolte in un unico
pacchetto. La conclusione è la negazione della collinearità
di A,A',B'.
-/
theorem desargues_config_not_col_1
    (hJoin : G.JoinExists)
    (hUnique : G.JoinUnique)
    (cfg : DesarguesConfiguration.Data G hJoin hMeet)
    (hOB' : cfg.O ≠ cfg.Bprime)
    (hAA_ne_BB :
      ProjectiveIncidence.joinLine G hJoin
        cfg.A cfg.Aprime cfg.A_ne_Aprime ≠
      ProjectiveIncidence.joinLine G hJoin
        cfg.B cfg.Bprime cfg.B_ne_Bprime) :
    ¬ Collinear3 cfg.A cfg.Aprime cfg.Bprime := by
  apply not_collinear_A_Aprime_Bprime
    hJoin hUnique cfg.A cfg.Aprime cfg.B cfg.Bprime cfg.O
    cfg.A_ne_Aprime hOB' cfg.B_ne_Bprime
    cfg.center_on_AAprime cfg.center_on_BBprime hAA_ne_BB

end HessenbergReduction


namespace HessenbergReduction

open ProjectiveIncidence

variable {G : ProjectiveIncidence.{u, v}}
variable {hMeet : G.MeetExists}

/-- Rotazione ciclica del primo lemma di non-collinearità AFP. -/
theorem desargues_config_not_col_2
    (hJoin : G.JoinExists)
    (hUnique : G.JoinUnique)
    (cfg : DesarguesConfiguration.Data G hJoin hMeet)
    (hOC' : cfg.O ≠ cfg.Cprime)
    (hBB_ne_CC :
      ProjectiveIncidence.joinLine G hJoin
        cfg.B cfg.Bprime cfg.B_ne_Bprime ≠
      ProjectiveIncidence.joinLine G hJoin
        cfg.C cfg.Cprime cfg.C_ne_Cprime) :
    ¬ Collinear3 cfg.B cfg.Bprime cfg.Cprime := by
  apply not_collinear_A_Aprime_Bprime
    hJoin hUnique cfg.B cfg.Bprime cfg.C cfg.Cprime cfg.O
    cfg.B_ne_Bprime hOC' cfg.C_ne_Cprime
    cfg.center_on_BBprime cfg.center_on_CCprime hBB_ne_CC

/-- Rotazione opposta del primo lemma di non-collinearità AFP. -/
theorem desargues_config_not_col_3
    (hJoin : G.JoinExists)
    (hUnique : G.JoinUnique)
    (cfg : DesarguesConfiguration.Data G hJoin hMeet)
    (hOB' : cfg.O ≠ cfg.Bprime)
    (hCC_ne_BB :
      ProjectiveIncidence.joinLine G hJoin
        cfg.C cfg.Cprime cfg.C_ne_Cprime ≠
      ProjectiveIncidence.joinLine G hJoin
        cfg.B cfg.Bprime cfg.B_ne_Bprime) :
    ¬ Collinear3 cfg.C cfg.Cprime cfg.Bprime := by
  apply not_collinear_A_Aprime_Bprime
    hJoin hUnique cfg.C cfg.Cprime cfg.B cfg.Bprime cfg.O
    cfg.C_ne_Cprime hOB' cfg.B_ne_Bprime
    cfg.center_on_CCprime cfg.center_on_BBprime hCC_ne_BB

end HessenbergReduction


/-! =========================================================
    HESSENBERG — TELA AUSILIARIA AFP (Q, E, X, F)
========================================================= -/

/-
  Traduzione fedele della costruzione ausiliaria del lemma_1
  di Bordg (AFP, Projective_Geometry/Pappus_Desargues).

  Q = AB ∩ B'C'
  E = AC ∩ OQ
  X₀ = AC' ∩ OB
  F = A'C' ∩ OQ

  Le disuguaglianze fra rette necessarie a definire le intersezioni
  sono esplicite. Questa tela non assume le tre conclusioni di Pappo
  e non dichiara ancora dimostrato il passaggio di Hessenberg.
-/

namespace HessenbergReduction

open ProjectiveIncidence

variable {G : ProjectiveIncidence.{u, v}}
variable {hJoin : G.JoinExists}
variable {hMeet : G.MeetExists}

namespace AFPFrame

variable (cfg : DesarguesConfiguration.Data G hJoin hMeet)

noncomputable abbrev ABLine : G.Line :=
  ProjectiveIncidence.joinLine G hJoin cfg.A cfg.B cfg.A_ne_B

noncomputable abbrev ACLine : G.Line :=
  ProjectiveIncidence.joinLine G hJoin cfg.A cfg.C cfg.A_ne_C

noncomputable abbrev AprimeCprimeLine : G.Line :=
  ProjectiveIncidence.joinLine G hJoin cfg.Aprime cfg.Cprime cfg.Aprime_ne_Cprime

noncomputable abbrev ACprimeLine (hA_ne_Cprime : cfg.A ≠ cfg.Cprime) : G.Line :=
  ProjectiveIncidence.joinLine G hJoin cfg.A cfg.Cprime hA_ne_Cprime

noncomputable abbrev BprimeCprimeLine : G.Line :=
  ProjectiveIncidence.joinLine G hJoin cfg.Bprime cfg.Cprime cfg.Bprime_ne_Cprime

noncomputable abbrev OBLine (hO_ne_B : cfg.O ≠ cfg.B) : G.Line :=
  ProjectiveIncidence.joinLine G hJoin cfg.O cfg.B hO_ne_B

/-- Primo punto ausiliario della costruzione AFP: Q = AB ∩ B'C'. -/
noncomputable def Q
    (hAB_BpCp : ABLine cfg ≠ BprimeCprimeLine cfg) : G.Point :=
  ProjectiveIncidence.meetPoint G hMeet
    (ABLine cfg) (BprimeCprimeLine cfg) hAB_BpCp

/-- Retta OQ, definita quando O e Q sono distinti. -/
noncomputable def OQLine
    (hAB_BpCp : ABLine cfg ≠ BprimeCprimeLine cfg)
    (hOQ : cfg.O ≠ Q cfg hAB_BpCp) : G.Line :=
  ProjectiveIncidence.joinLine G hJoin cfg.O
    (Q cfg hAB_BpCp) hOQ

/--
Ipotesi di non-degenerazione esattamente necessarie per costruire
E, X₀ e F dopo aver definito Q. Non vengono dedotte dalla sola
struttura DesarguesConfiguration.Data.
-/
structure Nondegenerate
    (hAB_BpCp : ABLine cfg ≠ BprimeCprimeLine cfg)
    (hO_ne_B : cfg.O ≠ cfg.B)
    (hA_ne_Cprime : cfg.A ≠ cfg.Cprime) where
  O_ne_Q : cfg.O ≠ Q cfg hAB_BpCp
  AC_ne_OQ :
    ACLine cfg ≠ OQLine cfg hAB_BpCp O_ne_Q
  ACprime_ne_OB :
    ACprimeLine cfg hA_ne_Cprime ≠ OBLine cfg hO_ne_B
  AprimeCprime_ne_OQ :
    AprimeCprimeLine cfg ≠ OQLine cfg hAB_BpCp O_ne_Q

/-- E = AC ∩ OQ. -/
noncomputable def E
    (hAB_BpCp : ABLine cfg ≠ BprimeCprimeLine cfg)
    (hO_ne_B : cfg.O ≠ cfg.B)
    (hA_ne_Cprime : cfg.A ≠ cfg.Cprime)
    (hFrame : Nondegenerate cfg hAB_BpCp hO_ne_B hA_ne_Cprime) : G.Point :=
  ProjectiveIncidence.meetPoint G hMeet
    (ACLine cfg)
    (OQLine cfg hAB_BpCp hFrame.O_ne_Q)
    hFrame.AC_ne_OQ

/-- X₀ = AC' ∩ OB (non è il punto X della configurazione di Desargues). -/
noncomputable def X₀
    (hAB_BpCp : ABLine cfg ≠ BprimeCprimeLine cfg)
    (hO_ne_B : cfg.O ≠ cfg.B)
    (hA_ne_Cprime : cfg.A ≠ cfg.Cprime)
    (hFrame : Nondegenerate cfg hAB_BpCp hO_ne_B hA_ne_Cprime) : G.Point :=
  ProjectiveIncidence.meetPoint G hMeet
    (ACprimeLine cfg hA_ne_Cprime) (OBLine cfg hO_ne_B) hFrame.ACprime_ne_OB

/-- F = A'C' ∩ OQ. -/
noncomputable def F
    (hAB_BpCp : ABLine cfg ≠ BprimeCprimeLine cfg)
    (hO_ne_B : cfg.O ≠ cfg.B)
    (hA_ne_Cprime : cfg.A ≠ cfg.Cprime)
    (hFrame : Nondegenerate cfg hAB_BpCp hO_ne_B hA_ne_Cprime) : G.Point :=
  ProjectiveIncidence.meetPoint G hMeet
    (AprimeCprimeLine cfg)
    (OQLine cfg hAB_BpCp hFrame.O_ne_Q)
    hFrame.AprimeCprime_ne_OQ

/-- Q appartiene ad AB. -/
theorem Q_on_AB
    (hAB_BpCp : ABLine cfg ≠ BprimeCprimeLine cfg) :
    G.Inc (Q cfg hAB_BpCp) (ABLine cfg) :=
  ProjectiveIncidence.meetPoint_left G hMeet _ _ hAB_BpCp

/-- Q appartiene a B'C'. -/
theorem Q_on_BprimeCprime
    (hAB_BpCp : ABLine cfg ≠ BprimeCprimeLine cfg) :
    G.Inc (Q cfg hAB_BpCp) (BprimeCprimeLine cfg) :=
  ProjectiveIncidence.meetPoint_right G hMeet _ _ hAB_BpCp

/-- E appartiene ad AC. -/
theorem E_on_AC
    (hAB_BpCp : ABLine cfg ≠ BprimeCprimeLine cfg)
    (hO_ne_B : cfg.O ≠ cfg.B)
    (hA_ne_Cprime : cfg.A ≠ cfg.Cprime)
    (hFrame : Nondegenerate cfg hAB_BpCp hO_ne_B hA_ne_Cprime) :
    G.Inc (E cfg hAB_BpCp hO_ne_B hA_ne_Cprime hFrame) (ACLine cfg) :=
  ProjectiveIncidence.meetPoint_left G hMeet _ _ hFrame.AC_ne_OQ

/-- E appartiene a OQ. -/
theorem E_on_OQ
    (hAB_BpCp : ABLine cfg ≠ BprimeCprimeLine cfg)
    (hO_ne_B : cfg.O ≠ cfg.B)
    (hA_ne_Cprime : cfg.A ≠ cfg.Cprime)
    (hFrame : Nondegenerate cfg hAB_BpCp hO_ne_B hA_ne_Cprime) :
    G.Inc (E cfg hAB_BpCp hO_ne_B hA_ne_Cprime hFrame)
      (OQLine cfg hAB_BpCp hFrame.O_ne_Q) :=
  ProjectiveIncidence.meetPoint_right G hMeet _ _ hFrame.AC_ne_OQ

/-- X₀ appartiene ad AC'. -/
theorem X₀_on_ACprime
    (hAB_BpCp : ABLine cfg ≠ BprimeCprimeLine cfg)
    (hO_ne_B : cfg.O ≠ cfg.B)
    (hA_ne_Cprime : cfg.A ≠ cfg.Cprime)
    (hFrame : Nondegenerate cfg hAB_BpCp hO_ne_B hA_ne_Cprime) :
    G.Inc (X₀ cfg hAB_BpCp hO_ne_B hA_ne_Cprime hFrame) (ACprimeLine cfg hA_ne_Cprime) :=
  ProjectiveIncidence.meetPoint_left G hMeet _ _ hFrame.ACprime_ne_OB

/-- X₀ appartiene a OB. -/
theorem X₀_on_OB
    (hAB_BpCp : ABLine cfg ≠ BprimeCprimeLine cfg)
    (hO_ne_B : cfg.O ≠ cfg.B)
    (hA_ne_Cprime : cfg.A ≠ cfg.Cprime)
    (hFrame : Nondegenerate cfg hAB_BpCp hO_ne_B hA_ne_Cprime) :
    G.Inc (X₀ cfg hAB_BpCp hO_ne_B hA_ne_Cprime hFrame) (OBLine cfg hO_ne_B) :=
  ProjectiveIncidence.meetPoint_right G hMeet _ _ hFrame.ACprime_ne_OB

/-- F appartiene ad A'C'. -/
theorem F_on_AprimeCprime
    (hAB_BpCp : ABLine cfg ≠ BprimeCprimeLine cfg)
    (hO_ne_B : cfg.O ≠ cfg.B)
    (hA_ne_Cprime : cfg.A ≠ cfg.Cprime)
    (hFrame : Nondegenerate cfg hAB_BpCp hO_ne_B hA_ne_Cprime) :
    G.Inc (F cfg hAB_BpCp hO_ne_B hA_ne_Cprime hFrame) (AprimeCprimeLine cfg) :=
  ProjectiveIncidence.meetPoint_left G hMeet _ _ hFrame.AprimeCprime_ne_OQ

/-- F appartiene a OQ. -/
theorem F_on_OQ
    (hAB_BpCp : ABLine cfg ≠ BprimeCprimeLine cfg)
    (hO_ne_B : cfg.O ≠ cfg.B)
    (hA_ne_Cprime : cfg.A ≠ cfg.Cprime)
    (hFrame : Nondegenerate cfg hAB_BpCp hO_ne_B hA_ne_Cprime) :
    G.Inc (F cfg hAB_BpCp hO_ne_B hA_ne_Cprime hFrame)
      (OQLine cfg hAB_BpCp hFrame.O_ne_Q) :=
  ProjectiveIncidence.meetPoint_right G hMeet _ _ hFrame.AprimeCprime_ne_OQ

end AFPFrame

end HessenbergReduction


/-! =========================================================
    PAPPO — FORMULAZIONE INCIDENZIALE AFP (CASO PROPRIO)
========================================================= -/

/--
Forma incidenziale di Pappo usata da Bordg (AFP), limitata al caso
proprio: i sei vertici sono quelli di PappusBase e i tre punti
P,Q,R appartengono alle rispettive coppie di rette trasversali.
La distinzione delle rette è esplicita, così i tre punti canonici
sono intersezioni ben definite.
-/
namespace PappusConfiguration

variable {G : ProjectiveIncidence.{u, v}}
variable {hJoin : G.JoinExists}

structure Pappus2Data where
  base : PappusBase G
  P : G.Point
  Q : G.Point
  R : G.Point
  ABprime_ne_AprimeB :
    base.ABprimeLine hJoin ≠ base.AprimeBLine hJoin
  ACprime_ne_AprimeC :
    base.ACprimeLine hJoin ≠ base.AprimeCLine hJoin
  BCprime_ne_BprimeC :
    base.BCprimeLine hJoin ≠ base.BprimeCLine hJoin
  P_on_ABprime : G.Inc P (base.ABprimeLine hJoin)
  P_on_AprimeB : G.Inc P (base.AprimeBLine hJoin)
  Q_on_ACprime : G.Inc Q (base.ACprimeLine hJoin)
  Q_on_AprimeC : G.Inc Q (base.AprimeCLine hJoin)
  R_on_BCprime : G.Inc R (base.BCprimeLine hJoin)
  R_on_BprimeC : G.Inc R (base.BprimeCLine hJoin)

/--
Da Pappus nella formulazione canonica segue la formulazione
incidenziale propria: i punti P,Q,R non devono essere scelti
come meetPoint, perché l'unicità dell'intersezione li identifica
con i tre punti canonici X,Y,Z.
-/
theorem pappus2_collinear
    (hMeet : G.MeetExists)
    (hMeetUnique : G.MeetUnique)
    (hPappus : G.PappusTheorem)
    (cfg : Pappus2Data (G := G) (hJoin := hJoin)) :
    ∃ axis : G.Line,
      G.Inc cfg.P axis ∧
      G.Inc cfg.Q axis ∧
      G.Inc cfg.R axis := by
  let canonical : PappusConfiguration.Data G hJoin :=
    ⟨cfg.base, cfg.ABprime_ne_AprimeB,
      cfg.ACprime_ne_AprimeC, cfg.BCprime_ne_BprimeC⟩
  have hP :
      cfg.P = PappusConfiguration.X canonical hMeet :=
    ProjectiveIncidence.meetPoint_eq_of_inc
      G hMeet hMeetUnique
      (cfg.base.ABprimeLine hJoin)
      (cfg.base.AprimeBLine hJoin)
      cfg.ABprime_ne_AprimeB
      cfg.P cfg.P_on_ABprime cfg.P_on_AprimeB
  have hQ :
      cfg.Q = PappusConfiguration.Y canonical hMeet :=
    ProjectiveIncidence.meetPoint_eq_of_inc
      G hMeet hMeetUnique
      (cfg.base.ACprimeLine hJoin)
      (cfg.base.AprimeCLine hJoin)
      cfg.ACprime_ne_AprimeC
      cfg.Q cfg.Q_on_ACprime cfg.Q_on_AprimeC
  have hR :
      cfg.R = PappusConfiguration.Z canonical hMeet :=
    ProjectiveIncidence.meetPoint_eq_of_inc
      G hMeet hMeetUnique
      (cfg.base.BCprimeLine hJoin)
      (cfg.base.BprimeCLine hJoin)
      cfg.BCprime_ne_BprimeC
      cfg.R cfg.R_on_BCprime cfg.R_on_BprimeC
  rcases hPappus hJoin hMeet canonical with
    ⟨axis, hX, hY, hZ⟩
  refine ⟨axis, ?_, ?_, ?_⟩
  · rw [hP]
    exact hX
  · rw [hQ]
    exact hY
  · rw [hR]
    exact hZ

end PappusConfiguration


/-! =========================================================
    HESSENBERG — PRIMA APPLICAZIONE DI PAPPO
========================================================= -/

namespace HessenbergReduction

variable {G : ProjectiveIncidence.{u, v}}
variable {hJoin : G.JoinExists}
variable {hMeet : G.MeetExists}

/--
Dati per la prima applicazione di Pappo nella costruzione AFP.

La corrispondenza dei sei vertici è:
  (A,B,C,A',B',C') = (C,C',O,Q,B,A).

I tre punti di Pappo corrispondono rispettivamente a:
  P = Z = BC ∩ B'C',
  Q = E = AC ∩ OQ,
  R = X₀ = AC' ∩ OB.

La struttura esplicita ciò che deve ancora essere costruito dalla
configurazione di Desargues: la base di Pappo, le sue incidenze e
le identificazioni dei punti. Non assume la collinearità cercata.
-/
structure FirstPappusFrame
    (cfg : DesarguesConfiguration.Data G hJoin hMeet)
    (hAB_BpCp : AFPFrame.ABLine cfg ≠ AFPFrame.BprimeCprimeLine cfg)
    (hO_ne_B : cfg.O ≠ cfg.B)
    (hA_ne_Cprime : cfg.A ≠ cfg.Cprime)
    (hFrame : AFPFrame.Nondegenerate cfg hAB_BpCp hO_ne_B hA_ne_Cprime) where
  pappus : PappusConfiguration.Pappus2Data (G := G) (hJoin := hJoin)
  vertex_A : pappus.base.A = cfg.C
  vertex_B : pappus.base.B = cfg.Cprime
  vertex_C : pappus.base.C = cfg.O
  vertex_Aprime : pappus.base.Aprime = AFPFrame.Q cfg hAB_BpCp
  vertex_Bprime : pappus.base.Bprime = cfg.B
  vertex_Cprime : pappus.base.Cprime = cfg.A
  joinUnique : G.JoinUnique


/--
L'identificazione P = Z è dedotta dalle incidenze:
Q e C' appartengono alla retta B'C', quindi la retta Q C'
coincide con B'C' per unicità della congiungente.
-/
theorem first_frame_point_Z
    (hMeetUnique : G.MeetUnique)
    (app : FirstPappusFrame cfg hAB_BpCp hO_ne_B hA_ne_Cprime hFrame) :
    app.pappus.P = DesarguesConfiguration.Z cfg := by
  have hQ_ne_Cprime : AFPFrame.Q cfg hAB_BpCp ≠ cfg.Cprime := by
    simpa [app.vertex_Aprime, app.vertex_B] using
      app.pappus.base.B_ne_Aprime.symm
  have hQC_line :
      ProjectiveIncidence.joinLine G hJoin
        (AFPFrame.Q cfg hAB_BpCp) cfg.Cprime hQ_ne_Cprime =
      AFPFrame.BprimeCprimeLine cfg := by
    apply ProjectiveIncidence.joinLine_eq_of_inc
      G hJoin app.joinUnique
      (AFPFrame.Q cfg hAB_BpCp) cfg.Cprime hQ_ne_Cprime
      (AFPFrame.BprimeCprimeLine cfg)
    · exact AFPFrame.Q_on_BprimeCprime cfg hAB_BpCp
    · exact ProjectiveIncidence.joinLine_right G hJoin
        cfg.Bprime cfg.Cprime cfg.Bprime_ne_Cprime
  have hP_BC :
      G.Inc app.pappus.P
        (ProjectiveIncidence.joinLine G hJoin
          cfg.B cfg.C cfg.B_ne_C) := by
    have hP := app.pappus.P_on_ABprime
    have hLine :
        app.pappus.base.ABprimeLine hJoin =
          ProjectiveIncidence.joinLine G hJoin
            cfg.B cfg.C cfg.B_ne_C := by
      apply ProjectiveIncidence.joinLine_eq_of_inc
        G hJoin app.joinUnique cfg.B cfg.C cfg.B_ne_C
        (app.pappus.base.ABprimeLine hJoin)
      · simpa [PappusBase.ABprimeLine, app.vertex_A,
          app.vertex_Bprime] using
          (PappusBase.ABprimeLine_right app.pappus.base hJoin)
      · simpa [PappusBase.ABprimeLine, app.vertex_A,
          app.vertex_Bprime] using
          (PappusBase.ABprimeLine_left app.pappus.base hJoin)
    rw [hLine] at hP
    exact hP
  have hP_BpCp :
      G.Inc app.pappus.P (AFPFrame.BprimeCprimeLine cfg) := by
    have hP := app.pappus.P_on_AprimeB
    have hLine :
        app.pappus.base.AprimeBLine hJoin =
          AFPFrame.BprimeCprimeLine cfg := by
      simpa [PappusBase.AprimeBLine, app.vertex_Aprime,
        app.vertex_B, AFPFrame.BprimeCprimeLine] using hQC_line
    rw [hLine] at hP
    exact hP
  exact ProjectiveIncidence.meetPoint_eq_of_inc
    G hMeet hMeetUnique
    (ProjectiveIncidence.joinLine G hJoin cfg.B cfg.C cfg.B_ne_C)
    (AFPFrame.BprimeCprimeLine cfg)
    cfg.BC_ne_BprimeCprime
    app.pappus.P hP_BC hP_BpCp

 /--
L'identificazione Q_P = E è dedotta dalle incidenze e
dall'unicità delle rette AC e OQ.
-/
theorem first_frame_point_E
    (hMeetUnique : G.MeetUnique)
    (app : FirstPappusFrame cfg hAB_BpCp hO_ne_B hA_ne_Cprime hFrame) :
    app.pappus.Q =
      AFPFrame.E cfg hAB_BpCp hO_ne_B hA_ne_Cprime hFrame := by
  have hAC_line :
      app.pappus.base.ACprimeLine hJoin = AFPFrame.ACLine cfg := by
    apply ProjectiveIncidence.joinLine_eq_of_inc
      G hJoin app.joinUnique cfg.A cfg.C cfg.A_ne_C
      (app.pappus.base.ACprimeLine hJoin)
    · simpa [PappusBase.ACprimeLine, app.vertex_A,
        app.vertex_Cprime] using
        (PappusBase.ACprimeLine_right app.pappus.base hJoin)
    · simpa [PappusBase.ACprimeLine, app.vertex_A,
        app.vertex_Cprime] using
        (PappusBase.ACprimeLine_left app.pappus.base hJoin)
  have hOQ_line :
      app.pappus.base.AprimeCLine hJoin =
        AFPFrame.OQLine cfg hAB_BpCp hFrame.O_ne_Q := by
    apply ProjectiveIncidence.joinLine_eq_of_inc
      G hJoin app.joinUnique cfg.O (AFPFrame.Q cfg hAB_BpCp)
      hFrame.O_ne_Q
      (app.pappus.base.AprimeCLine hJoin)
    · simpa [PappusBase.AprimeCLine, app.vertex_Aprime,
        app.vertex_C] using
        (PappusBase.AprimeCLine_right app.pappus.base hJoin)
    · simpa [PappusBase.AprimeCLine, app.vertex_Aprime,
        app.vertex_C] using
        (PappusBase.AprimeCLine_left app.pappus.base hJoin)
  have hQ_AC :
      G.Inc app.pappus.Q (AFPFrame.ACLine cfg) := by
    rw [← hAC_line]
    exact app.pappus.Q_on_ACprime
  have hQ_OQ :
      G.Inc app.pappus.Q
        (AFPFrame.OQLine cfg hAB_BpCp hFrame.O_ne_Q) := by
    rw [← hOQ_line]
    exact app.pappus.Q_on_AprimeC
  exact ProjectiveIncidence.meetPoint_eq_of_inc
    G hMeet hMeetUnique
    (AFPFrame.ACLine cfg)
    (AFPFrame.OQLine cfg hAB_BpCp hFrame.O_ne_Q)
    hFrame.AC_ne_OQ
    app.pappus.Q hQ_AC hQ_OQ

/--
L'identificazione R_P = X₀ è dedotta dalle incidenze e
dall'unicità delle rette AC' e OB.
-/
theorem first_frame_point_X0
    (hMeetUnique : G.MeetUnique)
    (app : FirstPappusFrame cfg hAB_BpCp hO_ne_B hA_ne_Cprime hFrame) :
    app.pappus.R =
      AFPFrame.X₀ cfg hAB_BpCp hO_ne_B hA_ne_Cprime hFrame := by
  have hACprime_line :
      app.pappus.base.BCprimeLine hJoin =
        AFPFrame.ACprimeLine cfg hA_ne_Cprime := by
    apply ProjectiveIncidence.joinLine_eq_of_inc
      G hJoin app.joinUnique cfg.A cfg.Cprime hA_ne_Cprime
      (app.pappus.base.BCprimeLine hJoin)
    · simpa [PappusBase.BCprimeLine, app.vertex_B,
        app.vertex_Cprime] using
        (PappusBase.BCprimeLine_right app.pappus.base hJoin)
    · simpa [PappusBase.BCprimeLine, app.vertex_B,
        app.vertex_Cprime] using
        (PappusBase.BCprimeLine_left app.pappus.base hJoin)
  have hOB_line :
      app.pappus.base.BprimeCLine hJoin =
        AFPFrame.OBLine cfg hO_ne_B := by
    apply ProjectiveIncidence.joinLine_eq_of_inc
      G hJoin app.joinUnique cfg.O cfg.B hO_ne_B.symm
      (app.pappus.base.BprimeCLine hJoin)
    · simpa [PappusBase.BprimeCLine, app.vertex_Bprime,
        app.vertex_C] using
        (PappusBase.BprimeCLine_right app.pappus.base hJoin)
    · simpa [PappusBase.BprimeCLine, app.vertex_Bprime,
        app.vertex_C] using
        (PappusBase.BprimeCLine_left app.pappus.base hJoin)
  have hR_ACprime :
      G.Inc app.pappus.R (AFPFrame.ACprimeLine cfg hA_ne_Cprime) := by
    rw [← hACprime_line]
    exact app.pappus.R_on_BCprime
  have hR_OB :
      G.Inc app.pappus.R (AFPFrame.OBLine cfg hO_ne_B) := by
    rw [← hOB_line]
    exact app.pappus.R_on_BprimeC
  exact ProjectiveIncidence.meetPoint_eq_of_inc
    G hMeet hMeetUnique
    (AFPFrame.ACprimeLine cfg hA_ne_Cprime)
    (AFPFrame.OBLine cfg hO_ne_B)
    hFrame.ACprime_ne_OB
    app.pappus.R hR_ACprime hR_OB

/--
Prima applicazione di Pappo della prova di Hessenberg:
Z, X₀ ed E sono collineari (l'ordine dei punti è irrilevante).
La costruzione del dato FirstPappusFrame resta un obbligo geometrico
esplicito e non viene dedotta automaticamente dalla configurazione.
-/
theorem first_pappus_application
    (hMeetUnique : G.MeetUnique)
    (hPappus : G.PappusTheorem)
    (cfg : DesarguesConfiguration.Data G hJoin hMeet)
    (hAB_BpCp : AFPFrame.ABLine cfg ≠ AFPFrame.BprimeCprimeLine cfg)
    (hO_ne_B : cfg.O ≠ cfg.B)
    (hA_ne_Cprime : cfg.A ≠ cfg.Cprime)
    (hFrame : AFPFrame.Nondegenerate cfg hAB_BpCp hO_ne_B hA_ne_Cprime)
    (app : FirstPappusFrame cfg hAB_BpCp hO_ne_B hA_ne_Cprime hFrame) :
    ∃ axis : G.Line,
      G.Inc (DesarguesConfiguration.Z cfg) axis ∧
      G.Inc (AFPFrame.X₀ cfg hAB_BpCp hO_ne_B hA_ne_Cprime hFrame) axis ∧
      G.Inc (AFPFrame.E cfg hAB_BpCp hO_ne_B hA_ne_Cprime hFrame) axis := by
  obtain ⟨axis, hM, hE, hX0⟩ :=
    PappusConfiguration.pappus2_collinear hMeet hMeetUnique hPappus app.pappus
  refine ⟨axis, ?_, ?_, ?_⟩
  · rw [first_frame_point_Z hMeetUnique app]
    exact hM
  · rw [first_frame_point_X0 hMeetUnique app]
    exact hX0
  · rw [first_frame_point_E hMeetUnique app]
    exact hE

end HessenbergReduction
