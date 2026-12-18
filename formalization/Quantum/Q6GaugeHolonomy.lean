import Mathlib

namespace Q6Gauge

abbrev Vertex := Fin 6 → Bool
abbrev Coordinate := Fin 6

def flipVertex (v : Vertex) (i : Coordinate) : Vertex :=
  fun j => if j = i then !v j else v j

theorem flipVertex_involutive (v : Vertex) (i : Coordinate) :
    flipVertex (flipVertex v i) i = v := by
  funext k
  by_cases h : k = i
  · subst k
    simp [flipVertex]
  · simp [flipVertex, h]

theorem flipVertex_comm (v : Vertex) (i j : Coordinate) :
    flipVertex (flipVertex v i) j =
      flipVertex (flipVertex v j) i := by
  funext k
  by_cases hki : k = i
  · subst k
    by_cases hij : i = j
    · subst j
      simp [flipVertex]
    · simp [flipVertex, hij, Ne.symm hij]
  · by_cases hkj : k = j
    · subst k
      by_cases hij : i = j
      · subst j
        simp [flipVertex]
      · simp [flipVertex, hij, Ne.symm hij]
    · have hik : i ≠ k := fun h => hki h.symm
      have hjk : j ≠ k := fun h => hkj h.symm
      simp [flipVertex, hki, hkj, hik, hjk]

abbrev Connection (G : Type*) := Vertex → Coordinate → G
abbrev GaugeField (G : Type*) := Vertex → G

def gaugeTransform {G : Type*} [Group G]
    (g : GaugeField G) (U : Connection G) : Connection G :=
  fun v i => g v * U v i * (g (flipVertex v i))⁻¹

def plaquetteHolonomy {G : Type*} [Group G]
    (U : Connection G) (v : Vertex)
    (i j : Coordinate) : G :=
  U v i *
    U (flipVertex v i) j *
    (U (flipVertex v j) i)⁻¹ *
    (U v j)⁻¹

theorem plaquette_gauge_covariance
    (G : Type*) [Group G]
    (g : GaugeField G)
    (U : Connection G)
    (v : Vertex)
    (i j : Coordinate) :
    plaquetteHolonomy (gaugeTransform g U) v i j =
      g v * plaquetteHolonomy U v i j * (g v)⁻¹ := by
  unfold plaquetteHolonomy gaugeTransform
  rw [flipVertex_comm]
  group

def IsFlat {G : Type*} [Group G]
    (U : Connection G) : Prop :=
  ∀ (v : Vertex) (i j : Coordinate),
    i ≠ j → plaquetteHolonomy U v i j = 1

theorem flat_gauge_invariant
    (G : Type*) [Group G]
    (g : GaugeField G)
    (U : Connection G)
    (hflat : IsFlat U) :
    IsFlat (gaugeTransform g U) := by
  intro v i j hij
  rw [plaquette_gauge_covariance]
  rw [hflat v i j hij]
  simp

/-- A class function is invariant under conjugation. -/
def IsConjugationInvariant
    (G : Type*) [Group G]
    (α : Type*)
    (F : G → α) : Prop :=
  ∀ a x : G, F (a * x * a⁻¹) = F x

/-- Class functions of plaquette holonomy are gauge-invariant. -/
theorem gauge_observable_invariant
    (G : Type*) [Group G]
    (α : Type*)
    (F : G → α)
    (hF : IsConjugationInvariant G α F)
    (g : GaugeField G)
    (U : Connection G)
    (v : Vertex)
    (i j : Coordinate) :
    F (plaquetteHolonomy (gaugeTransform g U) v i j) =
      F (plaquetteHolonomy U v i j) := by
  rw [plaquette_gauge_covariance]
  exact hF (g v) (plaquetteHolonomy U v i j)

end Q6Gauge
