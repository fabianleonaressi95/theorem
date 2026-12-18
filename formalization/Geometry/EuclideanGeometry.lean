import Mathlib

noncomputable section

/-!
  EUCLIDEAN GEOMETRY — FIRST CONSTRUCTIONS

  This file is self-contained for Lean Web:
  it imports Mathlib but does not import MetricSpace
  or the projective-incidence development.

  Points are vectors in the real Euclidean plane.
  Lines are affine lines through two distinct points.
  Circles are metric loci at a fixed radius.
-/

namespace EuclideanGeometry

/-- Points of the real Euclidean plane. -/
abbrev Point := EuclideanSpace ℝ (Fin 2)

/-- Euclidean distance, defined from the norm. -/
def distance (p q : Point) : ℝ :=
  ‖p - q‖

/-- The affine line through two distinct points. -/
def line (p q : Point) (_h : p ≠ q) : Set Point :=
  {x | ∃ t : ℝ, x = p + t • (q - p)}

/-- The first defining point belongs to its line. -/
theorem left_mem_line (p q : Point) (h : p ≠ q) :
    p ∈ line p q h := by
  refine ⟨0, ?_⟩
  simp [line]

/-- The second defining point belongs to its line. -/
theorem right_mem_line (p q : Point) (h : p ≠ q) :
    q ∈ line p q h := by
  refine ⟨1, ?_⟩
  simp [line]

/-- A circle is the locus of points at a fixed distance from its centre. -/
def circle (center : Point) (radius : ℝ) : Set Point :=
  {x | distance center x = radius}

/-- Membership in a zero-radius circle forces equality with its centre. -/
theorem mem_zero_circle_iff (center x : Point) :
    x ∈ circle center 0 ↔ x = center := by
  constructor
  · intro hx
    change distance center x = 0 at hx
    unfold distance at hx
    have hzero : center - x = 0 := norm_eq_zero.mp hx
    exact sub_eq_zero.mp hzero
  · intro h
    subst x
    simp [circle, distance]

/-- The centre belongs to a circle exactly when its radius is zero. -/
theorem center_mem_circle_iff (center : Point) (radius : ℝ) :
    center ∈ circle center radius ↔ radius = 0 := by
  change ‖center - center‖ = radius ↔ radius = 0
  rw [sub_self, norm_zero]
  exact eq_comm

/-- Orthogonality of two directions based at the same point. -/
def perpendicular (o p q : Point) : Prop :=
  inner ℝ (p - o) (q - o) = 0

/-- Perpendicularity is symmetric in the two directions. -/
theorem perpendicular_symm (o p q : Point) :
    perpendicular o p q ↔ perpendicular o q p := by
  unfold perpendicular
  rw [real_inner_comm]

/-- A point on a circle has nonnegative radius. -/
theorem radius_nonneg_of_mem
    (center x : Point) (radius : ℝ)
    (hx : x ∈ circle center radius) :
    0 ≤ radius := by
  change distance center x = radius at hx
  rw [← hx]
  exact norm_nonneg _

end EuclideanGeometry
