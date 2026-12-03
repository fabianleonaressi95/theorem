# Q6–D5–Jitterbug–Pellis bridge: exact combinatorics and kinematic tests (2026-12-03)

## Status

This note builds a precise bridge between the Q6/D5 work and the Jitterbug/HEUREKA mechanism, while separating exact graph facts from unproved mechanical identifications.

**Main result:** the adjacency graph of the eight triangular Jitterbug panels is the cube graph Q3. A coordinate Q3 subcube embeds in Q6. The D5 Weyl action already constructed on Q6 contains a faithful W(D3) subgroup acting on that Q3 subcube; this subgroup has order 24. This gives an exact combinatorial/symmetry bridge to the 24-element HEUREKA symmetry group reported by Stachel. Equality of the concrete spatial representations, and a lift of the action along the continuous Jitterbug motions, remain to be tested.

## 1. The Jitterbug panel graph is Q3

The standard Jitterbug/HEUREKA construction has eight equilateral triangular panels. Each panel is adjacent to three others across its three shared joints/edges. The dual graph of the regular octahedron is the cube: its eight triangular faces become the eight cube vertices, and its twelve shared edges become the twelve cube edges.

Thus, with panels labelled by sign triples,
\[
  p_\epsilon,\qquad \epsilon=(\epsilon_1,\epsilon_2,\epsilon_3)\in\{-1,+1\}^3,
\]
two panels are adjacent exactly when their labels differ in one coordinate:
\[
  p_\epsilon\sim p_{\epsilon'}\iff
  d_H(\epsilon,\epsilon')=1.
\]
This is an exact graph isomorphism
\[
  G_{\rm panels}\cong Q_3,
  \qquad |V|=8,\quad |E|=12,\quad \deg=3.
\]
The twelve shared panel joints/edges therefore correspond to the twelve Q3 edges. This is the mechanical incidence graph; it is not yet a statement about joint axes or motion.

## 2. Embed this Q3 as a coordinate subcube of Q6

Use the sign representation of the hypercube:
\[
 Q_6=\{-1,+1\}^6,\qquad
 \epsilon\longmapsto
 \iota(\epsilon)=(\epsilon_1,\epsilon_2,\epsilon_3,+1,+1,+1).
\]
The image is an induced Q3 subgraph of Q6. Its eight vertices and twelve internal edges are exactly the panel-incidence graph above.

The D5 construction in PR #736 acts by even signed permutations on the first five coordinates and fixes coordinate six. Inside it, take the subgroup acting by even signed permutations on coordinates 1,2,3 and fixing coordinates 4,5,6:
\[
 W(D_3)=
 \{\text{signed permutations of }(x_1,x_2,x_3)
       \text{ with an even number of sign flips}\}.
\]
It preserves the embedded Q3 and has order
\[
 |W(D_3)|=2^{3-1}3!=24.
\]
The action is faithful on the eight Q3 vertices. The exact enumeration and edge-preservation checks are implemented in `scripts/audit_jitterbug_q3_wd3.py` and covered by `tests/test_jitterbug_q3_wd3.py`. In three dimensions this is the orientation-preserving octahedral/cubic rotation group. Consequently there is an exact subgroup chain
\[
 W(D_3)\cong S_4
 \hookrightarrow W(D_5)
 \hookrightarrow \operatorname{Aut}(Q_6),
\]
with the first group acting on the Jitterbug panel graph.

**Important distinction:** Stachel reports a 24-element symmetry group for the HEUREKA polyhedron and describes its action through even permutations of four face-axes, together with the corresponding central-inversion products. Equality of that full spatial action with the particular W(D3) representation above is not asserted here. The matching order and Q3 incidence graph motivate an explicit representation/intertwiner test; they do not prove it.

## 3. What Stachel actually establishes about the motions

Stachel's *The HEUREKA-Polyhedron* (1991) describes two distinct one-parameter motions:

- \(M_O\): the octahedral branch, with the regular octahedron, icosahedral positions and cuboctahedron along the motion;
- \(M_T\): the tetrahedral branch, converting a twofold-covered regular tetrahedron through a truncated tetrahedron to an octahedral configuration.

The paper's theorem states that both \(M_O\) and \(M_T\) are constrained motions of the HEUREKA polyhedron. It does **not** identify them with one another. It also notes that the original Jitterbug's \(M_T\) motion had been recognized by Verheyen.

For \(M_O\), Stachel gives the edge-division parameter \(t\), the inscribed-triangle side length
\[
  \ell(t)=\sqrt{3t^2-3t+1},
\]
and the rotation angle \(\tau\):
\[
 \sin\tau=\frac{t\sqrt3}{2\ell(t)},\qquad
 \cos\tau=\frac{2-3t}{2\ell(t)},\qquad
 \tan\tau=\frac{t\sqrt3}{2-3t}.
\]
The identity \(\sin^2\tau+\cos^2\tau=1\) follows exactly from
\[
  3t^2+(2-3t)^2=4(3t^2-3t+1).
\]
At \(t=1/2\), the triangular faces form the cuboctahedral position. At
\(t=(\sqrt5-1)/2\) and \(t=(3-\sqrt5)/2\), Stachel identifies the icosahedral positions.

A local vertex trajectory on this branch is explicitly parameterized in the paper by
\[
 a_{13}(\tau)=
 \left(
 \frac23\sin2\tau,\;
 \frac13+\frac23\cos2\tau,\;
 \frac{2\sqrt2}{3}\sin\tau
 \right),
 \qquad 0\leq\tau\leq\frac{2\pi}{3}.
\]
Its derivative is
\[
 \dot a_{13}(\tau)=
 \left(
 \frac43\cos2\tau,\;
 -\frac43\sin2\tau,\;
 \frac{2\sqrt2}{3}\cos\tau
 \right).
\]
This gives a concrete test trajectory and tangent vector for a future panel-level velocity audit. The parameter \(t\) and the local trajectory parameter \(\tau\) should not be conflated without the explicit relation used in the paper's construction.

For \(M_T\), Stachel derives a distinct second solution of the face-plane constraints. Opposite face planes coincide in pairs to form the planes of a regular tetrahedron; the intermediate truncated-tetrahedron position occurs when the vertices divide tetrahedron edges into three equal spaces (ratio \(r=1:2\)). This branch must be modelled independently.

## 4. The actual mechanical bridge: shared-vertex velocity constraints

Represent panel \(a\) at configuration \(q\) as a rigid triangle with translational and angular velocity \((v_a,\omega_a)\). For a shared spherical joint at spatial point \(x_{ab}(q)\), the two incident panels must assign the same point velocity:
\[
 v_a+\omega_a\times x_{ab}
 =
 v_b+\omega_b\times x_{ab}.
\]
For a HEUREKA special joint, replace this spherical-joint equation by the correct two-degree-of-freedom joint constraint, including its permitted relative angular motion about the prescribed axes. Do not silently use the spherical-joint constraint for the HEUREKA joint.

Collect all independent joint constraints into
\[
 J(q)\,\dot q=0.
\]
A candidate one-parameter motion \(q(s)\) is kinematically admissible only if
\[
 J(q(s))\,q'(s)=0
\]
throughout the branch, with the rigid-panel lengths and joint-axis constraints also satisfied.

The immediate reproducible audit should therefore:

1. assign the eight panels to Q3 vertices and the twelve panel adjacencies to Q3 edges;
2. choose consistent oriented panel frames and shared-joint coordinates;
3. derive the joint constraint Jacobian, distinguishing spherical joints from HEUREKA's special joints;
4. insert the \(M_O\) and \(M_T\) configuration curves separately;
5. verify the velocity constraints at every shared joint, not only at sampled points;
6. compute the nullity/rank of \(J(q)\) along each branch and detect singular or bifurcation configurations;
7. test whether the 24-element Q3/W(D3) action permutes panels and joint constraints equivariantly.

The shared-point equation is necessary but not sufficient by itself: it must be combined with the actual joint-axis and rigid-panel constraints.

## 5. Relation to Pellis and the transfer matrix

The Pellis tetrahedral transfer matrix
\[
 M_T^{\rm Pellis}=
 \begin{pmatrix}0&0&1\\1&0&0\\0&1&1\end{pmatrix},
 \qquad \chi(x)=x^3-x^2-1,
\]
is an algebraic transfer operator. Stachel's mechanical branch \(M_T\) is a one-parameter family of spatial configurations. The shared label \(M_T\) does not identify these objects.

A valid bridge would require a constructed state space for the mechanical branch and a map \(T\) satisfying a specified intertwining or transport law, for example
\[
  \mathcal U(s_2,s_1)\,T(q(s_1))
  =T(q(s_2))\,M_T^{\rm Pellis}
\]
(or another explicitly motivated law). No such map is established in this note. In particular, no eigenvalue of the Pellis matrix is being identified with a Jitterbug angle, frequency, or mechanical eigenmode.

## 6. What this establishes, and what it does not

| Statement | Status |
|---|---|
| Eight Jitterbug panels and twelve adjacencies have Q3 incidence graph | **EXACT COMBINATORIAL IDENTIFICATION** |
| Coordinate Q3 embeds as an induced subgraph of Q6 | **EXACT CERTIFICATE** |
| W(D5) contains a faithful W(D3) subgroup preserving this Q3 | **EXACT GROUP-THEORETIC CONSTRUCTION** |
| The subgroup has order 24 and acts faithfully on the eight panels | **EXACT CERTIFICATE** |
| The W(D3) enumeration and Q3 edge preservation have repository regression tests | **IMPLEMENTED; CI NOT YET REPORTED** |
| The resulting action equals Stachel's full spatial HEUREKA symmetry representation | **CANDIDATE / TO COMPARE** |
| The W(D3) action lifts to the full continuous \(M_O\) and \(M_T\) mechanisms | **OPEN** |
| Shared-vertex velocity compatibility has been verified for all panels | **OPEN** |
| Pellis's algebraic \(M_T^{\rm Pellis}\) is the mechanical \(M_T\) | **OPEN; NOT ASSUMED** |
| The Jitterbug derives Wyler's volume or \(\alpha_{\rm fs}\) | **OPEN; NO CLAIM** |

## 7. Immediate falsification criteria

The proposed bridge must be weakened or rejected if any of the following occurs:

- the panel adjacency graph of the chosen physical model is not Q3;
- the proposed W(D3) action fails to preserve panel labels, incidence, joint types or oriented joint axes;
- the 24-element abstract group actions have different permutation characters or cannot be intertwined on the panel/joint data;
- the panel-level Jacobian has no one-dimensional null direction along a claimed regular motion;
- a candidate \(M_O\) or \(M_T\) curve violates a shared-joint velocity or rigid-panel constraint;
- the proposed transfer map to Pellis's matrix cannot satisfy its stated intertwining equation.

## References

- H. Stachel, “The HEUREKA-Polyhedron,” *Colloquia Mathematica Societatis János Bolyai* 63, *Intuitive Geometry* (Szeged, 1991), pp. 447–459. The paper defines \(M_O\), derives the explicit vertex trajectory, identifies the second motion \(M_T\), and states that both are constrained motions of HEUREKA. Public copy: https://www.geometrie.tuwien.ac.at/stachel/060_Heureka.pdf
- H. F. Verheyen, *The complete set of Jitterbug transformers and the analysis of their motion*, *Computers & Mathematics with Applications* 17 (1989), 203–250, cited by Stachel.
- G. Kiper and E. Söylemez, “Homothetic Jitterbug-like linkages,” *Mechanism and Machine Theory* 51 (2012), 145–158, DOI: 10.1016/j.mechmachtheory.2011.11.014.
- Related Q6/D5 exact construction: PR #736, https://github.com/fabianleonaressi95/theorem/pull/736

## 8. Numerical screw-theory audit of the octahedral branch M_O

This section turns the shared-vertex condition into an explicit panel-level Jacobian for Stachel's M_O construction.

### 8.1 Reconstructing the eight rigid panels

Take a regular octahedron with vertices
\[
(\pm a,0,0),\quad(0,\pm a,0),\quad(0,0,\pm a),
\qquad a=1/\sqrt2,
\]
so its edge length is one. Its eight faces are indexed by sign triples
\[
f=(s_1,s_2,s_3)\in\{-1,+1\}^3.
\]
In each face, inscribe the equilateral triangle by placing one panel vertex on each of its three edges, using the same oriented edge-division parameter t. The orientation of each face is chosen outward; the parity s_1s_2s_3 determines whether the local interpolation parameter is t or 1-t. This makes the two panels adjacent to any octahedron edge select exactly the same physical point.

The side length before dilation is
\[
\ell(t)=\sqrt{3t^2-3t+1},
\]
as in Stachel. Dilating all points by 1/ell(t) makes all eight panels rigid unit-side equilateral triangles. This produces 8 rigid panels and 12 common panel vertices (the 12 octahedron edges).

### 8.2 Special-joint screw constraints

At a special HEUREKA joint shared by panels f and g, let x be the common spatial point and n_f,n_g the unit normals of the two panel planes. Stachel's special joint uses a connecting sector with two rotational axes perpendicular to the corresponding panel planes. Its instantaneous relative angular velocity must therefore lie in
\[
\operatorname{span}\{n_f,n_g\}.
\]
The four scalar joint constraints are
\[
v_f+\omega_f\times x
=
v_g+\omega_g\times x,
\]
(three point-velocity equations) and
\[
(\omega_f-\omega_g)\cdot(n_f\times n_g)=0,
\]
(one angular equation). Here (v,omega) is the spatial twist, with point velocity v+omega cross x.

Grounding one panel leaves 7×6=42 unknown twist components. Twelve special joints contribute 12×4=48 scalar rows, giving a 48×42 constraint Jacobian J(t). The overconstrained count alone does not determine mobility; its rank must be computed.

### 8.3 Reproducible numerical result

Added:
- `scripts/audit_jitterbug_mo_jacobian.py`
- `tests/test_jitterbug_mo_jacobian.py`

The script reconstructs the eight panels, checks closure at all twelve joints, forms J(t), computes its singular values, and independently differentiates the explicit panel frames along t to test the M_O tangent.

At nine sample values
\[
t\in\{0.05,0.1,0.25,(3-\sqrt5)/2,1/2,
(\sqrt5-1)/2,0.75,0.9,0.95\},
\]
the finite-difference calculation returns:
- 8 panels and 12 special joints;
- Jacobian size 48×42;
- numerical rank 41 and nullity 1 at every sample;
- maximum joint-position mismatch below 10^{-15} in the authoring calculation;
- relative residual ||J(t)q'(t)||/||q'(t)|| below 10^{-9} in the authoring calculation.

The committed regression tests use conservative tolerances (10^{-9} for closure and 10^{-6} for tangent residual). The rank threshold is relative to the largest singular value (10^{-8}).

**Epistemic status:** NUMERICALLY_VERIFIED for the specified reconstructed M_O geometry and the stated two-axis special-joint model. This is stronger than merely checking a few shared-vertex velocities: it checks the full 48×42 instantaneous constraint system and the explicit one-parameter tangent. It is not yet an exact symbolic rank proof, a global integration theorem, or a test of Stachel's separate M_T branch. The result is conditional on the precise joint interpretation stated above; it should be checked against the physical HEUREKA joint drawings before claiming a complete hardware model.

### 8.4 Next falsifiable steps

1. Replace the finite-difference frame derivative with closed-form derivatives in t and certify the null vector symbolically.
2. Prove the rank is 41 on the full open interval, isolating any exceptional parameter values.
3. Build the independent tetrahedral M_T panel construction and its own joint Jacobian; do not infer it from M_O.
4. Compute the induced action of W(D3) on the 12 joints, oriented joint axes and Jacobian rows, and test equivariance.
5. Compare the resulting 24-element panel/joint representation with Stachel's reported even permutations of the four face axes.

The Stachel source explicitly defines the special joints and proves the constrained M_O and M_T branches; it also gives the M_O vertex trajectory used in the earlier section.


## 9. Independent source-level audit of the tetrahedral branch M_T

The tetrahedral branch is audited separately; it is not inferred from the octahedral coordinate construction.

### 9.1 What the primary source establishes exactly

Stachel (1991), pp. 456–457, derives the second solution
\[
a_2=-(a_1-d)=-b_1,\qquad b_2=a_2-d=-a_1.
\]
The opposite face-plane pairs are
\[
(\varepsilon_1,\varepsilon_8),\quad
(\varepsilon_2,\varepsilon_7),\quad
(\varepsilon_3,\varepsilon_6),\quad
(\varepsilon_4,\varepsilon_5).
\]
They coincide pairwise and form the four planes of a regular tetrahedron. The oriented normals to ε1, ε3, ε5, ε7 point outward from that tetrahedron and are opposite to the normals for ε2, ε4, ε6, ε8.

The tetrahedral dihedral angle is π−φ. Since the HEUREKA adjacent-panel angle satisfies
\[
\tan(\varphi/2)=\sqrt2,
\]
the half-angle identity gives
\[
\cos\varphi=\frac{1-2}{1+2}=-\frac13,\qquad
\boxed{\cos(\pi-\varphi)=\frac13}.
\]
This is the regular-tetrahedron dihedral cosine, so the angular compatibility is exact.

Stachel describes the branch as a symmetric pair of regular triangles in each tetrahedron face. The reported configurations are: twofold-covered tetrahedron at edge ratio r=0, truncated tetrahedron at r=1:2, and octahedral configuration at r=1:1. The theorem on p. 456 explicitly states that both M_O and M_T are constrained motions of the HEUREKA polyhedron.

### 9.2 Executable exact consistency checks

Added:
- scripts/audit_jitterbug_mt_source.py
- tests/test_jitterbug_mt_source.py

The audit checks the exact dihedral cosine, the four opposite-plane pairs as a partition of all eight planes, the alternating oriented-normal assignment, the algebraic second-solution relations, and the reported edge-ratio landmarks.

### 9.3 What is not yet verified

This source-level check is not an independent screw-theory verification of the full M_T path. Stachel's text gives the geometric construction and theorem, but the repository does not yet contain a fully reconstructed, parameterized set of eight rigid panel frames for M_T, with all twelve shared-joint coordinates and their oriented axes.

Therefore:
- M_T as a constrained motion is SOURCE-THEOREM CONFIRMED;
- its tetrahedral dihedral compatibility is EXACTLY CHECKED;
- its panel-level Jacobian rank/nullity and explicit tangent residual are OPEN;
- no numerical mobility claim is made for M_T.

This is deliberate. A guessed tetrahedral panel parameterization can pass endpoint checks while failing rigid-panel constraints in the interior. The next valid step is to reconstruct the eight panel frames from Fig. 7–8 and the edge-division construction, then test all twelve joints and the complete Jacobian independently of the M_O implementation.

### 9.4 Combined branch status

| Branch | Source-level status | Panel Jacobian | Mobility claim |
|---|---|---|---|
| M_O | Stachel construction and angle identities confirmed | 48×42; numerical rank 41/nullity 1 at nine samples | NUMERICALLY VERIFIED, conditional on the stated HEUREKA two-axis joint model; not symbolic/global |
| M_T | Second solution, tetrahedral planes, normal orientations and ratio landmarks checked | Not yet reconstructed | SOURCE-THEOREM CONFIRMED; INDEPENDENT NUMERICAL AUDIT OPEN |

The M_O audit was merged in PR #739. The GitHub Actions lookup for its merge commit returned no workflow runs; this report therefore does not claim CI passed. The M_T source-level audit is added separately and does not upgrade the open Jacobian status.
