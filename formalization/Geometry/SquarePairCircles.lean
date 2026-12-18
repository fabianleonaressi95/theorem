import Mathlib

noncomputable section

namespace SquarePairCircles

abbrev Point := ℝ × ℝ

def pt (x y : ℝ) : Point := (x, y)

def distSq (p q : Point) : ℝ :=
  (p.1 - q.1)^2 + (p.2 - q.2)^2

-- ============================================================
-- 1. Configurazione: due quadrati affiancati
-- ============================================================

def A (s : ℝ) : Point := pt 0 s
def B (s : ℝ) : Point := pt 0 0
def C (s : ℝ) : Point := pt (2*s) 0
def D (s : ℝ) : Point := pt (2*s) s

def leftCenter (s : ℝ) : Point := pt (s/2) (s/2)
def rightCenter (s : ℝ) : Point := pt (3*s/2) (s/2)
def radius (s : ℝ) : ℝ := s/2

def circleLeft (s : ℝ) (p : Point) : Prop :=
  distSq p (leftCenter s) = (radius s)^2

def circleRight (s : ℝ) (p : Point) : Prop :=
  distSq p (rightCenter s) = (radius s)^2

-- Diagonale del rettangolo: y = x/2.
def diagonalPoint (_s x : ℝ) : Point := pt x (x/2)

def Q (s : ℝ) : Point := diagonalPoint s s
def P (s : ℝ) : Point := diagonalPoint s (s/5)
def R (s : ℝ) : Point := diagonalPoint s (9*s/5)

-- ============================================================
-- 2. Lati dei quadrati
-- ============================================================

theorem left_square_side_AB (s : ℝ) :
    distSq (A s) (B s) = s^2 := by
  change (0 - 0)^2 + (s - 0)^2 = s^2
  ring

theorem left_square_side_horizontal (s : ℝ) :
    distSq (B s) (pt s 0) = s^2 := by
  change (0 - s)^2 + (0 - 0)^2 = s^2
  ring

theorem right_square_side_horizontal (s : ℝ) :
    distSq (pt s 0) (C s) = s^2 := by
  change (s - 2*s)^2 + (0 - 0)^2 = s^2
  ring

theorem right_square_side_CD (s : ℝ) :
    distSq (C s) (D s) = s^2 := by
  change (2*s - 2*s)^2 + (0 - s)^2 = s^2
  ring

-- ============================================================
-- 3. Pitagora: diagonali dei quadrati
-- ============================================================

theorem left_square_diagonal_squared (s : ℝ) :
    distSq (B s) (pt s s) = 2*s^2 := by
  change (0 - s)^2 + (0 - s)^2 = 2*s^2
  ring

theorem right_square_diagonal_squared (s : ℝ) :
    distSq (pt s 0) (pt (2*s) s) = 2*s^2 := by
  change (s - 2*s)^2 + (0 - s)^2 = 2*s^2
  ring

theorem sqrt_two_squared :
    (Real.sqrt 2)^2 = 2 := by
  exact Real.sq_sqrt (by norm_num)

theorem sqrt_five_squared :
    (Real.sqrt 5)^2 = 5 := by
  exact Real.sq_sqrt (by norm_num)

theorem square_diagonal_squared (s : ℝ) :
    2*s^2 = (s * Real.sqrt 2)^2 := by
  calc
    2*s^2 = s^2 * 2 := by ring
    _ = s^2 * (Real.sqrt 2)^2 := by rw [sqrt_two_squared]
    _ = (s * Real.sqrt 2)^2 := by ring

theorem square_diagonal_length (s : ℝ) (hs : 0 < s) :
    Real.sqrt (2*s^2) = s * Real.sqrt 2 := by
  rw [show 2*s^2 = 2*(s^2) by ring]
  rw [Real.sqrt_mul (by norm_num : (0 : ℝ) ≤ 2)]
  rw [Real.sqrt_sq_eq_abs]
  rw [abs_of_pos hs]
  ring

-- ============================================================
-- 4. Pitagora: diagonale del rettangolo complessivo
-- ============================================================

theorem rectangle_diagonal_squared (s : ℝ) :
    distSq (B s) (D s) = 5*s^2 := by
  change (0 - 2*s)^2 + (0 - s)^2 = 5*s^2
  ring

theorem rectangle_diagonal_squared_sqrt (s : ℝ) :
    5*s^2 = (s * Real.sqrt 5)^2 := by
  calc
    5*s^2 = s^2 * 5 := by ring
    _ = s^2 * (Real.sqrt 5)^2 := by rw [sqrt_five_squared]
    _ = (s * Real.sqrt 5)^2 := by ring

