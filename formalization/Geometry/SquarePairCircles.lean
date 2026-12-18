import Mathlib

noncomputable section

namespace SquarePairCircles

abbrev Point := ℝ × ℝ

def pt (x y : ℝ) : Point := (x, y)

def distSq (p q : Point) : ℝ :=
  (p.1 - q.1)^2 + (p.2 - q.2)^2

def leftCenter (s : ℝ) : Point := pt (s / 2) (s / 2)

def rightCenter (s : ℝ) : Point := pt (3 * s / 2) (s / 2)

def radius (s : ℝ) : ℝ := s / 2

def circleLeft (s : ℝ) (p : Point) : Prop :=
  distSq p (leftCenter s) = (radius s)^2

def circleRight (s : ℝ) (p : Point) : Prop :=
  distSq p (rightCenter s) = (radius s)^2

def diagonalPoint (_s x : ℝ) : Point := pt x (x / 2)

def P (s : ℝ) : Point := diagonalPoint s (s / 5)

def R (s : ℝ) : Point := diagonalPoint s (9 * s / 5)

theorem P_on_diagonal (s : ℝ) :
    diagonalPoint s (s / 5) = P s := by
  rfl

theorem R_on_diagonal (s : ℝ) :
    diagonalPoint s (9 * s / 5) = R s := by
  rfl

theorem P_on_left (s : ℝ) :
    circleLeft s (P s) := by
  unfold circleLeft distSq leftCenter radius P diagonalPoint pt
  ring

theorem R_on_right (s : ℝ) :
    circleRight s (R s) := by
  unfold circleRight distSq rightCenter radius R diagonalPoint pt
  ring

end SquarePairCircles
