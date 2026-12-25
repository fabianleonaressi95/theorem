import Mathlib

namespace H3Polynomial

/-- The rational polynomial used in the H3 operator construction. -/
def f (x : ℚ) : ℚ :=
  (x ^ 2 + 2 * x + 120) / 240

theorem polynomial_expansion (x : ℚ) :
    f x = 1 / 2 + x / 120 + x ^ 2 / 240 := by
  unfold f
  ring

/-- Exact arithmetic certificate for the proposed H3 trace. -/
theorem h3_trace_certificate :
    (1440 + 2 * 360 + 120 * 120 : ℚ) / 240 = 69 := by
  norm_num

/-- The trace conclusion follows from the two stated moment identities. -/
theorem h3_trace_from_moments
    (trL trL2 : ℚ)
    (h1 : trL = 360)
    (h2 : trL2 = 1440) :
    (trL2 + 2 * trL + 120 * 120) / 240 = 69 := by
  rw [h1, h2]
  norm_num

end H3Polynomial

namespace TriphaseC3

variable {K : Type*} [Field K] [CharZero K]

/-- The trivial-character idempotent evaluated at a cubic root of unity. -/
def eTrivial (z : K) : K := (1 + z + z ^ 2) / 3

/-- The complementary, balanced-sector idempotent. -/
def eBalanced (z : K) : K := (2 - z - z ^ 2) / 3

omit [CharZero K] in
theorem cubic_root_fourth_power (z : K) (hz : z ^ 3 = 1) :
    z ^ 4 = z := by
  calc
    z ^ 4 = z * z ^ 3 := by ring
    _ = z * 1 := by rw [hz]
    _ = z := by ring

/-- The two idempotents sum to the identity. -/
theorem idempotents_sum (z : K) :
    eTrivial z + eBalanced z = 1 := by
  unfold eTrivial eBalanced
  field_simp
  ring

/-- The trivial-character idempotent is idempotent at z^3 = 1. -/
theorem trivial_idempotent (z : K) (hz : z ^ 3 = 1) :
    eTrivial z * eTrivial z = eTrivial z := by
  have hz4 : z ^ 4 = z := cubic_root_fourth_power z hz
  unfold eTrivial
  field_simp
  calc
    (1 + z + z ^ 2) ^ 2 =
        1 + 2 * z + 3 * z ^ 2 + 2 * z ^ 3 + z ^ 4 := by ring
    _ = (1 + z + z ^ 2) * 3 := by rw [hz, hz4]; ring

/-- The balanced-sector idempotent is idempotent at z^3 = 1. -/
theorem balanced_idempotent (z : K) (hz : z ^ 3 = 1) :
    eBalanced z * eBalanced z = eBalanced z := by
  have hz4 : z ^ 4 = z := cubic_root_fourth_power z hz
  unfold eBalanced
  field_simp
  calc
    (2 - z - z ^ 2) ^ 2 =
        4 - 4 * z - 3 * z ^ 2 + 2 * z ^ 3 + z ^ 4 := by ring
    _ = (2 - z - z ^ 2) * 3 := by rw [hz, hz4]; ring

/-- The two idempotents are orthogonal at z^3 = 1. -/
theorem idempotents_orthogonal (z : K) (hz : z ^ 3 = 1) :
    eTrivial z * eBalanced z = 0 := by
  have hz4 : z ^ 4 = z := cubic_root_fourth_power z hz
  unfold eTrivial eBalanced
  field_simp
  calc
    (1 + z + z ^ 2) * (2 - z - z ^ 2) =
        2 + z - 2 * z ^ 3 - z ^ 4 := by ring
    _ = 0 := by rw [hz, hz4]; ring
  all_goals ring

end TriphaseC3



namespace TriphaseC3Operators

variable {K : Type*} [Field K] [CharZero K]
variable {V : Type*} [AddCommMonoid V] [Module K V]

/--
The numerator of the real C3 averaging projector. The normalization by
three is deliberately kept separate here so that commutation is proved
without hiding scalar-algebra steps.
-/
def trivialAveragingNumerator (T : Module.End K V) : Module.End K V :=
  1 + T + T ^ 2

/--
If the complete generator L commutes with the C3 action T, then it
commutes with the numerator of the trivial-character averaging operator.
This is the operator-level symmetry statement needed before restricting
the full Green–Kubo generator to the two sectors.
-/
theorem generator_commutes_with_trivialAveragingNumerator
    (T L : Module.End K V) (hLT : L * T = T * L) :
    L * trivialAveragingNumerator T =
      trivialAveragingNumerator T * L := by
  simp only [trivialAveragingNumerator, pow_two,
    mul_add, add_mul, one_mul, mul_one]
  rw [hLT]
  congr 1
  calc
    L * (T * T) = (L * T) * T := by simp [mul_assoc]
    _ = (T * L) * T := by rw [hLT]
    _ = T * (L * T) := by rw [mul_assoc]
    _ = T * (T * L) := by rw [hLT]
    _ = (T * T) * L := by rw [mul_assoc]


