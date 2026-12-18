import Mathlib

noncomputable section

namespace CircleIntersection

/-- Punti del piano euclideo. -/
abbrev Point := EuclideanSpace ℝ (Fin 2)

/-- Distanza euclidea. -/
def distance (p q : Point) : ℝ :=
  ‖p - q‖

/-- Circonferenza di centro e raggio assegnati. -/
def circle (center : Point) (radius : ℝ) : Set Point :=
  {x | distance center x = radius}

/-- Simmetria della distanza. -/
theorem distance_symm (p q : Point) :
    distance p q = distance q p := by
  unfold distance
  rw [show p - q = -(q - p) by abel]
  exact norm_neg _

/-- Disuguaglianza triangolare della distanza euclidea. -/
theorem distance_triangle (p q r : Point) :
    distance p r ≤ distance p q + distance q r := by
  unfold distance
  calc
    ‖p - r‖ = ‖(p - q) + (q - r)‖ := by
      congr 1
      abel
    _ ≤ ‖p - q‖ + ‖q - r‖ :=
      norm_add_le _ _

/-- Una circonferenza non può avere raggio negativo
    se contiene un punto. -/
theorem radius_nonneg
    (c x : Point) (r : ℝ)
    (hx : x ∈ circle c r) :
    0 ≤ r := by
  change distance c x = r at hx
  rw [← hx]
  exact norm_nonneg _

/--
  Se le circonferenze hanno un punto comune x,
  la distanza fra i centri è al massimo la somma
  dei raggi.
-/
theorem center_distance_le_sum
    (c₁ c₂ x : Point) (r₁ r₂ : ℝ)
    (h₁ : x ∈ circle c₁ r₁)
    (h₂ : x ∈ circle c₂ r₂) :
    distance c₁ c₂ ≤ r₁ + r₂ := by
  have ht := distance_triangle c₁ x c₂
  rw [h₁, distance_symm x c₂, h₂] at ht
  exact ht

/--
  Se due circonferenze si intersecano,
  il primo raggio non supera la somma
  del secondo raggio e della distanza fra i centri.
-/
theorem radius_one_le_radius_two_add_distance
    (c₁ c₂ x : Point) (r₁ r₂ : ℝ)
    (h₁ : x ∈ circle c₁ r₁)
    (h₂ : x ∈ circle c₂ r₂) :
    r₁ ≤ r₂ + distance c₁ c₂ := by
  have ht := distance_triangle c₁ c₂ x
  rw [h₁, h₂] at ht
  have hs := distance_symm c₁ c₂
  linarith

/--
  Se due circonferenze si intersecano,
  il secondo raggio non supera la somma
  del primo raggio e della distanza fra i centri.
-/
theorem radius_two_le_radius_one_add_distance
    (c₁ c₂ x : Point) (r₁ r₂ : ℝ)
    (h₁ : x ∈ circle c₁ r₁)
    (h₂ : x ∈ circle c₂ r₂) :
    r₂ ≤ r₁ + distance c₁ c₂ := by
  have ht := distance_triangle c₂ c₁ x
  rw [h₂, h₁] at ht
  have hs := distance_symm c₂ c₁
  linarith

/--
  Condizione necessaria completa:
  la distanza fra i centri è compresa fra
  la differenza assoluta e la somma dei raggi.
-/
theorem intersection_bounds
    (c₁ c₂ x : Point) (r₁ r₂ : ℝ)
    (h₁ : x ∈ circle c₁ r₁)
    (h₂ : x ∈ circle c₂ r₂) :
    |r₁ - r₂| ≤ distance c₁ c₂ ∧
    distance c₁ c₂ ≤ r₁ + r₂ := by
  constructor
  · rw [abs_le]
    constructor
    · have h := radius_two_le_radius_one_add_distance
        c₁ c₂ x r₁ r₂ h₁ h₂
      linarith
    · have h := radius_one_le_radius_two_add_distance
        c₁ c₂ x r₁ r₂ h₁ h₂
      linarith
  · exact center_distance_le_sum c₁ c₂ x r₁ r₂ h₁ h₂

/--
  Criterio di non-intersezione:
  se la distanza fra i centri supera la somma
  dei raggi, non esiste alcun punto comune.
-/
theorem disjoint_of_distance_gt_sum
    (c₁ c₂ : Point) (r₁ r₂ : ℝ)
    (h : r₁ + r₂ < distance c₁ c₂) :
    Disjoint (circle c₁ r₁) (circle c₂ r₂) := by
  rw [Set.disjoint_left]
  intro x hx₁ hx₂
  have hb := center_distance_le_sum c₁ c₂ x r₁ r₂ hx₁ hx₂
  linarith

end CircleIntersection
