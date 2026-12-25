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
  ring_nf
  linear_combination 2 * hz + hz4

/-- The balanced-sector idempotent is idempotent at z^3 = 1. -/
theorem balanced_idempotent (z : K) (hz : z ^ 3 = 1) :
    eBalanced z * eBalanced z = eBalanced z := by
  have hz4 : z ^ 4 = z := cubic_root_fourth_power z hz
  unfold eBalanced
  field_simp
  ring_nf
  linear_combination 2 * hz + hz4

/-- The two idempotents are orthogonal at z^3 = 1. -/
theorem idempotents_orthogonal (z : K) (hz : z ^ 3 = 1) :
    eTrivial z * eBalanced z = 0 := by
  have hz4 : z ^ 4 = z := cubic_root_fourth_power z hz
  unfold eTrivial eBalanced
  field_simp
  ring_nf
  linear_combination -2 * hz - hz4

end TriphaseC3

namespace TriphaseC3Operators

variable {K : Type*} [Field K] [CharZero K]
variable {V : Type*} [AddCommMonoid V] [Module K V]

/-- The unnormalized numerator of the trivial-character C3 averaging operator. -/
def trivialAveragingNumerator (T : Module.End K V) : Module.End K V :=
  1 + T + T ^ 2

/--
If the complete generator L commutes with the C3 action T, it commutes
with the numerator of the trivial-character averaging operator.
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
Under T^3 = 1, the averaging numerator squares to three times itself.
The scalar 3 is written as the corresponding central endomorphism,
avoiding an unnecessary coercion between scalar smul and algebraMap.
-/
theorem trivialAveragingNumerator_square
    (T : Module.End K V) (hT : T ^ 3 = 1) :
    trivialAveragingNumerator T * trivialAveragingNumerator T =
      (3 : Module.End K V) * trivialAveragingNumerator T := by
  have hT4 : T ^ 4 = T := by
    calc
      T ^ 4 = T ^ 3 * T := by simp [pow_succ]
      _ = 1 * T := by rw [hT]
      _ = T := by simp
  unfold trivialAveragingNumerator
  calc
    (1 + T + T ^ 2) * (1 + T + T ^ 2) =
        1 + 2 * T + 3 * T ^ 2 + 2 * T ^ 3 + T ^ 4 := by noncomm_ring
    _ = (3 : Module.End K V) * (1 + T + T ^ 2) := by
      rw [hT, hT4]
      noncomm_ring

end TriphaseC3Operators

namespace IdempotentComplement

variable {K : Type*} [Field K]
variable {V : Type*} [AddCommGroup V] [Module K V]

/-- The algebraic complement of an endomorphism. -/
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

/-- Every vector splits into its projected and complementary parts. -/
theorem vector_decomposition
    (P : Module.End K V) (x : V) :
    P x + complement P x = x := by
  simp [complement, add_sub_cancel]

/--
A vector fixed by both complementary idempotents belongs to their
intersection and must vanish.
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

/--
A decomposition into a P-fixed part and a P-annihilated part is unique.
This is the direct-sum uniqueness criterion.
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


/--
Every vector admits a canonical decomposition into the fixed subspace
of an idempotent and the kernel of that idempotent. The two summands
are P x and (1 - P) x; uniqueness follows from
`decomposition_unique`.
-/
theorem canonical_decomposition
    (P : Module.End K V) (hP : P * P = P) (x : V) :
    ∃ u v, P u = u ∧ P v = 0 ∧ u + v = x := by
  refine ⟨P x, complement P x, ?_, ?_, ?_⟩
  · change (P * P) x = P x
    rw [hP]
  · have hPQ : P * complement P = 0 := left_orthogonal P hP
    change (P * complement P) x = 0
    rw [hPQ]
    simp
  · exact vector_decomposition P x

end IdempotentComplement
