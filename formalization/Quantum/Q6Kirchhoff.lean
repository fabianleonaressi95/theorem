import Mathlib

namespace Q6Kirchhoff

/-- The 64 vertices of the six-dimensional binary cube. -/
abbrev Vertex := Fin 6 → Bool

/-- A coordinate of a Q6 vertex. -/
abbrev Coordinate := Fin 6

/-- A directed coordinate incidence is specified by source and coordinate. -/
abbrev DirectedEdge := Vertex × Coordinate

/-- Flip exactly one coordinate. -/
def flipVertex (v : Vertex) (i : Coordinate) : Vertex :=
  fun k => if k = i then !v k else v k

theorem flipVertex_involutive (v : Vertex) (i : Coordinate) :
    flipVertex (flipVertex v i) i = v := by
  funext k
  by_cases h : k = i
  · subst k
    simp [flipVertex]
  · simp [flipVertex, h]

theorem flipVertex_comm (v : Vertex) (i j : Coordinate) :
    flipVertex (flipVertex v i) j =
      flipVertex (flipVertex v j) i := by
  funext k
  by_cases hki : k = i
  · subst k
    by_cases hij : i = j
    · subst j
      simp [flipVertex]
    · have hji : j ≠ i := Ne.symm hij
      simp [flipVertex, hij, hji]
  · by_cases hkj : k = j
    · subst k
      by_cases hij : i = j
      · subst j
        simp [flipVertex]
      · have hji : j ≠ i := Ne.symm hij
        simp [flipVertex, hij, hji]
    · simp [flipVertex, hki, hkj]

/-- The target of a directed coordinate incidence. -/
def edgeTarget (e : DirectedEdge) : Vertex :=
  flipVertex e.1 e.2

/-- Every vertex has six coordinate directions. -/
theorem q6_degree :
    Fintype.card Coordinate = 6 := by
  rfl

/-- A real-valued potential on the vertices. -/
abbrev Potential := Vertex → ℝ

/-- A real-valued current on directed coordinate incidences. -/
abbrev Current := DirectedEdge → ℝ

/-- The constant potential with value c. -/
def constantPotential (c : ℝ) : Potential :=
  fun _ => c

/-- Discrete gradient along a directed coordinate incidence. -/
def gradient (f : Potential) (e : DirectedEdge) : ℝ :=
  f (edgeTarget e) - f e.1

theorem gradient_constant (c : ℝ) (e : DirectedEdge) :
    gradient (constantPotential c) e = 0 := by
  simp [gradient, constantPotential]

/--
Positive graph Laplacian:
Δ f(v) = Σ_i (f(v) - f(v with coordinate i flipped)).
-/
def laplacian (f : Potential) (v : Vertex) : ℝ :=
  ∑ i : Coordinate, (f v - f (flipVertex v i))

theorem laplacian_constant (c : ℝ) (v : Vertex) :
    laplacian (constantPotential c) v = 0 := by
  simp [laplacian, constantPotential]

theorem laplacian_add (f g : Potential) (v : Vertex) :
    laplacian (fun w => f w + g w) v =
      laplacian f v + laplacian g v := by
  unfold laplacian
  calc
    (∑ i : Coordinate,
        ((f v + g v) - (f (flipVertex v i) + g (flipVertex v i)))) =
      ∑ i : Coordinate,
        ((f v - f (flipVertex v i)) +
          (g v - g (flipVertex v i))) := by
            apply Finset.sum_congr rfl
            intro i hi
            ring
    _ =
      (∑ i : Coordinate, (f v - f (flipVertex v i))) +
        (∑ i : Coordinate, (g v - g (flipVertex v i))) := by
          rw [Finset.sum_add_distrib]

/--
Discrete Leibniz rule for the gradient along a directed edge.
-/
theorem gradient_mul
    (f g : Potential) (e : DirectedEdge) :
    gradient (fun v => f v * g v) e =
      gradient f e * g e.1 +
        f (edgeTarget e) * gradient g e := by
  unfold gradient
  ring

