import Mathlib

universe u v

/-!
# INCIDENCE GEOMETRY
## Axiomatic system, finite countermodel and duality
-/

/-! ============================================================
    PART I — ABSTRACT GEOMETRY
    ============================================================ -/

/-- Primitive universe of geometric objects. -/
axiom U : Type u

/-- Primitive predicate identifying points. -/
axiom Point : U → Prop

/-- Carrier of geometric points. -/
abbrev PointCarrier := {x : U // Point x}

/-! AX-POINT-001: at least one point exists. -/

axiom AX_POINT_001 :
  ∃ p : U, Point p

/-! AX-INCIDENCE-001: at least two distinct points exist. -/

axiom AX_INCIDENCE_001 :
  ∃ p q : PointCarrier, p.1 ≠ q.1

/-! AX-INCIDENCE-002:
    Two distinct points determine exactly one line.
-/

axiom AX_INCIDENCE_002
    (Line : U → Prop)
    (Incident : U → U → Prop) :
    ∀ p q : PointCarrier,
      p.1 ≠ q.1 →
      ∃ l : U,
        Line l ∧
        Incident p.1 l ∧
        Incident q.1 l ∧
        ∀ m : U,
          (Line m ∧
           Incident p.1 m ∧
           Incident q.1 m) →
          m = l

/-! AX-INCIDENCE-003:
    There exist three non-collinear points.
-/

axiom AX_INCIDENCE_003
    (Line : U → Prop)
    (Incident : U → U → Prop) :
    ∃ p q r : PointCarrier,
      p.1 ≠ q.1 ∧
      q.1 ≠ r.1 ∧
      p.1 ≠ r.1 ∧
      ∀ l : U,
        Line l →
        ¬ (Incident p.1 l ∧
           Incident q.1 l ∧
           Incident r.1 l)

/-! AX-INCIDENCE-004:
    Every line contains at least two distinct points.
-/

axiom AX_INCIDENCE_004
    (Line : U → Prop)
    (Incident : U → U → Prop) :
    ∀ l : U,
      Line l →
      ∃ p q : PointCarrier,
        p.1 ≠ q.1 ∧
        Incident p.1 l ∧
        Incident q.1 l


/-! ============================================================
    PART II — FINITE COUNTERMODEL
    ============================================================ -/

namespace IncidenceCountermodel

abbrev MCarrier := Fin 7

def MPoint (x : MCarrier) : Prop :=
  x.val < 3

instance (x : MCarrier) : Decidable (MPoint x) := by
  unfold MPoint
  infer_instance

abbrev MPointCarrier := {x : MCarrier // MPoint x}

instance : Fintype MPointCarrier := inferInstance

def MLine (x : MCarrier) : Prop :=
  2 < x.val

instance (x : MCarrier) : Decidable (MLine x) := by
  unfold MLine
  infer_instance

def MIncident (p l : MCarrier) : Prop :=
  (p.val = 0 ∧ l.val = 3) ∨
  (p.val = 1 ∧ l.val = 3) ∨
  (p.val = 1 ∧ l.val = 4) ∨
  (p.val = 2 ∧ l.val = 4) ∨
  (p.val = 0 ∧ l.val = 5) ∨
  (p.val = 2 ∧ l.val = 5)

instance (p l : MCarrier) :
    Decidable (MIncident p l) := by
  unfold MIncident
  infer_instance

/-! MODEL-001 -/

theorem model_001 :
    ∃ p q : MPointCarrier,
      p.1 ≠ q.1 := by
  exact
    ⟨⟨0, by decide⟩,
     ⟨1, by decide⟩,
     by decide⟩

/-! MODEL-002 -/

theorem model_002 :
    ∀ p q : MPointCarrier,
      p.1 ≠ q.1 →
      ∃ l : MCarrier,
        MLine l ∧
        MIncident p.1 l ∧
        MIncident q.1 l ∧
        ∀ m : MCarrier,
          (MLine m ∧
           MIncident p.1 m ∧
           MIncident q.1 m) →
          m = l := by
  classical
  decide

/-! MODEL-003 -/

theorem model_003 :
    ∃ p q r : MPointCarrier,
      p.1 ≠ q.1 ∧
      q.1 ≠ r.1 ∧
      p.1 ≠ r.1 ∧
      ∀ l : MCarrier,
        MLine l →
        ¬ (MIncident p.1 l ∧
           MIncident q.1 l ∧
           MIncident r.1 l) := by
  exact
    ⟨⟨0, by decide⟩,
     ⟨1, by decide⟩,
     ⟨2, by decide⟩,
     by decide⟩

/-! MODEL-004 fails -/

theorem model_004_fails :
    ∃ l : MCarrier,
      MLine l ∧
      ¬ (∃ p q : MPointCarrier,
        p.1 ≠ q.1 ∧
        MIncident p.1 l ∧
        MIncident q.1 l) := by
  classical
  decide

end IncidenceCountermodel


/-! ============================================================
    PART III — FORMAL INDEPENDENCE CERTIFICATE
    ============================================================ -/

structure IncidenceGeometry where
  Obj : Type v
  Point : Obj → Prop
  Line : Obj → Prop
  Incident : Obj → Obj → Prop

def GeometryPointCarrier (G : IncidenceGeometry) :=
  {x : G.Obj // G.Point x}

def IncidenceAxiom001 (G : IncidenceGeometry) : Prop :=
  ∃ p q : GeometryPointCarrier G,
    p.1 ≠ q.1

def IncidenceAxiom002 (G : IncidenceGeometry) : Prop :=
  ∀ p q : GeometryPointCarrier G,
    p.1 ≠ q.1 →
    ∃ l : G.Obj,
      G.Line l ∧
      G.Incident p.1 l ∧
      G.Incident q.1 l ∧
      ∀ m : G.Obj,
        (G.Line m ∧
         G.Incident p.1 m ∧
         G.Incident q.1 m) →
        m = l

def IncidenceAxiom003 (G : IncidenceGeometry) : Prop :=
  ∃ p q r : GeometryPointCarrier G,
    p.1 ≠ q.1 ∧
    q.1 ≠ r.1 ∧
    p.1 ≠ r.1 ∧
    ∀ l : G.Obj,
      G.Line l →
      ¬ (G.Incident p.1 l ∧
         G.Incident q.1 l ∧
         G.Incident r.1 l)

def IncidenceAxiom004 (G : IncidenceGeometry) : Prop :=
  ∀ l : G.Obj,
    G.Line l →
    ∃ p q : GeometryPointCarrier G,
      p.1 ≠ q.1 ∧
      G.Incident p.1 l ∧
      G.Incident q.1 l

/-! AX-INCIDENCE-005:
    Every line has at least one point outside it.
-/

def IncidenceAxiom005 (G : IncidenceGeometry) : Prop :=
  ∀ l : G.Obj,
    G.Line l →
    ∃ p : GeometryPointCarrier G,
      ¬ G.Incident p.1 l

def finiteGeometry : IncidenceGeometry where
  Obj := IncidenceCountermodel.MCarrier
  Point := IncidenceCountermodel.MPoint
  Line := IncidenceCountermodel.MLine
  Incident := IncidenceCountermodel.MIncident

theorem finiteGeometry_satisfies_001 :
    IncidenceAxiom001 finiteGeometry := by
  exact IncidenceCountermodel.model_001

theorem finiteGeometry_satisfies_002 :
    IncidenceAxiom002 finiteGeometry := by
  exact IncidenceCountermodel.model_002

theorem finiteGeometry_satisfies_003 :
    IncidenceAxiom003 finiteGeometry := by
  exact IncidenceCountermodel.model_003

theorem finiteGeometry_refutes_004 :
    ¬ IncidenceAxiom004 finiteGeometry := by
  intro h004
  obtain ⟨l, hl, h_empty⟩ :=
    IncidenceCountermodel.model_004_fails
  obtain ⟨p, q, hpq, hpi, hqi⟩ :=
    h004 l hl
  exact h_empty ⟨p, q, hpq, hpi, hqi⟩

/-- Every line in the finite model has an external point.
    For the empty line this holds vacuously at the incidence level. -/
theorem finiteGeometry_satisfies_005 :
    IncidenceAxiom005 finiteGeometry := by
  intro l hl
  change 2 < l.val at hl
  have hlt : l.val < 7 := l.isLt
  interval_cases hval : l.val
  · omega
  · omega
  · omega
  · exact ⟨⟨2, by decide⟩, by
      simp [IncidenceCountermodel.MIncident, hval]⟩
  · exact ⟨⟨0, by decide⟩, by
      simp [IncidenceCountermodel.MIncident, hval]⟩
  · exact ⟨⟨1, by decide⟩, by
      simp [IncidenceCountermodel.MIncident, hval]⟩
  · exact ⟨⟨0, by decide⟩, by
      simp [IncidenceCountermodel.MIncident, hval]⟩

theorem AX_INCIDENCE_004_independent_of_001_002_003 :
    IncidenceAxiom001 finiteGeometry ∧
    IncidenceAxiom002 finiteGeometry ∧
    IncidenceAxiom003 finiteGeometry ∧
    ¬ IncidenceAxiom004 finiteGeometry := by
  exact
    ⟨finiteGeometry_satisfies_001,
     finiteGeometry_satisfies_002,
     finiteGeometry_satisfies_003,
     finiteGeometry_refutes_004⟩


/-! ============================================================
    PART IV — EXPLICIT COUNTEREXAMPLE
    ============================================================ -/

namespace IncidenceIndependence

abbrev LineSix : IncidenceCountermodel.MCarrier := 6

theorem finiteGeometry_line_six :
    IncidenceCountermodel.MLine LineSix := by
  decide

theorem finiteGeometry_line_six_empty :
    ∀ p : IncidenceCountermodel.MPointCarrier,
      ¬ IncidenceCountermodel.MIncident p.1 LineSix := by
  intro p
  unfold IncidenceCountermodel.MIncident
  simp

theorem finiteGeometry_line_six_refutes_004 :
    ¬ (∃ p q : GeometryPointCarrier finiteGeometry,
        p.1 ≠ q.1 ∧
        finiteGeometry.Incident p.1 LineSix ∧
        finiteGeometry.Incident q.1 LineSix) := by
  rintro ⟨p, q, hpq, hpi, hqi⟩
  exact finiteGeometry_line_six_empty p hpi

theorem semantic_non_entailment_004 :
    ¬ (IncidenceAxiom001 finiteGeometry ∧
       IncidenceAxiom002 finiteGeometry ∧
       IncidenceAxiom003 finiteGeometry →
       IncidenceAxiom004 finiteGeometry) := by
  intro h
  exact finiteGeometry_refutes_004
    (h ⟨finiteGeometry_satisfies_001,
        finiteGeometry_satisfies_002,
        finiteGeometry_satisfies_003⟩)

end IncidenceIndependence



/-! ============================================================
    PART V — DUAL INCIDENCE GEOMETRY
    ============================================================ -/

namespace IncidenceDuality

open IncidenceCountermodel

abbrev DualPointCarrier :=
  {x : MCarrier // MLine x}

def dualGeometry : IncidenceGeometry where
  Obj := MCarrier
  Point := MLine
  Line := MPoint
  Incident := fun p l => MIncident l p

/-- At least two distinct dual points exist. -/
theorem dual_satisfies_001 :
    IncidenceAxiom001 dualGeometry := by
  change ∃ p q : DualPointCarrier, p.1 ≠ q.1
  exact
    ⟨⟨3, by decide⟩,
     ⟨4, by decide⟩,
     by decide⟩

/-- The dual geometry fails unique line determination. -/
theorem dual_refutes_002 :
    ¬ IncidenceAxiom002 dualGeometry := by
  change ¬
    (∀ p q : DualPointCarrier,
      p.1 ≠ q.1 →
      ∃ l : MCarrier,
        MPoint l ∧
        MIncident l p.1 ∧
        MIncident l q.1 ∧
        ∀ m : MCarrier,
          (MPoint m ∧
           MIncident m p.1 ∧
           MIncident m q.1) →
          m = l)
  intro h
  have h34 : (3 : MCarrier) ≠ 6 := by decide
  obtain ⟨l, hl, hleft, hright, hunique⟩ :=
    h ⟨3, by decide⟩ ⟨6, by decide⟩ h34
  have hfalse : ¬ MIncident l 6 := by
    intro hi
    simp [MIncident] at hi
  exact hfalse hright


theorem dual_satisfies_003 :
    IncidenceAxiom003 dualGeometry := by
  change
    ∃ p q r : DualPointCarrier,
      p.1 ≠ q.1 ∧
      q.1 ≠ r.1 ∧
      p.1 ≠ r.1 ∧
      ∀ l : MCarrier,
        MPoint l →
        ¬ (MIncident l p.1 ∧
           MIncident l q.1 ∧
           MIncident l r.1)
  refine
    ⟨⟨3, by decide⟩,
     ⟨4, by decide⟩,
     ⟨5, by decide⟩,
     ?_⟩
  constructor
  · decide
  constructor
  · decide
  constructor
  · decide
  · intro l hl h
    simp [MIncident] at h
    omega


/-- Every dual line contains two distinct dual points. -/
theorem dual_satisfies_004 :
    IncidenceAxiom004 dualGeometry := by
  change
    ∀ l : MCarrier,
      MPoint l →
      ∃ p q : DualPointCarrier,
        p.1 ≠ q.1 ∧
        MIncident l p.1 ∧
        MIncident l q.1
  intro l hl
  have hlval : l.val < 3 := hl
  interval_cases hval : l.val
  · refine
      ⟨⟨3, by decide⟩,
       ⟨5, by decide⟩,
       ?_, ?_, ?_⟩
    · decide
    · simp [MIncident, hval]
    · simp [MIncident, hval]
  · refine
      ⟨⟨3, by decide⟩,
       ⟨4, by decide⟩,
       ?_, ?_, ?_⟩
    · decide
    · simp [MIncident, hval]
    · simp [MIncident, hval]
  · refine
      ⟨⟨4, by decide⟩,
       ⟨5, by decide⟩,
       ?_, ?_, ?_⟩
    · decide
    · simp [MIncident, hval]
    · simp [MIncident, hval]

/-- Combined certificate for the dual geometry. -/
theorem duality_certificate :
    IncidenceAxiom001 dualGeometry ∧
    ¬ IncidenceAxiom002 dualGeometry ∧
    IncidenceAxiom003 dualGeometry ∧
    IncidenceAxiom004 dualGeometry := by
  exact
    ⟨dual_satisfies_001,
     dual_refutes_002,
     dual_satisfies_003,
     dual_satisfies_004⟩

end IncidenceDuality


/-! ============================================================
    PART VI — DUALITY AS AN INVOLUTION
    ============================================================ -/

namespace IncidenceDuality

/-- Generic dualization: exchange points and lines,
    and reverse the incidence relation. -/
def dualize (G : IncidenceGeometry) : IncidenceGeometry where
  Obj := G.Obj
  Point := G.Line
  Line := G.Point
  Incident := fun p l => G.Incident l p

/-- Applying duality twice restores the original geometry. -/
theorem dualize_involutive (G : IncidenceGeometry) :
    dualize (dualize G) = G := by
  cases G
  rfl

/-- The finite dual geometry is the dualization
    of the original finite geometry. -/
theorem finite_dual_is_dualize :
    dualGeometry = dualize finiteGeometry := by
  rfl

/-- The dual of the dual finite geometry is the original. -/
theorem finite_duality_involutive :
    dualize dualGeometry = finiteGeometry := by
  rw [finite_dual_is_dualize]
  exact dualize_involutive finiteGeometry

/-- The original and dual certificates coexist. -/
theorem original_and_dual_certificates :
    (IncidenceAxiom001 finiteGeometry ∧
     IncidenceAxiom002 finiteGeometry ∧
     IncidenceAxiom003 finiteGeometry ∧
     ¬ IncidenceAxiom004 finiteGeometry) ∧
    (IncidenceAxiom001 dualGeometry ∧
     ¬ IncidenceAxiom002 dualGeometry ∧
     IncidenceAxiom003 dualGeometry ∧
     IncidenceAxiom004 dualGeometry) := by
  exact
    ⟨AX_INCIDENCE_004_independent_of_001_002_003,
     duality_certificate⟩

end IncidenceDuality

/-! ============================================================
    PART VII — FORMAL AXIOM DEPENDENCY AUDIT
    ============================================================ -/

namespace IncidenceAudit

/-- Audit record for the original finite geometry. -/
structure OriginalModelCertificate : Prop where
  axiom001 : IncidenceAxiom001 finiteGeometry
  axiom002 : IncidenceAxiom002 finiteGeometry
  axiom003 : IncidenceAxiom003 finiteGeometry
  not_axiom004 : ¬ IncidenceAxiom004 finiteGeometry
  axiom005 : IncidenceAxiom005 finiteGeometry

/-- Audit record for the dual finite geometry. -/
structure DualModelCertificate : Prop where
  axiom001 : IncidenceAxiom001 IncidenceDuality.dualGeometry
  not_axiom002 :
    ¬ IncidenceAxiom002 IncidenceDuality.dualGeometry
  axiom003 : IncidenceAxiom003 IncidenceDuality.dualGeometry
  axiom004 : IncidenceAxiom004 IncidenceDuality.dualGeometry

/-- The original model provides its complete certificate. -/
theorem original_model_certificate :
    OriginalModelCertificate := by
  exact
    ⟨finiteGeometry_satisfies_001,
     finiteGeometry_satisfies_002,
     finiteGeometry_satisfies_003,
     finiteGeometry_refutes_004,
     finiteGeometry_satisfies_005⟩

/-- The dual model provides its complete certificate. -/
theorem dual_model_certificate :
    DualModelCertificate := by
  exact
    ⟨IncidenceDuality.dual_satisfies_001,
     IncidenceDuality.dual_refutes_002,
     IncidenceDuality.dual_satisfies_003,
     IncidenceDuality.dual_satisfies_004⟩

/-- Axiom 004 is not implied by axioms 001, 002 and 003. -/
theorem axiom004_not_implied :
    ¬ (IncidenceAxiom001 finiteGeometry ∧
       IncidenceAxiom002 finiteGeometry ∧
       IncidenceAxiom003 finiteGeometry →
       IncidenceAxiom004 finiteGeometry) := by
  exact IncidenceIndependence.semantic_non_entailment_004

/-- Axiom 002 is not implied by axioms 001, 003 and 004. -/
theorem axiom002_not_implied :
    ¬ (IncidenceAxiom001 IncidenceDuality.dualGeometry ∧
       IncidenceAxiom003 IncidenceDuality.dualGeometry ∧
       IncidenceAxiom004 IncidenceDuality.dualGeometry →
       IncidenceAxiom002 IncidenceDuality.dualGeometry) := by
  intro h
  exact IncidenceDuality.dual_refutes_002
    (h ⟨IncidenceDuality.dual_satisfies_001,
        IncidenceDuality.dual_satisfies_003,
        IncidenceDuality.dual_satisfies_004⟩)

/-- The duality operation is involutive. -/
theorem duality_is_involutive :
    ∀ G : IncidenceGeometry,
      IncidenceDuality.dualize
        (IncidenceDuality.dualize G) = G := by
  intro G
  exact IncidenceDuality.dualize_involutive G

/-- Master audit: both models and both non-entailment results. -/
theorem master_audit_certificate :
    OriginalModelCertificate ∧
    DualModelCertificate ∧
    (∀ G : IncidenceGeometry,
      IncidenceDuality.dualize
        (IncidenceDuality.dualize G) = G) ∧
    (¬ (IncidenceAxiom001 finiteGeometry ∧
        IncidenceAxiom002 finiteGeometry ∧
        IncidenceAxiom003 finiteGeometry →
        IncidenceAxiom004 finiteGeometry)) ∧
    (¬ (IncidenceAxiom001 IncidenceDuality.dualGeometry ∧
        IncidenceAxiom003 IncidenceDuality.dualGeometry ∧
        IncidenceAxiom004 IncidenceDuality.dualGeometry →
        IncidenceAxiom002 IncidenceDuality.dualGeometry)) := by
  exact
    ⟨original_model_certificate,
     dual_model_certificate,
     duality_is_involutive,
     axiom004_not_implied,
     axiom002_not_implied⟩

end IncidenceAudit
