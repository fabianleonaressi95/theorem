# Q6 unified research programme: Vesica, Fano, equilibrium, Cartan and foam

**Status:** research roadmap / integration index. This file records hypotheses and cross-links; it does not promote proposed identifications to theorems.

**Epistemic labels:** `PROVED`, `EXACT_CERTIFICATE`, `NUMERIC`, `CONDITIONAL`, `PROPOSED`, `OPEN`.

## 1. Guiding principle

Keep the local geometric mechanisms distinct and test their compatibility:
- Vesica geometry supplies an exact (120^\circ) angle in a specific two-circle configuration.
- Balanced three-phase vectors and equal-tension Plateau junctions supply a vector equilibrium with three directions separated by (120^\circ).
- The Fano plane supplies seven points and seven incident triples; its incidence structure is not, by itself, a physical equilibrium law.
- Q6 supplies the 64-state cubical complex and its fibre/coupling architecture.
- Cartan/DEC supplies coframes, transports, curvature, torsion and Hodge operators.

The intended bridge is a sequence of explicit maps and compatibility tests, not a visual identification.

## 2. Vesica, three-phase balance and Plateau equilibrium

### 2.1 Exact vesica angle — PROVED

Take two circles of radius (r), with centres
(C_1=(-r/2,0)), (C_2=(r/2,0)). Their upper intersection is
(P=(0,\sqrt{3}r/2)). Then
[
(C_1-P)\cdot(C_2-P)=-r^2/2,
\qquad |C_1-P|=|C_2-P|=r,
]
so the angle between the two vectors from (P) to the centres is exactly (120^\circ).
The central angles at the circle centres are (60^\circ); do not confuse these angles.

### 2.2 Three-phase balance — PROVED

For (\omega=e^{2\pi i/3}),
[
1+\omega+\omega^2=0.
]
Equivalently, three equal planar vectors at angles (0,2\pi/3,4\pi/3) sum to zero. The common-mode line is spanned by ((1,1,1)); the balanced plane is (x_0+x_1+x_2=0).

### 2.3 Plateau junction — CONDITIONAL on equal film tensions

For three films with equal surface tension (\gamma), force balance gives
(\gamma(t_0+t_1+t_2)=0), hence pairwise angles (120^\circ).
For unequal tensions, use the Neumann triangle; the angles need not be (120^\circ).
In three dimensions, distinguish the three-film Plateau border from the four-border tetrahedral junction.

### 2.4 C3 action on fibres — PROPOSED

If an actual order-three operator (U) acts on a fibre/module, (U^3=I), then after complexification define
[
P_k=\frac13\sum_{j=0}^2\omega^{-kj}U^j,\quad k=0,1,2.
]
Test (LU=UL) for each relevant DEC/sheaf/connection Laplacian (L). Only then does the Fourier decomposition block-diagonalize (L). A (120^\circ) angle alone does not produce a C3 representation.

## 3. Fano plane: incidence versus vector equilibrium

Let (M\in\{0,1\}^{7\times7}) be the Fano point-line incidence matrix, with a fixed ordering. The existing T381 audit records
[
MM^T=M^TM=2I+J.
]
Thus (M) is invertible over \(\mathbb R\): eigenvalues of (2I+J) are (9) on the uniform line and (2) on the six-dimensional sum-zero subspace.

**Important exact obstruction:** assigning one vector (v_p\in\mathbb R^d) to each Fano point and requiring
[
\sum_{p\in L}v_p=0\quad\text{for all seven lines }L
]
means (Mv^{(a)}=0) for every coordinate (a). Since (M) is invertible, this forces every (v_p=0). Therefore the naive global seven-point vector-equilibrium model is impossible except trivially.

The viable next tests are different and must not be conflated:
1. line-dependent local vectors (v_{p,L}), with an explicitly specified compatibility/transport law between lines;
2. Fano incidence as a combinatorial organization of seven local C3 channels, without asserting a single global vector sum;
3. a representation-valued incidence map, with a declared fibre representation and a separately audited kernel;
4. comparison of the Fano Singer action with the geometric C3 action, checking whether the subgroup/action is genuinely present.