/--
Second-order discrete Leibniz identity for the positive
graph Laplacian on Q6.
-/
theorem laplacian_mul
    (f g : Potential) (v : Vertex) :
    laplacian (fun w => f w * g w) v =
      f v * laplacian g v +
        g v * laplacian f v -
          ∑ i : Coordinate,
            (f v - f (flipVertex v i)) *
              (g v - g (flipVertex v i)) := by
  unfold laplacian
  calc
    (∑ i : Coordinate,
        (f v * g v -
          f (flipVertex v i) * g (flipVertex v i))) =
      ∑ i : Coordinate,
        (f v * (g v - g (flipVertex v i)) +
          g v * (f v - f (flipVertex v i)) -
          (f v - f (flipVertex v i)) *
            (g v - g (flipVertex v i))) := by
              apply Finset.sum_congr rfl
              intro i hi
              ring
    _ =
      (∑ i : Coordinate,
        f v * (g v - g (flipVertex v i))) +
      (∑ i : Coordinate,
        g v * (f v - f (flipVertex v i))) -
      (∑ i : Coordinate,
        (f v - f (flipVertex v i)) *
          (g v - g (flipVertex v i))) := by
            simp only [
              Finset.sum_sub_distrib,
              Finset.sum_add_distrib
            ]
    _ =
      f v * (∑ i : Coordinate,
        (g v - g (flipVertex v i))) +
      g v * (∑ i : Coordinate,
        (f v - f (flipVertex v i))) -
      (∑ i : Coordinate,
        (f v - f (flipVertex v i)) *
          (g v - g (flipVertex v i))) := by
            rw [← Finset.mul_sum, ← Finset.mul_sum]

theorem laplacian_smul (a : ℝ) (f : Potential) (v : Vertex) :
    laplacian (fun w => a * f w) v =
      a * laplacian f v := by
  unfold laplacian
  calc
    (∑ i : Coordinate,
        (a * f v - a * f (flipVertex v i))) =
      ∑ i : Coordinate,
        a * (f v - f (flipVertex v i)) := by
          apply Finset.sum_congr rfl
          intro i hi
          ring
    _ = a * (∑ i : Coordinate,
        (f v - f (flipVertex v i))) := by
          rw [← Finset.mul_sum]

/-- Dirichlet energy of a potential on Q6. -/
def dirichletEnergy (f : Potential) : ℝ :=
  ∑ v : Vertex, ∑ i : Coordinate,
    (f (flipVertex v i) - f v) ^ 2

theorem dirichletEnergy_nonneg (f : Potential) :
    0 ≤ dirichletEnergy f := by
  unfold dirichletEnergy
  apply Finset.sum_nonneg
  intro v hv
  apply Finset.sum_nonneg
  intro i hi
  exact sq_nonneg _

theorem dirichletEnergy_constant (c : ℝ) :
    dirichletEnergy (constantPotential c) = 0 := by
  simp [dirichletEnergy, constantPotential]

/-- The energy is the sum of squared discrete gradients. -/
theorem dirichletEnergy_eq_gradient (f : Potential) :
    dirichletEnergy f =
      ∑ v : Vertex, ∑ i : Coordinate,
        (gradient f (v, i)) ^ 2 := by
  rfl

/--
The symmetrized divergence at v:
for each coordinate, subtract the current on the reversed incidence.
-/
def IsKirchhoffConserved (J : Current) (v : Vertex) : Prop :=
  (∑ i : Coordinate,
    (J (v, i) - J (flipVertex v i, i))) = 0

/-- Kirchhoff's node law at every Q6 vertex. -/
def SatisfiesKirchhoffNodeLaw (J : Current) : Prop :=
  ∀ v : Vertex, IsKirchhoffConserved J v

theorem zeroCurrent_kirchhoff :
    SatisfiesKirchhoffNodeLaw (fun _ => 0) := by
  intro v
  simp [IsKirchhoffConserved]

/-- A cycle current is a current satisfying the node law. -/
def IsCycleCurrent (J : Current) : Prop :=
  SatisfiesKirchhoffNodeLaw J

/-- Multiplicative plaquette holonomy of a group-valued connection. -/
def plaquetteHolonomy {G : Type*} [Group G]
    (U : Vertex → Coordinate → G)
    (v : Vertex) (i j : Coordinate) : G :=
  U v i *
    U (flipVertex v i) j *
    (U (flipVertex v j) i)⁻¹ *
    (U v j)⁻¹

/-- A connection is flat when all coordinate plaquette holonomies are trivial. -/
def IsFlat {G : Type*} [Group G]
    (U : Vertex → Coordinate → G) : Prop :=
  ∀ (v : Vertex) (i j : Coordinate),
    i ≠ j → plaquetteHolonomy U v i j = 1

