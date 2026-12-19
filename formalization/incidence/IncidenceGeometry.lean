import Mathlib

universe u

/-!
# Finite independence certificates for incidence geometry

The axiom system is kept in one canonical namespace.  A2 is split into
existence (A2e) and uniqueness (A2u), with A2 their conjunction.
A5 is the omission axiom and is not used as a name for uniqueness.
-/

/-! ## 1. General incidence structures -/

structure IncidenceGeometry where
  Obj : Type u
  Point : Obj → Prop
  Line : Obj → Prop
  Incident : Obj → Obj → Prop

namespace IncidenceGeometry

variable (G : IncidenceGeometry)

abbrev PointCarrier := {x : G.Obj // G.Point x}
abbrev LineCarrier := {x : G.Obj // G.Line x}

/-- A1: at least two distinct points exist. -/
def IncidenceAxiom001 : Prop :=
  ∃ p q : G.PointCarrier, p.1 ≠ q.1

/-- A2e: every pair of distinct points has a common line. -/
def IncidenceAxiom002e : Prop :=
  ∀ p q : G.PointCarrier,
    p.1 ≠ q.1 →
    ∃ l : G.LineCarrier,
      G.Incident p.1 l.1 ∧ G.Incident q.1 l.1

/-- A2u: a pair of distinct points has at most one common line. -/
def IncidenceAxiom002u : Prop :=
  ∀ p q : G.PointCarrier,
    p.1 ≠ q.1 →
    ∀ l m : G.LineCarrier,
      G.Incident p.1 l.1 →
      G.Incident q.1 l.1 →
      G.Incident p.1 m.1 →
      G.Incident q.1 m.1 →
      l.1 = m.1

/-- A2: existence and uniqueness of the common line. -/
def IncidenceAxiom002 : Prop :=
  IncidenceAxiom002e G ∧ IncidenceAxiom002u G

/-- A3: three distinct points are not all incident with any one line. -/
def IncidenceAxiom003 : Prop :=
  ∃ p q r : G.PointCarrier,
    p.1 ≠ q.1 ∧
    q.1 ≠ r.1 ∧
    p.1 ≠ r.1 ∧
    ∀ l : G.LineCarrier,
      ¬ (G.Incident p.1 l.1 ∧
         G.Incident q.1 l.1 ∧
         G.Incident r.1 l.1)

/-- A4: every line contains at least two distinct points. -/
def IncidenceAxiom004 : Prop :=
  ∀ l : G.LineCarrier,
    ∃ p q : G.PointCarrier,
      p.1 ≠ q.1 ∧
      G.Incident p.1 l.1 ∧
      G.Incident q.1 l.1

/-- A5: every line omits at least one point. -/
def IncidenceAxiom005 : Prop :=
  ∀ l : G.LineCarrier,
    ∃ p : G.PointCarrier, ¬ G.Incident p.1 l.1

/-- A3 implies A1. -/
theorem A3_implies_A1
    (h3 : IncidenceAxiom003 G) :
    IncidenceAxiom001 G := by
  obtain ⟨p, q, r, hpq, hqr, hpr, hn⟩ := h3
  exact ⟨p, q, hpq⟩

/-- A3 implies A5: a line cannot contain all three A3 witnesses. -/
theorem A3_implies_A5
    (h3 : IncidenceAxiom003 G) :
    IncidenceAxiom005 G := by
  classical
  intro l
  obtain ⟨p, q, r, hpq, hqr, hpr, hn⟩ := h3
  by_contra h
  have hp : G.Incident p.1 l.1 := by
    by_contra hp'
    exact h ⟨p, hp'⟩
  have hq : G.Incident q.1 l.1 := by
    by_contra hq'
    exact h ⟨q, hq'⟩
  have hr : G.Incident r.1 l.1 := by
    by_contra hr'
    exact h ⟨r, hr'⟩
  exact hn l ⟨hp, hq, hr⟩

end IncidenceGeometry

/-! ## 2. Seven-object model NP: A2e holds, A2u fails -/

namespace NPModel

abbrev C := Fin 7

def Pt (x : C) : Prop := x.val < 3
def Ln (x : C) : Prop := 2 < x.val

instance (x : C) : Decidable (Pt x) := by
  unfold Pt
  infer_instance

instance (x : C) : Decidable (Ln x) := by
  unfold Ln
  infer_instance

def incB (p l : C) : Bool :=
  match p.val, l.val with
  | 0, 3 | 1, 3
  | 0, 4 | 1, 4
  | 1, 5 | 2, 5
  | 0, 6 | 2, 6 => true
  | _, _ => false

def Inc (p l : C) : Prop := incB p l = true

instance (p l : C) : Decidable (Inc p l) := by
  unfold Inc
  infer_instance

abbrev PtC := {x : C // Pt x}

theorem np001 : ∃ p q : PtC, p.1 ≠ q.1 := by
  exact ⟨⟨0, by decide⟩, ⟨1, by decide⟩, by decide⟩

theorem np002e :
    ∀ p q : PtC, p.1 ≠ q.1 →
      ∃ l : C, Ln l ∧ Inc p.1 l ∧ Inc q.1 l := by
  decide

theorem np002u_fails :
    ¬ (∀ p q : PtC, p.1 ≠ q.1 →
      ∀ l m : C, Ln l → Ln m →
        Inc p.1 l → Inc q.1 l →
        Inc p.1 m → Inc q.1 m → l = m) := by
  decide

theorem np003 :
    ∃ p q r : PtC,
      p.1 ≠ q.1 ∧ q.1 ≠ r.1 ∧ p.1 ≠ r.1 ∧
      ∀ l : C, Ln l →
        ¬ (Inc p.1 l ∧ Inc q.1 l ∧ Inc r.1 l) := by
  exact ⟨⟨0, by decide⟩, ⟨1, by decide⟩, ⟨2, by decide⟩, by decide⟩

theorem np004 :
    ∀ l : C, Ln l →
      ∃ p q : PtC,
        p.1 ≠ q.1 ∧ Inc p.1 l ∧ Inc q.1 l := by
  decide

def geometry : IncidenceGeometry where
  Obj := C
  Point := Pt
  Line := Ln
  Incident := Inc

theorem geometry_axiom_001 :
    IncidenceGeometry.IncidenceAxiom001 geometry := np001

theorem geometry_axiom_002e :
    IncidenceGeometry.IncidenceAxiom002e geometry := by
  intro p q hpq
  obtain ⟨l, hl, hpl, hql⟩ := np002e p q hpq
  exact ⟨⟨l, hl⟩, hpl, hql⟩

theorem geometry_axiom_002u_fails :
    ¬ IncidenceGeometry.IncidenceAxiom002u geometry := by
  intro h
  apply np002u_fails
  intro p q hpq l m hl hm hpl hql hpm hqm
  exact h p q hpq ⟨l, hl⟩ ⟨m, hm⟩ hpl hql hpm hqm

theorem geometry_axiom_002_fails :
    ¬ IncidenceGeometry.IncidenceAxiom002 geometry := by
  intro h
  exact geometry_axiom_002u_fails h.2

theorem geometry_axiom_003 :
    IncidenceGeometry.IncidenceAxiom003 geometry := by
  obtain ⟨p, q, r, hpq, hqr, hpr, hn⟩ := np003
  refine ⟨p, q, r, hpq, hqr, hpr, ?_⟩
  intro l h
  exact hn l.1 l.2 h

theorem geometry_axiom_004 :
    IncidenceGeometry.IncidenceAxiom004 geometry := by
  intro l
  obtain ⟨p, q, hpq, hpl, hql⟩ := np004 l.1 l.2
  exact ⟨p, q, hpq, hpl, hql⟩

theorem geometry_axiom_005 :
    IncidenceGeometry.IncidenceAxiom005 geometry :=
  IncidenceGeometry.A3_implies_A5 geometry geometry_axiom_003

end NPModel

/-! ## 3. Three-object model N: A2e fails, A2u is vacuous -/

namespace NModel

abbrev C := Fin 3

def Pt (_x : C) : Prop := True
def Ln (_x : C) : Prop := False
def Inc (_p _l : C) : Prop := False

def geometry : IncidenceGeometry where
  Obj := C
  Point := Pt
  Line := Ln
  Incident := Inc

theorem n001 : IncidenceGeometry.IncidenceAxiom001 geometry := by
  exact ⟨⟨0, trivial⟩, ⟨1, trivial⟩, by decide⟩

theorem n002e_fails :
    ¬ IncidenceGeometry.IncidenceAxiom002e geometry := by
  intro h
  have hp : IncidenceGeometry.PointCarrier geometry := ⟨0, trivial⟩
  have hq : IncidenceGeometry.PointCarrier geometry := ⟨1, trivial⟩
  have hpq : (hp : C) ≠ (hq : C) := by decide
  obtain ⟨l, hlp, hlq⟩ := h hp hq hpq
  exact l.2

theorem n002u : IncidenceGeometry.IncidenceAxiom002u geometry := by
  intro p q hpq l m
  exact False.elim l.2

theorem n003 : IncidenceGeometry.IncidenceAxiom003 geometry := by
  refine ⟨⟨0, trivial⟩, ⟨1, trivial⟩, ⟨2, trivial⟩, ?_, ?_, ?_, ?_⟩
  · decide
  · decide
  · decide
  · intro l
    exact False.elim l.2

theorem n004 : IncidenceGeometry.IncidenceAxiom004 geometry := by
  intro l
  exact False.elim l.2

theorem n005 : IncidenceGeometry.IncidenceAxiom005 geometry := by
  intro l
  exact False.elim l.2

theorem n002_fails :
    ¬ IncidenceGeometry.IncidenceAxiom002 geometry := by
  intro h
  exact n002e_fails h.1

theorem n_model_certificate :
    IncidenceGeometry.IncidenceAxiom001 geometry ∧
    ¬ IncidenceGeometry.IncidenceAxiom002e geometry ∧
    IncidenceGeometry.IncidenceAxiom002u geometry ∧
    IncidenceGeometry.IncidenceAxiom003 geometry ∧
    IncidenceGeometry.IncidenceAxiom004 geometry ∧
    IncidenceGeometry.IncidenceAxiom005 geometry := by
  exact ⟨n001, n002e_fails, n002u, n003, n004, n005⟩

end NModel

/-! ## 4. Combined audit -/

namespace IncidenceAudit

theorem np_model_certificate :
    IncidenceGeometry.IncidenceAxiom001 NPModel.geometry ∧
    IncidenceGeometry.IncidenceAxiom002e NPModel.geometry ∧
    ¬ IncidenceGeometry.IncidenceAxiom002u NPModel.geometry ∧
    IncidenceGeometry.IncidenceAxiom003 NPModel.geometry ∧
    IncidenceGeometry.IncidenceAxiom004 NPModel.geometry ∧
    IncidenceGeometry.IncidenceAxiom005 NPModel.geometry := by
  exact ⟨NPModel.geometry_axiom_001,
    NPModel.geometry_axiom_002e,
    NPModel.geometry_axiom_002u_fails,
    NPModel.geometry_axiom_003,
    NPModel.geometry_axiom_004,
    NPModel.geometry_axiom_005⟩

theorem n_model_certificate :
    IncidenceGeometry.IncidenceAxiom001 NModel.geometry ∧
    ¬ IncidenceGeometry.IncidenceAxiom002e NModel.geometry ∧
    IncidenceGeometry.IncidenceAxiom002u NModel.geometry ∧
    IncidenceGeometry.IncidenceAxiom003 NModel.geometry ∧
    IncidenceGeometry.IncidenceAxiom004 NModel.geometry ∧
    IncidenceGeometry.IncidenceAxiom005 NModel.geometry :=
  NModel.n_model_certificate

#print axioms np_model_certificate
#print axioms n_model_certificate

end IncidenceAudit