Existing exact Fano–Singer work: T381, difference set (D=\{0,1,3\}\subset\mathbb Z_7), cyclic incidence, (MM^T=M^TM=2I+J), (MR=RM), (R^7=I). Its uniform cap channel and six-dimensional sum-zero channel have Gram eigenvalues 9 and 2. T381 also records the no-go boundary: adding the T380 cochain alone does not alter the ordinary (d,d^*\) or scalar Hodge Laplacian.

Reference PR: [#1932 — T379–T381 Jitterbug/Jessen holonomy, Cartan torsion and Fano–Singer reduction](https://github.com/fabianleonaressi95/theorem/pull/1932).

## 4. Q6, fibres, sheaves and discrete Hodge theory

Keep the established Q6 combinatorics fixed: 64 vertices, 192 edges, 240 square faces; the 2-skeleton is simply connected with (H_2\cong\mathbb Z^{111}). Distinguish the 2-skeleton from the full 6-cube, whose 160 three-cells can support a higher-degree Bianchi test.

The Q6 fibre programme must keep separate:
- Fibonacci weights;
- Fano incidence;
- Kristall/geometric adjacency;
- complement/Anti-Twin duality;
- the (1+7+7+49) state-sector decomposition.

Do not collapse these into one coupling matrix without separate maps and invariance checks.

Relevant active work:
- [#1933 — Q6 exact torsion, B6 symmetry and minimal rank-five construction](https://github.com/fabianleonaressi95/theorem/pull/1933).
- [#1932 — T379–T381 Fano–Singer and Jessen/Jitterbug affine holonomy](https://github.com/fabianleonaressi95/theorem/pull/1932).
- [#1937 — T385 teleparallel torsion and Cartan (D_{IV})](https://github.com/fabianleonaressi95/theorem/pull/1937).
- [#1938 — T386 Cartan type-IV and BGTD discrete torsion](https://github.com/fabianleonaressi95/theorem/pull/1938).

## 5. Cartan, (D_{IV}), torsion and the bipyramid

For (D_{IV}^{(4)}=SO_0(4,2)/(SO(4)\times SO(2))), retain the Cartan structure equations
[
R=d\omega+\omega\wedge\omega,\qquad
T=de+\omega\wedge e.
]
Keep the canonical symmetric-space connection, Levi-Civita connection and teleparallel/Weitzenböck connection distinct. In particular, (R^W=0) does not imply (T^W=0), and a Bochner–Weitzenböck curvature term for another connection cannot be attributed automatically to (R^W).

The regular heptagonal bipyramid (B_7) is the low-dimensional calibration model (9 vertices, 21 edges, 14 faces, topology (S^2)). It supports the existing sheaf Example 5.3 reconstruction, Cartan solder-coframe tests and BGTD connection experiment. Keep separate:
- the exact weighted-sheaf cochain complex and its Betti data;
- the curved (SO(2))-twisted operators, for which (D_1^\alpha D_0^\alpha\ne0);
- the original Ricci table reproduction and a genuine Bochner–Weitzenböck identity, still OPEN.

Relevant PRs: [#1936 T384](https://github.com/fabianleonaressi95/theorem/pull/1936), [#1937 T385](https://github.com/fabianleonaressi95/theorem/pull/1937), [#1938 T386](https://github.com/fabianleonaressi95/theorem/pull/1938).

## 6. Foam, Plateau laws and geometric realizations

Keep Apollonian/Kleinian sphere packings distinct from physical soap foams. The latter require films, pressures, surface tension, Plateau borders and junction laws. A candidate energy such as
[
E=\gamma\sum_f A_f+\sum_v p_v(V_v-V_v^{(0)})
]
is only an ansatz until constraints, signs, pressure variables and admissible variations are specified.

Proposed programme:
1. build a genuine foam on (B_7\) or another explicit surface mesh;
2. check triple-junction force balance and curvature/pressure data;
3. encode cells, films and borders in a cellular complex;
4. construct DEC operators and a Cartan coframe/connection;
5. compare the resulting geometry with a map into or toward the closure/boundary of (D_{IV}), without claiming the foam is an intrinsic property of (D_{IV}).

The von Neumann law is for ideal dry planar foams; do not apply it unchanged to a curved surface or a 3D foam. Kelvin and Weaire–Phelan structures are comparison models, not proven global minimizers.

## 7. Other linked research threads — retain, do not silently drop

### 7.1 Jessen/Jitterbug, 600-cell and Frolov chain — OPEN/CONDITIONAL
Continue the kinematic derivation of edge transports and solder coframes from actual linkage/hinge motion. Existing T379–T384 constructions are discrete ansätze/certificates, not yet a physical Jessen/Jitterbug derivation. Keep the 600-cell-to-Q6 chain maps and their equivariance limitations explicit. Do not claim a canonical Frolov identification without a map and checked invariants.

### 7.2 Grassmannian and amplituhedron — PROPOSED
Keep (D_{IV}), its compact dual, real Grassmannian models and Plücker/Klein embeddings distinct. The positive (2\times4) example already constructed is an artificial positive point, not a Q6-derived amplituhedron. A Q6 amplituhedron claim requires an explicit positive configuration, ordered minors, Plücker relations and a proved compatibility with the chosen Q6 symmetry.

### 7.3 Adiprasito, matroids and sheaf restrictions — OPEN
Keep the (S^6) triangulation/Artinian quotient programme separate from the rank-five Q6 edge matroid (M_{12}). The degree map (ell^3:B^2\to B^5) must be checked against the actual graded algebra and its dimension; do not transfer it automatically to a rank-five matroid Chow ring, whose standard top degree is four. Theorem 9.2, local-star restrictions, kernels and multiplication maps need exact hypotheses and independent certificates.

### 7.4 Pellis / GSR / PSU–Anti-Twin shells — CONDITIONAL
Retain the shell scaling, radial Helmholtz problem, and sign audit of the frequency/area/volume powers. For (R_n=R_0\varphi^{-n}), inverse-radius frequency scales as (\varphi^n), not (\varphi^{-n}). Do not use the golden ratio as a fitted law without data and a model. Keep the two Q6 fibre channels, PSU/Anti-Twin map and (1+7+7+49) decomposition explicit; rotational dynamics and the 49-mode generation remain unverified.

### 7.5 Wyler on (D_{IV}), CPQR and boundary kernels — OPEN
Keep the explicit equatorial kernel pullback calculation separate from boundary restriction or fibre integration. The former has a nonconstant (q_4^{1/2}) factor and does not yield a universal normalization constant. CPQR Laurent coefficients and residue cancellations remain to be derived, not assumed. No geometric correction to Wyler is accepted without specifying the measure, kernel, domain and normalization.

### 7.6 Kerr antipodality, Möbius transport and Frolov — PROPOSED
Retain the antipodal sign-exchange proposal as a testable symmetry on the two-sheet/throat variables. Specify the involution, its action on orientation, spinorial transport and holonomy before identifying it with the Anti-Twin map. Preserve the existing Möbius meridian transport and its holonomy obstruction as a separate exact-combinatorial thread.

## 8. Next executable sequence

1. **Fano–C3 algebra audit:** write the exact incidence matrix and prove the real-kernel obstruction above; then define a nontrivial representation-valued or line-local alternative.
2. **Vesica–Plateau comparison:** encode the three unit directions and tension balance, then compare the same local triple with the three-point incidence on each Fano line without identifying the seven lines with one global vector assignment.
3. **Q6 fibre test:** identify an actual order-three action on a specified fibre/module; compute its projectors and test commutation with the relevant Laplacian and connection.
4. **Bipyramid foam/Cartan test:** state a concrete embedding, metric, film areas, tensions, coframe and transports; calculate junction residuals, holonomies and torsion.
5. **Integration:** link these audits to the existing T379–T386 and Q6 PRs; do not merge stacked PRs or change `main` without explicit instruction.

## 9. Verification policy

- Exact integer/rational identities: `EXACT_CERTIFICATE` only after executable audit.
- Floating-point spectra/geometry: `NUMERIC`, with tolerance, embedding and gauge stated.
- Geometric/physical identifications without derivation: `PROPOSED` or `OPEN`.
- A successful workflow verifies only the code and assertions it actually ran; it does not prove the physical interpretation.