/-- Additive circulation around a coordinate plaquette. -/
def plaquetteCirculation
    (A : Vertex → Coordinate → ℝ)
    (v : Vertex) (i j : Coordinate) : ℝ :=
  A v i +
    A (flipVertex v i) j -
    A (flipVertex v j) i -
    A v j

/-- Vanishing additive circulation on every coordinate plaquette. -/
def IsAdditivelyFlat
    (A : Vertex → Coordinate → ℝ) : Prop :=
  ∀ (v : Vertex) (i j : Coordinate),
    i ≠ j → plaquetteCirculation A v i j = 0

theorem zeroField_flat :
    IsAdditivelyFlat (fun _ _ => 0) := by
  intro v i j hij
  simp [plaquetteCirculation]

/-- Q6 has exactly 64 vertices. -/
theorem q6_vertex_count :
    Fintype.card Vertex = 64 := by
  simp [Vertex]

/--
There are 384 directed coordinate incidences:
each of 64 vertices has six outgoing coordinate directions.
Each undirected Q6 edge is represented twice.
-/
theorem q6_directed_edge_count :
    Fintype.card DirectedEdge = 384 := by
  simp [DirectedEdge, Vertex, Coordinate]

/-- Handshake count: 64 vertices of degree 6 give 192 undirected edges. -/
theorem q6_undirected_edge_count_from_handshake :
    (64 * 6) / 2 = 192 := by
  norm_num


-- ============================================================
-- DISCRETE DIVERGENCE AND THE LAPLACIAN IDENTITY
-- ============================================================

/--
The symmetrized discrete divergence of a current.
Each coordinate direction compares the current at a vertex
with the current on the reversed incidence.
-/
def discreteDivergence (J : Current) (v : Vertex) : ℝ :=
  ∑ i : Coordinate, (J (v, i) - J (flipVertex v i, i))

/-- The current obtained by taking the discrete gradient. -/
def gradientCurrent (f : Potential) : Current :=
  fun e => gradient f e

/--
For the doubled directed-incidence convention, divergence of
the gradient is minus twice the positive graph Laplacian.
The factor two occurs because every undirected edge is represented
by its two opposite directed incidences.
-/
theorem divergence_gradient_eq_neg_two_laplacian
    (f : Potential) (v : Vertex) :
    discreteDivergence (gradientCurrent f) v =
      -2 * laplacian f v := by
  unfold discreteDivergence gradientCurrent laplacian
  calc
    (∑ i : Coordinate,
        (gradient f (v, i) -
          gradient f (flipVertex v i, i))) =
      ∑ i : Coordinate,
        (-2 * (f v - f (flipVertex v i))) := by
          apply Finset.sum_congr rfl
          intro i hi
          simp [gradient, edgeTarget, flipVertex_involutive]
          ring
    _ = -2 * (∑ i : Coordinate,
        (f v - f (flipVertex v i))) := by
          rw [← Finset.mul_sum]

/-- A gradient current has zero circulation on every coordinate plaquette. -/
def IsGradientCurrent (J : Current) : Prop :=
  ∃ f : Potential, J = gradientCurrent f

/--
The divergence-gradient identity also identifies the graph Laplacian
as the negative half-divergence of the gradient current.
-/
theorem laplacian_eq_neg_half_divergence
    (f : Potential) (v : Vertex) :
    laplacian f v =
      (-1 / 2 : ℝ) *
        discreteDivergence (gradientCurrent f) v := by
  rw [divergence_gradient_eq_neg_two_laplacian]
  ring


-- ============================================================
-- KERNEL OF THE Q6 GRAPH LAPLACIAN: CONNECTIVITY AND ZERO ENERGY
-- ============================================================

/-- The Laplacian vanishes at every vertex. -/
def IsHarmonic (f : Potential) : Prop :=
  ∀ v : Vertex, laplacian f v = 0

/-- A potential is constant if all its values agree. -/
def IsConstantPotential (f : Potential) : Prop :=
  ∃ c : ℝ, ∀ v : Vertex, f v = c

/-- The Boolean vertex obtained by flipping a finite set
    of coordinates. -/
def flipCoordinates (v : Vertex) (s : Finset Coordinate) : Vertex :=
  fun k => if k ∈ s then !v k else v k

/-- Flipping a coordinate not in the set leaves the vertex
    unchanged in that coordinate. -/