theorem rectangle_diagonal_length (s : ℝ) (hs : 0 < s) :
    Real.sqrt (5*s^2) = s * Real.sqrt 5 := by
  rw [show 5*s^2 = 5*(s^2) by ring]
  rw [Real.sqrt_mul (by norm_num : (0 : ℝ) ≤ 5)]
  rw [Real.sqrt_sq_eq_abs]
  rw [abs_of_pos hs]
  ring

-- ============================================================
-- 5. Distanza tra i centri dei cerchi
-- ============================================================

theorem centers_distance_squared (s : ℝ) :
    distSq (leftCenter s) (rightCenter s) = s^2 := by
  change (s/2 - 3*s/2)^2 + (s/2 - s/2)^2 = s^2
  ring

theorem tangent_centers_distance (s : ℝ) :
    distSq (leftCenter s) (rightCenter s) =
      (2*radius s)^2 := by
  rw [centers_distance_squared]
  change s^2 = (2*(s/2))^2
  ring

theorem centers_distance_eq_sum_radii
    (s : ℝ) (hs : 0 < s) :
    Real.sqrt (distSq (leftCenter s) (rightCenter s)) =
      radius s + radius s := by
  rw [centers_distance_squared]
  change Real.sqrt (s^2) = s/2 + s/2
  rw [Real.sqrt_sq_eq_abs]
  rw [abs_of_pos hs]
  ring

-- ============================================================
-- 6. Punto di tangenza Q
-- ============================================================

theorem Q_on_diagonal (s : ℝ) :
    diagonalPoint s s = Q s := by
  rfl

theorem Q_on_left_circle (s : ℝ) :
    circleLeft s (Q s) := by
  change (s - s/2)^2 + (s/2 - s/2)^2 = (s/2)^2
  ring

theorem Q_on_right_circle (s : ℝ) :
    circleRight s (Q s) := by
  change (s - 3*s/2)^2 + (s/2 - s/2)^2 = (s/2)^2
  ring

-- ============================================================
-- 7. Fattorizzazione delle intersezioni sulla diagonale
-- ============================================================

theorem left_diagonal_factorization (s x : ℝ) :
    4 * (distSq (diagonalPoint s x) (leftCenter s)
      - (radius s)^2) =
      (x-s)*(5*x-s) := by
  change 4 * ((x-s/2)^2 + (x/2-s/2)^2
      - (s/2)^2) = (x-s)*(5*x-s)
  ring

theorem right_diagonal_factorization (s x : ℝ) :
    4 * (distSq (diagonalPoint s x) (rightCenter s)
      - (radius s)^2) =
      (x-s)*(5*x-9*s) := by
  change 4 * ((x-3*s/2)^2 + (x/2-s/2)^2
      - (s/2)^2) = (x-s)*(5*x-9*s)
  ring

theorem left_intersection_equation
    (s x : ℝ)
    (hx : circleLeft s (diagonalPoint s x)) :
    x = s ∨ x = s/5 := by
  have hfac := left_diagonal_factorization s x
  have hzero : (x-s)*(5*x-s) = 0 := by
    unfold circleLeft at hx
    nlinarith [hx, hfac]
  rcases mul_eq_zero.mp hzero with hleft | hright
  · left
    linarith
  · right
    linarith

theorem right_intersection_equation
    (s x : ℝ)
    (hx : circleRight s (diagonalPoint s x)) :
    x = s ∨ x = 9*s/5 := by
  have hfac := right_diagonal_factorization s x
  have hzero : (x-s)*(5*x-9*s) = 0 := by
    unfold circleRight at hx
    nlinarith [hx, hfac]
  rcases mul_eq_zero.mp hzero with hleft | hright
  · left
    linarith
  · right
    linarith

-- ============================================================
-- 8. Seconde intersezioni P e R
-- ============================================================

theorem P_on_diagonal (s : ℝ) :
    diagonalPoint s (s/5) = P s := by
  rfl

theorem R_on_diagonal (s : ℝ) :
    diagonalPoint s (9*s/5) = R s := by
  rfl

theorem P_on_left (s : ℝ) :
    circleLeft s (P s) := by
  unfold circleLeft distSq leftCenter radius P diagonalPoint pt
  ring

theorem R_on_right (s : ℝ) :
    circleRight s (R s) := by
  unfold circleRight distSq rightCenter radius R diagonalPoint pt
  ring

-- ============================================================
-- 9. Distinzione dei punti per s positivo
-- ============================================================