/--
Under the cubic relation T^3 = 1, the averaging numerator squares to
three times itself. This is the algebraic core of the normalized
trivial-character projection.
-/
theorem trivialAveragingNumerator_square
    (T : Module.End K V) (hT : T ^ 3 = 1) :
    trivialAveragingNumerator T * trivialAveragingNumerator T =
      (3 : K) • trivialAveragingNumerator T := by
  have hT4 : T ^ 4 = T := by
    calc
      T ^ 4 = T ^ 3 * T := by simp [pow_succ]
      _ = 1 * T := by rw [hT]
      _ = T := by simp
  unfold trivialAveragingNumerator
  calc
    (1 + T + T ^ 2) * (1 + T + T ^ 2) =
        1 + 2 * T + 3 * T ^ 2 + 2 * T ^ 3 + T ^ 4 := by noncomm_ring
    _ = (3 : K) • (1 + T + T ^ 2) := by
      rw [hT, hT4]
      simp only [Algebra.smul_def]
      noncomm_ring

end TriphaseC3Operators


/--
For any idempotent endomorphism, its algebraic complement is idempotent.
This isolates the complement argument from the C3-specific normalization.
-/
namespace IdempotentComplement

variable {K : Type*} [Field K]
variable {V : Type*} [AddCommGroup V] [Module K V]

def complement (P : Module.End K V) : Module.End K V :=
  1 - P

theorem complement_idempotent
    (P : Module.End K V) (hP : P * P = P) :
    complement P * complement P = complement P := by
  unfold complement
  calc
    (1 - P) * (1 - P) = 1 - P - P + P * P := by noncomm_ring
    _ = 1 - P := by rw [hP]; noncomm_ring

theorem left_orthogonal
    (P : Module.End K V) (hP : P * P = P) :
    P * complement P = 0 := by
  unfold complement
  calc
    P * (1 - P) = P - P * P := by noncomm_ring
    _ = 0 := by rw [hP]; simp

theorem right_orthogonal
    (P : Module.End K V) (hP : P * P = P) :
    complement P * P = 0 := by
  unfold complement
  calc
    (1 - P) * P = P - P * P := by noncomm_ring
    _ = 0 := by rw [hP]; simp

theorem sum_is_identity
    (P : Module.End K V) :
    P + complement P = 1 := by
  unfold complement
  noncomm_ring

/--
Every vector splits as the sum of its projected and complementary parts.
This is the pointwise decomposition formula; no finite-dimensionality
assumption is needed.
-/
theorem vector_decomposition
    (P : Module.End K V) (x : V) :
    P x + complement P x = x := by
  simp [complement, add_sub_cancel]

 /--
The images of an idempotent and its complement have trivial
intersection: a vector fixed by both projections must vanish.
-/
theorem range_intersection_zero
    (P : Module.End K V) (hP : P * P = P) (x : V)
    (hPx : P x = x)
    (hQx : complement P x = x) :
    x = 0 := by
  have hzero : P (complement P x) = 0 := by
    change (P * complement P) x = 0
    rw [left_orthogonal P hP]
    simp
  have hPzero : P x = 0 := by
    rw [← hQx]
    exact hzero
  rw [hPx] at hPzero
  exact hPzero

end IdempotentComplement


/--
A decomposition into a P-fixed part and a P-annihilated part is unique.
This is the algebraic direct-sum criterion, stated without relying on
finite-dimensionality or a particular submodule API.
-/
theorem decomposition_unique
    (P : Module.End K V) (u v u' v' : V)
    (hPu : P u = u) (hPv : P v = 0)
    (hPu' : P u' = u') (hPv' : P v' = 0)
    (hsum : u + v = u' + v') :
    u = u' ∧ v = v' := by
  have hleft : P (u + v) = u := by
    rw [map_add, hPu, hPv]
    simp
  have hright : P (u' + v') = u' := by
    rw [map_add, hPu', hPv']
    simp
  have hu : u = u' := by
    calc
      u = P (u + v) := hleft.symm
      _ = P (u' + v') := congrArg P hsum
      _ = u' := hright
  constructor
  · exact hu
  · subst u'
    exact add_left_cancel hsum