theorem flipCoordinates_apply_not_mem
    (v : Vertex) (s : Finset Coordinate)
    (k : Coordinate) (h : k ∉ s) :
    flipCoordinates v s k = v k := by
  simp [flipCoordinates, h]

/-- Flipping a coordinate in the set reverses its Boolean value. -/
theorem flipCoordinates_apply_mem
    (v : Vertex) (s : Finset Coordinate)
    (k : Coordinate) (h : k ∈ s) :
    flipCoordinates v s k = !v k := by
  simp [flipCoordinates, h]

/-- The set of coordinates on which two vertices differ. -/
def differingCoordinates (v w : Vertex) : Finset Coordinate :=
  Finset.univ.filter (fun i => v i ≠ w i)

/-- Flipping precisely the differing coordinates transforms
    one Boolean vertex into the other. -/
theorem flipCoordinates_differing
    (v w : Vertex) :
    flipCoordinates v (differingCoordinates v w) = w := by
  funext k
  simp [flipCoordinates, differingCoordinates]
  by_cases h : v k = w k
  · simp [h]
  · cases hv : v k <;> cases hw : w k <;> simp_all

/-- Every vertex can be reached from any other by coordinate flips. -/
theorem q6_connected_by_flips
    (v w : Vertex) :
    ∃ s : Finset Coordinate,
      flipCoordinates v s = w := by
  exact ⟨differingCoordinates v w, flipCoordinates_differing v w⟩

/-- Every summand of the Dirichlet energy is nonnegative. -/
theorem dirichletEnergy_summand_nonneg
    (f : Potential) (v : Vertex) (i : Coordinate) :
    0 ≤ (f (flipVertex v i) - f v) ^ 2 := by
  exact sq_nonneg _

/--
A zero Dirichlet energy forces every coordinate-edge
difference to vanish.
-/
theorem dirichletEnergy_zero_implies_edge_equal
    (f : Potential)
    (hE : dirichletEnergy f = 0) :
    ∀ v : Vertex, ∀ i : Coordinate,
      f (flipVertex v i) = f v := by
  intro v i
  unfold dirichletEnergy at hE

  have hInnerNonneg (x : Vertex) :
      0 ≤ ∑ j : Coordinate,
        (f (flipVertex x j) - f x) ^ 2 := by
    apply Finset.sum_nonneg
    intro j _hj
    exact sq_nonneg _

  have hInner :
      (f (flipVertex v i) - f v) ^ 2 ≤
        ∑ j : Coordinate,
          (f (flipVertex v j) - f v) ^ 2 := by
    exact Finset.single_le_sum
      (fun j _hj => sq_nonneg
        (f (flipVertex v j) - f v))
      (Finset.mem_univ i)

  have hOuter :
      (∑ j : Coordinate,
        (f (flipVertex v j) - f v) ^ 2) ≤
        ∑ x : Vertex, ∑ j : Coordinate,
          (f (flipVertex x j) - f x) ^ 2 := by
    exact Finset.single_le_sum
      (fun x _hx => hInnerNonneg x)
      (Finset.mem_univ v)

  have hTerm :
      (f (flipVertex v i) - f v) ^ 2 ≤ 0 := by
    calc
      (f (flipVertex v i) - f v) ^ 2
          ≤ ∑ j : Coordinate,
              (f (flipVertex v j) - f v) ^ 2 := hInner
      _ ≤ ∑ x : Vertex, ∑ j : Coordinate,
              (f (flipVertex x j) - f x) ^ 2 := hOuter
      _ = 0 := hE

  have hZero :
      (f (flipVertex v i) - f v) ^ 2 = 0 :=
    le_antisymm hTerm (sq_nonneg _)

  have hDiff :
      f (flipVertex v i) - f v = 0 := by
    nlinarith [hZero]

  linarith



/-- A harmonic potential has zero weighted Laplacian sum. -/
theorem harmonic_weighted_laplacian_sum_zero
    (f : Potential)
    (hH : IsHarmonic f) :
    (∑ v : Vertex, f v * laplacian f v) = 0 := by
  apply Finset.sum_eq_zero
  intro v hv
  simp [hH v]



/-- The coordinate flip is an involutive equivalence of Q6 vertices. -/
def flipEquiv (i : Coordinate) : Vertex ≃ Vertex where
  toFun := fun v => flipVertex v i
  invFun := fun v => flipVertex v i
  left_inv := by
    intro v
    exact flipVertex_involutive v i
  right_inv := by
    intro v
    exact flipVertex_involutive v i

