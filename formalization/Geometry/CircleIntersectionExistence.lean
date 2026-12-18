import Mathlib

noncomputable section

namespace CircleIntersectionExistence

abbrev Point := Fin 2 → ℝ

def point (x y : ℝ) : Point := ![x, y]

def distSq (p q : Point) : ℝ :=
  (p 0 - q 0) ^ 2 + (p 1 - q 1) ^ 2

def circleSq (c : Point) (r : ℝ) : Set Point :=
  {p | distSq p c = r ^ 2}

def origin : Point := point 0 0

def centerOnAxis (d : ℝ) : Point := point d 0

def intersectionX (d r₁ r₂ : ℝ) : ℝ :=
  (d ^ 2 + r₁ ^ 2 - r₂ ^ 2) / (2 * d)

def intersectionYSq (d r₁ r₂ : ℝ) : ℝ :=
  r₁ ^ 2 - intersectionX d r₁ r₂ ^ 2

theorem first_circle_identity (d r₁ r₂ : ℝ) :
    intersectionX d r₁ r₂ ^ 2 +
      intersectionYSq d r₁ r₂ = r₁ ^ 2 := by
  unfold intersectionYSq
  ring

theorem second_circle_identity
    (d r₁ r₂ : ℝ) (hd : d ≠ 0) :
    (intersectionX d r₁ r₂ - d) ^ 2 +
      intersectionYSq d r₁ r₂ = r₂ ^ 2 := by
  let x := intersectionX d r₁ r₂
  have hx :
      2 * d * x = d ^ 2 + r₁ ^ 2 - r₂ ^ 2 := by
    dsimp [x, intersectionX]
    field_simp
  change (x - d) ^ 2 + (r₁ ^ 2 - x ^ 2) = r₂ ^ 2
  nlinarith [hx]

theorem intersectionYSq_pos
    (d r₁ r₂ : ℝ)
    (hd : 0 < d)
    (houter : d < r₁ + r₂)
    (hinner : |r₁ - r₂| < d) :
    0 < intersectionYSq d r₁ r₂ := by
  have hdne : d ≠ 0 := ne_of_gt hd
  have habs := abs_lt.mp hinner
  have hleft : -d < r₁ - r₂ := habs.1
  have hright : r₁ - r₂ < d := habs.2
  have houterSq : d ^ 2 < (r₁ + r₂) ^ 2 := by
    nlinarith
  have hinnerSq : (r₁ - r₂) ^ 2 < d ^ 2 := by
    nlinarith
  have h₁ : 0 < (r₁ + r₂) ^ 2 - d ^ 2 := by
    linarith
  have h₂ : 0 < d ^ 2 - (r₁ - r₂) ^ 2 := by
    linarith
  have hfactor :
      4 * d ^ 2 * intersectionYSq d r₁ r₂ =
        ((r₁ + r₂) ^ 2 - d ^ 2) *
          (d ^ 2 - (r₁ - r₂) ^ 2) := by
    unfold intersectionYSq intersectionX
    rw [div_pow]
    field_simp
    ring
  have hp :
      0 <
        ((r₁ + r₂) ^ 2 - d ^ 2) *
        (d ^ 2 - (r₁ - r₂) ^ 2) :=
    mul_pos h₁ h₂
  rw [← hfactor] at hp
  have hc : 0 < 4 * d ^ 2 := by
    positivity
  have hdiv :
      0 < (4 * d ^ 2 * intersectionYSq d r₁ r₂) /
        (4 * d ^ 2) :=
    div_pos hp hc
  have hcancel :
      (4 * d ^ 2 * intersectionYSq d r₁ r₂) /
        (4 * d ^ 2) = intersectionYSq d r₁ r₂ := by
    field_simp
  rw [hcancel] at hdiv
  exact hdiv

def upperIntersection (d r₁ r₂ : ℝ) : Point :=
  point (intersectionX d r₁ r₂)
    (Real.sqrt (intersectionYSq d r₁ r₂))

def lowerIntersection (d r₁ r₂ : ℝ) : Point :=
  point (intersectionX d r₁ r₂)
    (-Real.sqrt (intersectionYSq d r₁ r₂))

theorem upper_mem_first
    (d r₁ r₂ : ℝ)
    (h : 0 ≤ intersectionYSq d r₁ r₂) :
    upperIntersection d r₁ r₂ ∈ circleSq origin r₁ := by
  change distSq (upperIntersection d r₁ r₂) origin = r₁ ^ 2
  simp [distSq, upperIntersection, point, origin,
    Real.sq_sqrt h, first_circle_identity]

theorem upper_mem_second
    (d r₁ r₂ : ℝ)
    (hd : d ≠ 0)
    (h : 0 ≤ intersectionYSq d r₁ r₂) :
    upperIntersection d r₁ r₂ ∈
      circleSq (centerOnAxis d) r₂ := by
  change distSq (upperIntersection d r₁ r₂)
    (centerOnAxis d) = r₂ ^ 2
  simp [distSq, upperIntersection, point, centerOnAxis,
    Real.sq_sqrt h, second_circle_identity d r₁ r₂ hd]

theorem lower_mem_first
    (d r₁ r₂ : ℝ)
    (h : 0 ≤ intersectionYSq d r₁ r₂) :
    lowerIntersection d r₁ r₂ ∈ circleSq origin r₁ := by
  change distSq (lowerIntersection d r₁ r₂) origin = r₁ ^ 2
  simp [distSq, lowerIntersection, point, origin,
    Real.sq_sqrt h, first_circle_identity]

theorem lower_mem_second
    (d r₁ r₂ : ℝ)
    (hd : d ≠ 0)
    (h : 0 ≤ intersectionYSq d r₁ r₂) :
    lowerIntersection d r₁ r₂ ∈
      circleSq (centerOnAxis d) r₂ := by
  change distSq (lowerIntersection d r₁ r₂)
    (centerOnAxis d) = r₂ ^ 2
  simp [distSq, lowerIntersection, point, centerOnAxis,
    Real.sq_sqrt h, second_circle_identity d r₁ r₂ hd]

theorem intersections_distinct
    (d r₁ r₂ : ℝ)
    (h : 0 < intersectionYSq d r₁ r₂) :
    upperIntersection d r₁ r₂ ≠ lowerIntersection d r₁ r₂ := by
  intro heq
  have hy := congrFun heq 1
  simp [upperIntersection, lowerIntersection, point] at hy
  have hs : 0 < Real.sqrt (intersectionYSq d r₁ r₂) :=
    Real.sqrt_pos.2 h
  linarith

end CircleIntersectionExistence
