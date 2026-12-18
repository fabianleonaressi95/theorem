import Mathlib

noncomputable section

/-!
  METRIC FOUNDATION
  Primo livello: struttura metrica indipendente.

  Non assumiamo MetricSpace come struttura di partenza.
  Definiamo esplicitamente i quattro requisiti metrici
  e dimostriamo che il piano euclideo li soddisfa.

  Gli strumenti algebrici e la norma sono forniti da Mathlib.
-/

namespace MetricFoundation

/-- Assiomi espliciti di una distanza su un insieme di punti. -/
structure MetricAxioms (P : Type*) where
  d : P → P → ℝ
  nonneg : ∀ p q, 0 ≤ d p q
  zero_iff : ∀ p q, d p q = 0 ↔ p = q
  symm : ∀ p q, d p q = d q p
  triangle : ∀ p q r, d p r ≤ d p q + d q r

namespace MetricAxioms

variable {P : Type*} (M : MetricAxioms P)

/-- La distanza di un punto da sé stesso è zero. -/
theorem self_distance (p : P) : M.d p p = 0 :=
  (M.zero_iff p p).2 rfl

/-- Due punti distinti hanno distanza strettamente positiva. -/
theorem positive_of_ne {p q : P} (h : p ≠ q) :
    0 < M.d p q := by
  have hn := M.nonneg p q
  have hz : M.d p q ≠ 0 := by
    intro hz
    exact h ((M.zero_iff p q).1 hz)
  exact lt_of_le_of_ne hn (Ne.symm hz)

/-- Disuguaglianza triangolare nella forma inversa. -/
theorem reverse_triangle (p q r : P) :
    M.d p q - M.d p r ≤ M.d r q := by
  have h := M.triangle p r q
  linarith

end MetricAxioms

/-- Spazio dei punti del piano euclideo. -/
abbrev Point := EuclideanSpace ℝ (Fin 2)

/-- Distanza euclidea costruita dalla norma. -/
def euclideanDistance (p q : Point) : ℝ :=
  ‖p - q‖

/-- Il piano euclideo soddisfa i quattro assiomi metrici. -/
def euclideanMetric : MetricAxioms Point where
  d := euclideanDistance
  nonneg := by
    intro p q
    exact norm_nonneg (p - q)
  zero_iff := by
    intro p q
    constructor
    · intro h
      have hz : p - q = 0 := norm_eq_zero.mp h
      exact sub_eq_zero.mp hz
    · intro h
      subst q
      simp [euclideanDistance]
  symm := by
    intro p q
    change ‖p - q‖ = ‖q - p‖
    rw [show p - q = -(q - p) by abel]
    exact norm_neg _
  triangle := by
    intro p q r
    unfold euclideanDistance
    calc
      ‖p - r‖ = ‖(p - q) + (q - r)‖ := by
        congr 1
        abel
      _ ≤ ‖p - q‖ + ‖q - r‖ :=
        norm_add_le _ _

/-- Distanza nulla implica uguaglianza dei punti. -/
theorem euclidean_distance_zero_iff (p q : Point) :
    euclideanDistance p q = 0 ↔ p = q :=
  euclideanMetric.zero_iff p q

/-- Simmetria della distanza euclidea. -/
theorem euclidean_distance_symm (p q : Point) :
    euclideanDistance p q = euclideanDistance q p :=
  euclideanMetric.symm p q

/-- Disuguaglianza triangolare euclidea. -/
theorem euclidean_triangle (p q r : Point) :
    euclideanDistance p r ≤
      euclideanDistance p q + euclideanDistance q r :=
  euclideanMetric.triangle p q r

end MetricFoundation