/-- Summing a function after a coordinate flip preserves its sum. -/
theorem sum_flip_eq_sum
    (g : Vertex → ℝ) (i : Coordinate) :
    (∑ v : Vertex, g (flipVertex v i)) =
      ∑ v : Vertex, g v := by
  exact Equiv.sum_comp (flipEquiv i) g


/-- Reversing a coordinate incidence negates the discrete gradient. -/
theorem gradient_flip (f : Potential) (v : Vertex) (i : Coordinate) :
    gradient f (flipVertex v i, i) =
      - gradient f (v, i) := by
  simp [gradient, edgeTarget, flipVertex_involutive]

/-- Vertex inner product on real-valued Q6 potentials. -/
def vertexInnerProduct (f g : Potential) : ℝ :=
  ∑ v : Vertex, f v * g v

/-- Edge inner product on real-valued Q6 currents. -/
def edgeInnerProduct (J K : Current) : ℝ :=
  ∑ v : Vertex, ∑ i : Coordinate, J (v, i) * K (v, i)

/-- Symmetry of the vertex inner product. -/
theorem vertexInnerProduct_comm (f g : Potential) :
    vertexInnerProduct f g = vertexInnerProduct g f := by
  unfold vertexInnerProduct
  apply Finset.sum_congr rfl
  intro v hv
  ring

/-- Symmetry of the edge inner product. -/
theorem edgeInnerProduct_comm (J K : Current) :
    edgeInnerProduct J K = edgeInnerProduct K J := by
  unfold edgeInnerProduct
  apply Finset.sum_congr rfl
  intro v hv
  apply Finset.sum_congr rfl
  intro i hi
  ring

/-- Nonnegativity of the squared vertex norm. -/
theorem vertexInnerProduct_self_nonneg (f : Potential) :
    0 ≤ vertexInnerProduct f f := by
  unfold vertexInnerProduct
  apply Finset.sum_nonneg
  intro v hv
  exact mul_self_nonneg (f v)

/-- Nonnegativity of the squared edge norm. -/
theorem edgeInnerProduct_self_nonneg (J : Current) :
    0 ≤ edgeInnerProduct J J := by
  unfold edgeInnerProduct
  apply Finset.sum_nonneg
  intro v hv
  apply Finset.sum_nonneg
  intro i hi
  exact mul_self_nonneg (J (v, i))

/-- The sum of squared potential values is invariant under a flip. -/
theorem sum_sq_flip_eq_sum_sq
    (f : Potential) (i : Coordinate) :
    (∑ v : Vertex, (f (flipVertex v i)) ^ 2) =
      ∑ v : Vertex, (f v) ^ 2 := by
  exact sum_flip_eq_sum (fun v => (f v) ^ 2) i

/-- Cancellation of squared potential values for one coordinate. -/
theorem sum_sq_flip_difference_zero
    (f : Potential) (i : Coordinate) :
    (∑ v : Vertex,
      ((f v) ^ 2 - (f (flipVertex v i)) ^ 2)) = 0 := by
  rw [Finset.sum_sub_distrib]
  rw [sum_sq_flip_eq_sum_sq]
  ring

/-- Cancellation of squared potential values over all coordinates. -/
theorem total_sum_sq_flip_eq
    (f : Potential) :
    (∑ v : Vertex, ∑ i : Coordinate,
      ((f v) ^ 2 - (f (flipVertex v i)) ^ 2)) = 0 := by
  rw [Finset.sum_comm]
  apply Finset.sum_eq_zero
  intro i hi
  exact sum_sq_flip_difference_zero f i

