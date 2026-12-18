import Mathlib

/-!
# Infinite concentric circles over an ordered field

The construction is carried out over an arbitrary linearly ordered field.
The natural numbers are used as indices; this file does not claim to derive
the natural numbers from purely geometric point axioms.
-/

namespace PointGeometry

section OrderedField

variable (K : Type*) [LinearOrderedField K]

/-- The ordered-field embedding of the natural numbers is injective. -/
theorem natCast_injective :
    Function.Injective (fun n : ℕ => (n : K)) := by
  exact Nat.cast_injective

/-- Every linearly ordered field is infinite. -/
theorem orderedField_infinite : Infinite K := by
  apply Infinite.of_injective (fun n : ℕ => (n : K))
  exact natCast_injective K

/-- The n-th positive radius, normalized by starting at radius one. -/
def circleRadius (n : ℕ) : K :=
  (n : K) + 1

/-- The circle of radius n+1 centered at the origin, defined by squared distance. -/
def concentricCircle (n : ℕ) : Set (K × K) :=
  {p | p.1 ^ 2 + p.2 ^ 2 = (circleRadius K n) ^ 2}

/-- Every circle in the family is nonempty. -/
theorem circle_nonempty (n : ℕ) :
    (concentricCircle K n).Nonempty := by
  refine ⟨(circleRadius K n, 0), ?_⟩
  change (circleRadius K n) ^ 2 + (0 : K) ^ 2 =
    (circleRadius K n) ^ 2
  ring

/-- The chosen radii are strictly positive. -/
theorem circleRadius_pos (n : ℕ) :
    0 < circleRadius K n := by
  dsimp [circleRadius]
  positivity

/-- Equal circles in this family have equal natural-number indices. -/
theorem circles_injective :
    Function.Injective (concentricCircle K) := by
  intro n m h
  have hm : (circleRadius K n, 0) ∈ concentricCircle K m := by
    rw [← h]
    change (circleRadius K n) ^ 2 + (0 : K) ^ 2 =
      (circleRadius K n) ^ 2
    ring
  change (circleRadius K n) ^ 2 + (0 : K) ^ 2 =
    (circleRadius K m) ^ 2 at hm
  have hsquare :
      (circleRadius K n) ^ 2 = (circleRadius K m) ^ 2 := by
    nlinarith [hm]
  have hfactor :
      (circleRadius K n - circleRadius K m) *
      (circleRadius K n + circleRadius K m) = 0 := by
    nlinarith [hsquare]
  have hradius : circleRadius K n = circleRadius K m := by
    rcases mul_eq_zero.mp hfactor with hdiff | hsum
    · exact sub_eq_zero.mp hdiff
    · have hpositive :
          0 < circleRadius K n + circleRadius K m :=
        add_pos (circleRadius_pos K n) (circleRadius_pos K m)
      exact False.elim ((ne_of_gt hpositive) hsum)
  have hcast : (n : K) = (m : K) := by
    change (n : K) + 1 = (m : K) + 1 at hradius
    exact add_right_cancel hradius
  exact Nat.cast_injective hcast

/-- The family contains infinitely many distinct, nonempty concentric circles. -/
theorem infinitely_many_circles :
    (Set.range (concentricCircle K)).Infinite := by
  exact Set.infinite_range_of_injective (circles_injective K)

end OrderedField

/-- Real-plane specialization of the general ordered-field theorem. -/
theorem real_circles_infinite :
    (Set.range (concentricCircle ℝ)).Infinite :=
  infinitely_many_circles ℝ

end PointGeometry
