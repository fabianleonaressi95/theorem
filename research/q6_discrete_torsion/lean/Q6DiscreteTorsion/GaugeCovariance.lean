import Mathlib

/-!
# Gauge covariance of cubical plaquette torsion

This file formalizes the algebraic covariance statement for a square with
four vertex fibres carrying a left action of a structure group.
The statement is independent of the particular cubical complex.
-/

namespace Q6DiscreteTorsion

variable {G V : Type*}
variable [Group G] [AddCommGroup V] [DistribMulAction G V]

/-- Plaquette torsion based at the lower-left vertex.
The elements u and v transport the base fibre to the two adjacent vertices;
their inverses pull the far-edge coframes back to the base fibre. -/
def plaquetteTorsion
    (a b c d : V) (u v : G) : V :=
  a + u⁻¹ • b - c - v⁻¹ • d

/-- Change of local frames at the four vertices. -/
def gaugedPlaquetteTorsion
    (a b c d : V) (u v : G)
    (g₀ g₁ g₃ : G) : V :=
  plaquetteTorsion
    (g₀ • a) (g₁ • b) (g₀ • c) (g₃ • d)
    (g₁ * u * g₀⁻¹) (g₃ * v * g₀⁻¹)

/-- The discrete Cartan/Burgers plaquette defect is gauge covariant. -/
theorem plaquetteTorsion_gauge_covariant
    (a b c d : V) (u v g₀ g₁ g₃ : G) :
    gaugedPlaquetteTorsion a b c d u v g₀ g₁ g₃
      = g₀ • plaquetteTorsion a b c d u v := by
  have hu : (g₁ * u * g₀⁻¹)⁻¹ = g₀ * u⁻¹ * g₁⁻¹ := by
    group
  have hv : (g₃ * v * g₀⁻¹)⁻¹ = g₀ * v⁻¹ * g₃⁻¹ := by
    group
  simp [gaugedPlaquetteTorsion, plaquetteTorsion, hu, hv,
    mul_smul, smul_add, smul_sub, mul_assoc]

/-- Vanishing of plaquette torsion is independent of the local frame. -/
theorem plaquetteTorsion_gauge_zero_iff
    (a b c d : V) (u v g₀ g₁ g₃ : G) :
    gaugedPlaquetteTorsion a b c d u v g₀ g₁ g₃ = 0
      ↔ plaquetteTorsion a b c d u v = 0 := by
  rw [plaquetteTorsion_gauge_covariant]
  constructor
  · intro h
    have h' := congrArg (fun z : V => g₀⁻¹ • z) h
    simpa [smul_smul] using h'
  · intro h
    simp [h]

/-! ## Translation symmetry obstruction

A translation in a coordinate different from the edge direction moves a
positive edge to another positive edge of the same direction. Full
translation invariance with trivial coefficient action therefore implies
the property below.
-/

abbrev CubeVertex := Fin 6 → Bool

def flipCoord (x : CubeVertex) (j : Fin 6) : CubeVertex :=
  Function.update x j (!x j)

/-- Edge cochains invariant under translations in every transverse
coordinate. This is implied by invariance under the full translation
subgroup (Z/2)^6 with trivial action on the coefficient fibre. -/
def TranslationInvariant
    (theta : Fin 6 → CubeVertex → V) : Prop :=
  ∀ i j x, i ≠ j → x i = false →
    theta i (flipCoord x j) = theta i x

/-- Oriented covariant-free square defect of a cubical 1-cochain. -/
def squareDefect
    (theta : Fin 6 → CubeVertex → V)
    (x : CubeVertex) (i j : Fin 6) : V :=
  theta i x + theta j (flipCoord x i)
    - theta i (flipCoord x j) - theta j x

/-- A translation-invariant cochain with trivial fibre action has zero
plaquette defect on every square. -/
theorem translationInvariant_squareDefect_zero
    (theta : Fin 6 → CubeVertex → V)
    (htrans : TranslationInvariant theta)
    (x : CubeVertex) (i j : Fin 6)
    (hij : i ≠ j) (hi : x i = false) (hj : x j = false) :
    squareDefect theta x i j = 0 := by
  unfold squareDefect
  rw [htrans i j x hij hi, htrans j i x hij.symm hj]
  abel

/-- Therefore a nonzero square defect obstructs full transverse
translation invariance when the coefficient fibre has trivial action. -/
theorem nonzero_squareDefect_breaks_translation_invariance
    (theta : Fin 6 → CubeVertex → V)
    (x : CubeVertex) (i j : Fin 6)
    (hij : i ≠ j) (hi : x i = false) (hj : x j = false)
    (hdefect : squareDefect theta x i j ≠ 0) :
    ¬ TranslationInvariant theta := by
  intro htrans
  exact hdefect (translationInvariant_squareDefect_zero
    theta htrans x i j hij hi hj)


/-! ## Exact obstruction to a B₆-intertwiner for the explicit cochain

For the coordinate flip in direction 0, three positive edges of the
explicit cochain have values (1,2), (1,3), and (2,3). Their transformed
oriented values are (-1,-2), (-1,-3), and (2,3). The first row (a,b)
of any hypothetical linear fibre map would therefore satisfy the three
inconsistent equations below. -/

/-- No linear map on a rank-two fibre can intertwine the explicit Q6
cochain with the coordinate flip in direction zero. -/
theorem flip0_no_linear_intertwiner (a b : ℚ)
    (h₁ : a + 2 * b = -1)
    (h₂ : a + 3 * b = -1)
    (h₃ : 2 * a + 3 * b = 2) : False := by
  linarith


/-! ## Alternating edge fields have zero cubical coboundary

The rank-two representation-theoretic analysis of B₆ forces any
equivariant 1-cochain into the sign-alternating form below. This lemma
isolates the final cubical cancellation in a form independent of the
representation-theory library. -/

def alternatingCochain
    (s : CubeVertex → ℤ) (v : V) :
    Fin 6 → CubeVertex → V :=
  fun _ x => s x • v

/-- If the scalar coefficient changes sign under every coordinate flip,
the induced cubical 1-cochain has zero square defect. -/
theorem alternatingCochain_squareDefect_zero
    (s : CubeVertex → ℤ) (v : V)
    (hflip : ∀ x i, x i = false →
      s (flipCoord x i) = -s x)
    (x : CubeVertex) (i j : Fin 6)
    (hij : i ≠ j) (hi : x i = false) (hj : x j = false) :
    squareDefect (alternatingCochain s v) x i j = 0 := by
  unfold squareDefect alternatingCochain
  rw [hflip x i hi, hflip x j hj]
  simp only [neg_zsmul]
  abel


/-- A direction-dependent alternating edge field. -/
def directionAlternatingCochain
    (s : CubeVertex → ℤ) (v : Fin 6 → V) :
    Fin 6 → CubeVertex → V :=
  fun i x => s x • v i

/-- Its square defect is twice the difference of the two direction vectors.
This is the algebraic core of the rank-five B₆-equivariant construction. -/
theorem directionAlternatingCochain_squareDefect
    (s : CubeVertex → ℤ) (v : Fin 6 → V)
    (hflip : ∀ x i, x i = false →
      s (flipCoord x i) = -s x)
    (x : CubeVertex) (i j : Fin 6)
    (hij : i ≠ j) (hi : x i = false) (hj : x j = false) :
    squareDefect (directionAlternatingCochain s v) x i j =
      (s x • v i - s x • v j) + (s x • v i - s x • v j) := by
  unfold squareDefect directionAlternatingCochain
  rw [hflip x i hi, hflip x j hj]
  simp only [neg_zsmul]
  abel


end Q6DiscreteTorsion