/--
The discrete integration-by-parts identity:
the weighted Laplacian sum equals half the Dirichlet energy.
-/
theorem weighted_laplacian_eq_half_dirichletEnergy
    (f : Potential) :
    (∑ v : Vertex, f v * laplacian f v) =
      (1 / 2 : ℝ) * dirichletEnergy f := by

  have hpoint (v : Vertex) (i : Coordinate) :
      2 * (f v * (f v - f (flipVertex v i))) =
        (f (flipVertex v i) - f v) ^ 2 +
          ((f v) ^ 2 - (f (flipVertex v i)) ^ 2) := by
    ring

  have hsum :
      2 * (∑ v : Vertex, ∑ i : Coordinate,
        f v * (f v - f (flipVertex v i))) =
      ∑ v : Vertex, ∑ i : Coordinate,
        ((f (flipVertex v i) - f v) ^ 2 +
          ((f v) ^ 2 - (f (flipVertex v i)) ^ 2)) := by
    rw [Finset.mul_sum]
    apply Finset.sum_congr rfl
    intro v hv
    rw [Finset.mul_sum]
    apply Finset.sum_congr rfl
    intro i hi
    exact hpoint v i

  have hcancel :
      (∑ v : Vertex, ∑ i : Coordinate,
        ((f v) ^ 2 - (f (flipVertex v i)) ^ 2)) = 0 :=
    total_sum_sq_flip_eq f

  have hsplit :
      (∑ v : Vertex, ∑ i : Coordinate,
        ((f (flipVertex v i) - f v) ^ 2 +
          ((f v) ^ 2 - (f (flipVertex v i)) ^ 2))) =
      dirichletEnergy f := by
    calc
      (∑ v : Vertex, ∑ i : Coordinate,
          ((f (flipVertex v i) - f v) ^ 2 +
            ((f v) ^ 2 - (f (flipVertex v i)) ^ 2)))
          =
        (∑ v : Vertex, ∑ i : Coordinate,
          (f (flipVertex v i) - f v) ^ 2) +
        (∑ v : Vertex, ∑ i : Coordinate,
          ((f v) ^ 2 - (f (flipVertex v i)) ^ 2)) := by
            simp_rw [Finset.sum_add_distrib]
      _ = dirichletEnergy f := by
            unfold dirichletEnergy
            rw [hcancel]
            ring

  have hmain :
      2 * (∑ v : Vertex, ∑ i : Coordinate,
        f v * (f v - f (flipVertex v i))) =
      dirichletEnergy f := by
    calc
      2 * (∑ v : Vertex, ∑ i : Coordinate,
          f v * (f v - f (flipVertex v i)))
          =
        ∑ v : Vertex, ∑ i : Coordinate,
          ((f (flipVertex v i) - f v) ^ 2 +
            ((f v) ^ 2 - (f (flipVertex v i)) ^ 2)) := hsum
      _ = dirichletEnergy f := hsplit

  unfold laplacian
  simp_rw [Finset.mul_sum]
  change
    (∑ v : Vertex, ∑ i : Coordinate,
      f v * (f v - f (flipVertex v i))) =
      (1 / 2 : ℝ) * dirichletEnergy f
  nlinarith [hmain]


/--
A potential invariant under every coordinate flip is constant on Q6.
-/
theorem edge_invariant_implies_constant
    (f : Potential)
    (hEdge : ∀ v : Vertex, ∀ i : Coordinate,
      f (flipVertex v i) = f v) :
    IsConstantPotential f := by
  let v₀ : Vertex := fun _ => false

  have hPath (v : Vertex) (s : Finset Coordinate) :
      f (flipCoordinates v s) = f v := by
    induction s using Finset.induction_on with
    | empty =>
        simp [flipCoordinates]
    | @insert i s hi ih =>
        have hflip :
            flipCoordinates v (insert i s) =
              flipVertex (flipCoordinates v s) i := by
          funext k
          by_cases hki : k = i
          · subst k
            simp [flipCoordinates, flipVertex, hi]
          · simp [flipCoordinates, flipVertex, Finset.mem_insert, hki]
        rw [hflip]
        calc
          f (flipVertex (flipCoordinates v s) i) =
              f (flipCoordinates v s) := hEdge _ _
          _ = f v := ih

  refine ⟨f v₀, ?_⟩
  intro w
  obtain ⟨s, hs⟩ := q6_connected_by_flips v₀ w
  have h := hPath v₀ s
  rw [hs] at h
  exact h


/--
The kernel of the positive graph Laplacian on Q6
consists exactly of the constant potentials.
-/
theorem harmonic_iff_constant
    (f : Potential) :
    IsHarmonic f ↔ IsConstantPotential f := by
  constructor
  · intro hH
    have hWeighted :
        (∑ v : Vertex, f v * laplacian f v) = 0 :=
      harmonic_weighted_laplacian_sum_zero f hH

    rw [weighted_laplacian_eq_half_dirichletEnergy] at hWeighted

    have hEnergy : dirichletEnergy f = 0 := by
      nlinarith [hWeighted]

    have hEdges :=
      dirichletEnergy_zero_implies_edge_equal f hEnergy

    exact edge_invariant_implies_constant f hEdges

  · intro hConstant
    obtain ⟨c, hc⟩ := hConstant
    have hConst : f = constantPotential c := by
      funext v
      exact hc v
    intro v
    rw [hConst]
    exact laplacian_constant c v