theorem P_ne_Q (s : ℝ) (hs : 0 < s) :
    P s ≠ Q s := by
  intro h
  have hcoord := congrArg Prod.fst h
  change s/5 = s at hcoord
  linarith

theorem Q_ne_R (s : ℝ) (hs : 0 < s) :
    Q s ≠ R s := by
  intro h
  have hcoord := congrArg Prod.fst h
  change s = 9*s/5 at hcoord
  linarith

theorem P_ne_R (s : ℝ) (hs : 0 < s) :
    P s ≠ R s := by
  intro h
  have hcoord := congrArg Prod.fst h
  change s/5 = 9*s/5 at hcoord
  linarith

-- ============================================================
-- 10. Unicità del punto comune alle due circonferenze
-- ============================================================

theorem common_point_eq_Q
    (s : ℝ) (hs : 0 < s) (p : Point)
    (hleft : circleLeft s p)
    (hright : circleRight s p) :
    p = Q s := by
  have hL :
      (p.1-s/2)^2 + (p.2-s/2)^2 = (s/2)^2 := by
    change distSq p (leftCenter s) = (radius s)^2 at hleft
    exact hleft
  have hR :
      (p.1-3*s/2)^2 + (p.2-s/2)^2 = (s/2)^2 := by
    change distSq p (rightCenter s) = (radius s)^2 at hright
    exact hright
  have hx : p.1 = s := by
    nlinarith [hL, hR, hs]
  have hy : p.2 = s/2 := by
    rw [hx] at hL
    nlinarith [hL]
  apply Prod.ext
  · exact hx
  · exact hy

-- ============================================================
-- 11. Area della regione rosa
-- ============================================================

def shadedAreaFormula (s theta : ℝ) : ℝ :=
  s^2 * (1/10 - theta/8)

theorem shaded_area_scale (s theta : ℝ) :
    shadedAreaFormula s theta =
      s^2 * shadedAreaFormula 1 theta := by
  unfold shadedAreaFormula
  ring

def theta : ℝ := Real.arctan (3/4)

def shadedArea (s : ℝ) : ℝ :=
  shadedAreaFormula s theta

theorem shaded_area_general (s : ℝ) :
    shadedArea s =
      s^2 * (1/10 - Real.arctan (3/4)/8) := by
  unfold shadedArea shadedAreaFormula theta
  rfl

theorem shaded_area_scaling (s : ℝ) :
    shadedArea s = s^2 * shadedArea 1 := by
  unfold shadedArea
  exact shaded_area_scale s theta

-- ============================================================
-- 12. Caso numerico: lato 4
-- ============================================================

example : (4 : ℝ) > 0 := by
  norm_num

example : radius 4 = 2 := by
  norm_num [radius]

example : P 4 = pt (4/5) (2/5) := by
  norm_num [P, diagonalPoint, pt]

example : Q 4 = pt 4 2 := by
  norm_num [Q, diagonalPoint, pt]

example : R 4 = pt (36/5) (18/5) := by
  norm_num [R, diagonalPoint, pt]

example : Real.sqrt (2 * (4:ℝ)^2) = 4 * Real.sqrt 2 := by
  apply (sq_eq_sq₀ (by positivity) (by positivity)).mp
  calc
    (Real.sqrt (2 * (4:ℝ)^2))^2
        = 2 * (4:ℝ)^2 := Real.sq_sqrt (by positivity)
    _ = (4 * Real.sqrt 2)^2 := by
      rw [mul_pow, Real.sq_sqrt (by norm_num : (0:ℝ) ≤ 2)]
      ring

example : Real.sqrt (5 * (4:ℝ)^2) = 4 * Real.sqrt 5 := by
  apply (sq_eq_sq₀ (by positivity) (by positivity)).mp
  calc
    (Real.sqrt (5 * (4:ℝ)^2))^2
        = 5 * (4:ℝ)^2 := Real.sq_sqrt (by positivity)
    _ = (4 * Real.sqrt 5)^2 := by
      rw [mul_pow, Real.sq_sqrt (by norm_num : (0:ℝ) ≤ 5)]
      ring

theorem circle_intersection_eq_singleton
    (s : ℝ) (hs : 0 < s) :
    {p : Point | circleLeft s p ∧ circleRight s p} = {Q s} := by
  ext p
  constructor
  · intro hp
    rcases hp with ⟨hL, hR⟩
    have h := common_point_eq_Q s hs p hL hR
    simp [h]
  · intro hp
    have h : p = Q s := by
      simpa using hp
    subst p
    exact ⟨Q_on_left_circle s, Q_on_right_circle s⟩

end SquarePairCircles
