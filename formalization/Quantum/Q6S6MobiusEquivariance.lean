import Mathlib

/-!
# Q6: the S₆ action, Boolean-lattice Möbius function, and permutohedral chambers

This file formalizes the coordinate-permutation action on Q6 = (Z₂)^6.
It deliberately distinguishes:
* bitwise complement on the 64 vertices;
* the Boolean-lattice Möbius function on intervals of B₆;
* the S₆ chamber set underlying the type-A₅ permutohedron.

No identification with the GL(3,2) × GL(3,2) representation action is asserted.
-/

namespace Q6S6Mobius

abbrev Coordinate := Fin 6
abbrev Vertex := Coordinate → Bool

/-- Coordinate permutation on a Q6 vertex. -/
def permuteVertex (σ : Equiv.Perm Coordinate) (x : Vertex) : Vertex :=
  fun i => x (σ.symm i)

/-- Bitwise complement; this is not the Boolean-lattice Möbius function. -/
def complement (x : Vertex) : Vertex :=
  fun i => !(x i)

theorem complement_involutive (x : Vertex) :
    complement (complement x) = x := by
  funext i
  simp [complement]

/-- Coordinate permutations commute with bitwise complement. -/
theorem permute_complement_equivariant
    (σ : Equiv.Perm Coordinate) (x : Vertex) :
    permuteVertex σ (complement x) =
      complement (permuteVertex σ x) := by
  funext i
  rfl

/-- The action preserves the Hamming weight (number of true coordinates). -/
def support (x : Vertex) : Finset Coordinate :=
  Finset.univ.filter (fun i => x i)

theorem support_permuteVertex
    (σ : Equiv.Perm Coordinate) (x : Vertex) :
    support (permuteVertex σ x) =
      (support x).image σ := by
  ext i
  simp [support, permuteVertex, Finset.mem_image]
  constructor
  · intro hi
    exact ⟨σ.symm i, by simpa using hi, by simp⟩
  · rintro ⟨j, hj, rfl⟩
    simpa [permuteVertex] using hj

theorem hamming_weight_permutation_invariant
    (σ : Equiv.Perm Coordinate) (x : Vertex) :
    (support (permuteVertex σ x)).card = (support x).card := by
  rw [support_permuteVertex]
  exact Finset.card_image_iff.mpr σ.injective

/-- The induced action on subsets of the six coordinate labels. -/
def permuteSet (σ : Equiv.Perm Coordinate)
    (A : Finset Coordinate) : Finset Coordinate :=
  A.image σ

theorem card_permuteSet
    (σ : Equiv.Perm Coordinate) (A : Finset Coordinate) :
    (permuteSet σ A).card = A.card := by
  exact Finset.card_image_iff.mpr σ.injective

theorem subset_permuteSet
    (σ : Equiv.Perm Coordinate) (A B : Finset Coordinate) :
    A ⊆ B ↔ permuteSet σ A ⊆ permuteSet σ B := by
  constructor
  · intro h x hx
    rcases Finset.mem_image.mp hx with ⟨a, ha, rfl⟩
    exact Finset.mem_image.mpr ⟨a, h ha, rfl⟩
  · intro h x hx
    have hx' : σ x ∈ permuteSet σ A :=
      Finset.mem_image.mpr ⟨x, hx, rfl⟩
    have hmem := h hx'
    rcases Finset.mem_image.mp hmem with ⟨b, hb, hbx⟩
    have : b = x := σ.injective hbx
    simpa [this] using hb

/--
Boolean-lattice Möbius function on B₆:
μ(A,B) = (-1)^(|B|-|A|) when A ⊆ B, and zero otherwise.
The exponent uses natural subtraction, guarded by the interval condition.
-/
def mobius (A B : Finset Coordinate) : Int :=
  if A ⊆ B then (-1 : Int) ^ (B.card - A.card) else 0

/-- The Boolean-lattice Möbius function is invariant under S₆. -/
theorem mobius_equivariant
    (σ : Equiv.Perm Coordinate) (A B : Finset Coordinate) :
    mobius (permuteSet σ A) (permuteSet σ B) = mobius A B := by
  have hsub := subset_permuteSet σ A B
  have hA := card_permuteSet σ A
  have hB := card_permuteSet σ B
  simp [mobius, hsub, hA, hB]

/-- The 720 maximal chambers are indexed by all orderings of six coordinates. -/
abbrev Chamber := Equiv.Perm Coordinate

/-- S₆ acts on maximal chambers by left multiplication. -/
def actOnChamber (σ : Equiv.Perm Coordinate) (c : Chamber) : Chamber :=
  σ * c

theorem chamber_action_identity (c : Chamber) :
    actOnChamber 1 c = c := by
  simp [actOnChamber]

theorem chamber_action_composition
    (σ τ : Equiv.Perm Coordinate) (c : Chamber) :
    actOnChamber σ (actOnChamber τ c) =
      actOnChamber (σ * τ) c := by
  simp [actOnChamber, mul_assoc]

theorem permutohedron_chamber_count :
    Fintype.card Chamber = 720 := by
  norm_num [Chamber]

/-- The action on chambers is transitive: σ sends c to d via d * c⁻¹. -/
theorem chamber_action_transitive (c d : Chamber) :
    ∃ σ : Equiv.Perm Coordinate, actOnChamber σ c = d := by
  refine ⟨d * c⁻¹, ?_⟩
  simp [actOnChamber, mul_assoc]

end Q6S6Mobius