/-- Change of variables under a coordinate flip, including the current. -/
theorem flip_sum_current
    (f : Potential) (J : Current) (i : Coordinate) :
    (∑ v : Vertex, f (flipVertex v i) * J (v, i)) =
      ∑ v : Vertex, f v * J (flipVertex v i, i) := by
  classical
  calc
    (∑ v : Vertex, f (flipVertex v i) * J (v, i)) =
        ∑ v : Vertex,
          (fun w : Vertex => f w * J (flipVertex w i, i))
            (flipVertex v i) := by
      apply Finset.sum_congr rfl
      intro v hv
      simp [flipVertex_involutive]
    _ = ∑ v : Vertex, f v * J (flipVertex v i, i) := by
      exact sum_flip_eq_sum
        (fun w : Vertex => f w * J (flipVertex w i, i)) i

/-- Coordinate-wise discrete integration by parts. -/
theorem discrete_integration_by_parts_coordinate
    (f : Potential) (J : Current) (i : Coordinate) :
    (∑ v : Vertex,
      (f (flipVertex v i) - f v) * J (v, i)) =
    -(∑ v : Vertex,
      f v * (J (v, i) - J (flipVertex v i, i))) := by
  classical
  calc
    (∑ v : Vertex,
      (f (flipVertex v i) - f v) * J (v, i))
        =
      (∑ v : Vertex,
        f (flipVertex v i) * J (v, i)) -
      (∑ v : Vertex, f v * J (v, i)) := by
        rw [← Finset.sum_sub_distrib]
        apply Finset.sum_congr rfl
        intro v hv
        ring
    _ =
      (∑ v : Vertex, f v * J (flipVertex v i, i)) -
      (∑ v : Vertex, f v * J (v, i)) := by
        rw [flip_sum_current]
    _ =
      ∑ v : Vertex,
        (f v * J (flipVertex v i, i) -
          f v * J (v, i)) := by
        rw [Finset.sum_sub_distrib]
    _ =
      ∑ v : Vertex,
        (-(f v * (J (v, i) - J (flipVertex v i, i)))) := by
        apply Finset.sum_congr rfl
        intro v hv
        ring
    _ =
      -(∑ v : Vertex,
        f v * (J (v, i) - J (flipVertex v i, i))) := by
        rw [Finset.sum_neg_distrib]

/-- Discrete integration by parts on the six-dimensional cube. -/
theorem discrete_integration_by_parts
    (f : Potential) (J : Current) :
    edgeInnerProduct (gradientCurrent f) J =
      - vertexInnerProduct f (fun v => discreteDivergence J v) := by
  classical
  unfold edgeInnerProduct vertexInnerProduct
  unfold gradientCurrent gradient discreteDivergence
  simp only [edgeTarget]
  calc
    (∑ v : Vertex, ∑ i : Coordinate,
      (f (flipVertex v i) - f v) * J (v, i))
        =
      ∑ i : Coordinate, ∑ v : Vertex,
        (f (flipVertex v i) - f v) * J (v, i) := by
          exact Finset.sum_comm
    _ =
      ∑ i : Coordinate,
        -(∑ v : Vertex,
          f v * (J (v, i) - J (flipVertex v i, i))) := by
          apply Finset.sum_congr rfl
          intro i hi
          exact discrete_integration_by_parts_coordinate f J i
    _ =
      -(∑ i : Coordinate, ∑ v : Vertex,
        f v * (J (v, i) - J (flipVertex v i, i))) := by
          rw [Finset.sum_neg_distrib]
    _ =
      -(∑ v : Vertex, ∑ i : Coordinate,
        f v * (J (v, i) - J (flipVertex v i, i))) := by
          congr 1
          exact Finset.sum_comm
    _ =
      -(∑ v : Vertex, f v *
        (∑ i : Coordinate,
          (J (v, i) - J (flipVertex v i, i)))) := by
          apply congrArg (fun x : ℝ => -x)
          apply Finset.sum_congr rfl
          intro v hv
          rw [Finset.mul_sum]

end Q6Kirchhoff


-- ============================================================
-- ZERO-ENERGY KERNEL: GLOBAL CONSTANCY ON THE CONNECTED Q6 GRAPH
-- ============================================================

/-- Flipping an inserted coordinate is the same as first flipping
    the old finite set and then flipping the inserted coordinate. -/
theorem flipCoordinates_insert
    (v : Vertex) (s : Finset Coordinate)
    (i : Coordinate) (hi : i ∉ s) :
    flipCoordinates v (insert i s) =
      flipVertex (flipCoordinates v s) i := by
  funext k
  by_cases hki : k = i
  · subst k
    simp [flipCoordinates, flipVertex, hi]
  · simp [flipCoordinates, flipVertex, hki, Finset.mem_insert, hki]

/-- If a potential has equal values across every Q6 edge,
    then it is invariant under flipping any finite set of coordinates. -/
theorem flipCoordinates_preserves_potential
    (f : Potential)
    (hedge : ∀ v : Vertex, ∀ i : Coordinate,
      f (flipVertex v i) = f v)
    (v : Vertex) (s : Finset Coordinate) :
    f (flipCoordinates v s) = f v := by
  induction s using Finset.induction_on with
  | empty =>
      change f v = f v
      rfl
  | @insert i s hi ih =>
      rw [flipCoordinates_insert v s i hi]
      rw [hedge (flipCoordinates v s) i]
      exact ih

/-- Zero Dirichlet energy is equivalent to being constant on all
    64 vertices of Q6. This is the global kernel statement, not
    merely the vanishing of each edge difference. -/
theorem dirichletEnergy_zero_iff_constant
    (f : Potential) :
    dirichletEnergy f = 0 ↔ IsConstantPotential f := by
  constructor
  · intro hE
    let v₀ : Vertex := fun _ => false
    refine ⟨f v₀, ?_⟩
    intro w
    have hedge :=
      dirichletEnergy_zero_implies_edge_equal f hE
    rw [← flipCoordinates_differing v₀ w]
    exact flipCoordinates_preserves_potential f hedge v₀
      (differingCoordinates v₀ w)
  · rintro ⟨c, hc⟩
    unfold dirichletEnergy
    simp [hc]


namespace Q6Kirchhoff

-- ============================================================
-- FINITE REAL INNER PRODUCT ON Q6 POTENTIALS
-- ============================================================

/-- Canonical real inner product on the finite vertex space of Q6. -/
def q6InnerProduct (f g : Potential) : ℝ :=
  ∑ v : Vertex, f v * g v

/-- Symmetry of the Q6 inner product. -/
theorem q6InnerProduct_comm (f g : Potential) :
    q6InnerProduct f g = q6InnerProduct g f := by
  unfold q6InnerProduct
  apply Finset.sum_congr rfl
  intro v hv
  ring

/-- Additivity in the first argument. -/
theorem q6InnerProduct_add_left (f g h : Potential) :
    q6InnerProduct (fun v => f v + g v) h =
      q6InnerProduct f h + q6InnerProduct g h := by
  unfold q6InnerProduct
  rw [← Finset.sum_add_distrib]
  apply Finset.sum_congr rfl
  intro v hv
  ring

/-- Homogeneity in the first argument. -/
theorem q6InnerProduct_smul_left (a : ℝ) (f g : Potential) :
    q6InnerProduct (fun v => a * f v) g =
      a * q6InnerProduct f g := by
  unfold q6InnerProduct
  simp_rw [show ∀ v, (a * f v) * g v = a * (f v * g v) from
    fun v => by ring]
  rw [Finset.mul_sum]

/-- Nonnegativity of the squared norm. -/
theorem q6InnerProduct_self_nonneg (f : Potential) :
    0 ≤ q6InnerProduct f f := by
  unfold q6InnerProduct
  apply Finset.sum_nonneg
  intro v hv
  exact mul_self_nonneg (f v)

/-- The squared norm is the sum of the pointwise squares. -/
theorem q6InnerProduct_self_eq_sum_sq (f : Potential) :
    q6InnerProduct f f = ∑ v : Vertex, (f v) ^ 2 := by
  unfold q6InnerProduct
  apply Finset.sum_congr rfl
  intro v hv
  ring

end Q6Kirchhoff
