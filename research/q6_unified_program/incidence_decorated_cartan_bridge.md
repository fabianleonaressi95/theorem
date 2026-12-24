# Bridge construction: incidence-decorated discrete Cartan bundle

**Document type:** mathematical architecture and executable research specification.
**Status:** proposed framework with several exact local lemmas. Not a theorem identifying all models.

## 0. Central proposal

The unifying object is an **incidence-decorated discrete Cartan bundle** (IDCB):
[
\mathfrak B=(K,\mathcal E,\mathcal I,\nabla,\vartheta,\mathcal W).
]
Here:
- (K) is a finite cell complex (first test cases: the heptagonal bipyramid (B_7), then the Q6 cubical 2-skeleton);
- (\mathcal E\to K) is a discrete vector bundle/sheaf of local state spaces;
- (\mathcal I) is a local incidence hypergraph, with Fano-plane incidence as a candidate seven-point/seven-triple internal pattern;
- (\nabla) is a transport/connection on the fibres;
- (\vartheta) is a solder/coframe field recording geometric displacement;
- (\mathcal W) is a variational/physical datum (tensions, areas, pressures, shell weights, etc.).

The bridge is not a visual analogy. It consists of structure maps and compatibility equations between these six data.

## 1. The incidence base and its local equilibrium fibres

Let (\mathcal L\) be the seven lines of the Fano plane and (P\) its seven points. The incidence flag set is
[
\mathrm{Fl}(P,\mathcal L)=\{(p,L):p\in L\}.
]
It has 21 flags. Its incidence graph is the Levi graph (14 vertices, 21 edges), a useful base on which to place local channels and transports.

For each line (L=\{p_0,p_1,p_2\}), define a local equilibrium space
[
\mathcal Q_L=\{(f_{p_0L},f_{p_1L},f_{p_2L})\in(\mathbb R^2)^3:
f_{p_0L}+f_{p_1L}+f_{p_2L}=0\}.
]
For equal nonzero magnitudes, the three vectors form a (120^\circ) triple. More generally, unequal magnitudes obey the Neumann force triangle and need not have equal angles.

**Key distinction:** the vectors live on flags ((p,L)), not on points (p) alone. This avoids the false global constraint that one fixed vector per Fano point must sum to zero on all seven lines.

At each point (p), define transition maps between the three incident line channels:
[
P_{(p,L)\to(p,L')}\in G,
]
where (G) is a declared structure group (initially (SO(2)) for planar direction transport, or a representation group acting on a higher-rank fibre). Require
[
P_{L'\to L}=P_{L\to L'}^{-1},\qquad
P_{L''\to L'}P_{L'\to L}P_{L\to L''}=H_p.
]
The point holonomy (H_p) measures failure of the three local channel frames to close. The exact flat case is (H_p=I). A nontrivial holonomy is permitted, but must be measured rather than hidden.

The local force-balance condition is imposed in each line frame:
[
\sum_{p\in L} f_{p,L}=0.
]
Compatibility across lines is imposed by the transports (P), not by identifying all (f_{p,L}) as one global vector.

## 2. Vesica, trifase and Plateau as local models of \(\mathcal Q_L\)

### 2.1 Vesica

For two equal circles of radius (r) whose centres are separated by (r), the vectors from an intersection point to the two centres have angle (120^\circ). This is an exact Euclidean local configuration. The central angles at the circle centres are (60^\circ).

### 2.2 Three-phase balance

For (\omega=e^{2\pi i/3}),
[
1+\omega+\omega^2=0.
]
The common mode in (\mathbb R^3) is (\mathrm{span}(1,1,1)); the balanced plane is (x_0+x_1+x_2=0). The cyclic permutation of the three phases acts on this plane as a rotation by (\pm120^\circ).

### 2.3 Plateau

At an equal-tension triple junction, force balance is
[
\gamma(t_0+t_1+t_2)=0,
]
so the three unit tangent directions are separated by (120^\circ). Unequal tensions require the Neumann triangle. The 3D four-border tetrahedral Plateau law is a distinct local condition.

These are candidate realizations of the same *local equilibrium equation*, not the same physical object.

## 3. Fano incidence: exact algebra and the no-go boundary

Let (M\in\{0,1\}^{7\times7}) be the Fano point-line incidence matrix in a fixed ordering. The existing T381 audit gives
[
MM^T=M^TM=2I+J.
]
Thus (M) is invertible over (\mathbb R), with Gram eigenvalues 9 on the uniform line and 2 on the six-dimensional sum-zero space.

Consequently, if one assigns a single vector (v_p\in\mathbb R^d) to each point and demands (\sum_{p\in L}v_p=0) on every line, then (Mv^{(a)}=0) in each coordinate and all (v_p=0). This rules out the naive global point-vector model.

The flag-local spaces (\mathcal Q_L) above are the proposed replacement. Their global compatibility is a transport/holonomy problem on the Levi graph. This is the first nontrivial Fano–equilibrium bridge to implement.

## 4. Extend the flag bundle over Q6

Let (K_6) be the Q6 cubical 2-skeleton. Its vertices are the 64 binary strings, edges are the 192 Hamming-one transitions, and square 2-cells are the 240 coordinate squares.

Choose a fibre (E_v\cong V) over each vertex and transports
[
g_{uv}:E_u\to E_v
]
on oriented edges, with (g_{vu}=g_{uv}^{-1}). For each square (s=(v_0v_1v_2v_3)), define the ordered holonomy
[
H_s=g_{v_3v_2}g_{v_2v_1}g_{v_1v_0}g_{v_0v_3}.
]
The connection is flat on the 2-skeleton exactly when every (H_s=I).

Attach to each fibre a local incidence channel (\mathcal I_v) or to a selected fibre sector a flag module modelled on the Fano Levi graph. The attachment must be an explicit map
[
\rho_v:\mathbb R[\mathrm{Fl}(P,\mathcal L)]\to\mathrm{End}(E_v)
]
or another declared module map. It must respect the intended symmetry action. Do not assume that all 64 Q6 states carry an identical Fano plane without defining this map.

For a cellular cochain (c\in C^k(K_6;\mathcal E)), define the covariant coboundary (D_\nabla) using incidence signs and edge/face transports. If curvature is nonzero, generally (D_\nabla^2\ne0); record this as curvature obstruction rather than calling it a cochain complex. In the flat case, verify (D_{k+1}D_k=0).

Keep Q6 sectors distinct:
- Fibonacci weights;
- Fano incidence channels;
- Kristall/geometric adjacency;
- complement/Anti-Twin duality;
- orbit decomposition (1+7+7+49).
Any coupling between these channels is an explicit intertwiner to be tested for equivariance.

## 5. Cartan soldering: geometry, torsion and curvature

On each oriented edge (e=(u,v)), define a solder displacement
[
\vartheta(e)\in\mathbb R^n
]
in a chosen local frame. With rotational transport (g_e\in SO(n)), the discrete covariant torsion on a face is the oriented sum of transported edge coframes:
[
T(s)=\sum_{e\subset\partial s}\epsilon(s,e)\,P_{e\to s}\vartheta(e).
]
The rotational curvature is the face holonomy (H_s\). They are different observables:
- (H_s\ne I) detects rotational curvature;
- (T(s)\ne0) detects translational closure failure in the chosen soldering/transport convention.

For a continuous Cartan geometry the corresponding equations are
[
R=d\omega+\omega\wedge\omega,\qquad
T=de+\omega\wedge e.
]
Keep the canonical symmetric-space, Levi-Civita and Weitzenböck connections distinct. In particular (R^W=0) does not imply (T^W=0), and does not determine the curvature term of a Bochner–Weitzenböck identity for a different connection.

For (D_{IV}^{(4)}=SO_0(4,2)/(SO(4)\times SO(2))), a genuine Cartan-type interpretation requires the structure group, isotropy representation, solder form and developing/holonomy data to be specified. A drawing of a foam or a packing is not an intrinsic property of (D_{IV}).

## 6. Foam and variational layer

Let a physical foam provide cells, films, junctions, areas (A_f), volumes (V_c), pressures (p_c), and film tensions (\gamma_f). A candidate energy is
[
E=\sum_f\gamma_f A_f+\sum_c p_c(V_c-V_c^{(0)}),
]
subject to specified volume constraints and admissible variations. Its Euler–Lagrange equations must reproduce the relevant Young–Laplace pressure jump and Plateau force-balance laws.

Map the foam's incidence complex to (K) by a cellular map (\Phi), and map its local direction/tension data into the equilibrium fibres (\mathcal Q_L). The map must preserve the declared incidence and junction constraints. Only after this map is explicit can the foam be treated as a geometric realization of the abstract IDCB.

Do not identify Apollonian sphere packings with soap foams: one is a recursive tangency packing, the other a surface/volume partition governed by surface tension and pressure. A golden-ratio shell law is a fit/hypothesis, not a consequence of Plateau's laws.

## 7. Grassmannian, Plücker and amplituhedron layer

At a vertex/cell, collect (k) independent transported direction vectors into a matrix (X\in\mathbb R^{n\times k}). Its span defines a point of (\mathrm{Gr}(k,n)), provided rank (X=k). Plücker coordinates are the (k\times k) minors and satisfy the Plücker relations.

A positive Grassmannian/amplituhedron claim requires a specified cyclic ordering and positivity of all required ordered minors. The existing positive Vandermonde example is an artificial positive configuration, not yet derived from Q6. The Q6 symmetry action must preserve the chosen positive configuration/order before any equivariant positive geometry is claimed.

This layer can be interpreted as the moduli space of allowed local direction frames, not as a substitute for the Fano incidence or Cartan connection.

## 8. Proposed compatibility diagram

The intended bridge is the following commuting/compatibility architecture:
[
\begin{array}{ccc}
\text{Fano flags} & \xrightarrow{\text{local balance}} & \mathcal Q_L \\
\downarrow\rho & & \downarrow P\text{-transport} \\
\text{Q6 fibre modules} & \xrightarrow{D_\nabla,\,H_s} & \text{Cartan/DEC data} \\
\downarrow\text{geometric realization} & & \downarrow\text{solder/developing map} \\
\text{foam or linkage} & \xrightarrow{\text{direction frame}} & \mathrm{Gr}(k,n)\text{ / }D_{IV}
\end{array}
]
This is a specification of maps to construct, not a claim that the diagram currently commutes. Each square must be tested separately.

## 9. Minimal decisive experiments

### Experiment A — Fano flag equilibrium
1. Generate the 21 flags and seven line-local spaces (\mathcal Q_L).
2. Choose a declared (SO(2)) transport on the three incident line channels at each point.
3. Compute all point holonomies and all cycle holonomies of the Levi graph.
4. Solve the line-local balance equations with fixed nonzero tensions.
5. Determine whether global nonzero compatible assignments exist for flat transport and for selected nonflat holonomies.
6. Exact rational/algebraic certificates where possible; otherwise report numerical residuals and tolerances.

### Experiment B — Q6 fibre lift
1. Choose an explicit fibre module (V) and a concrete map (\rho_v) from the Fano flag module.
2. Specify the action of the relevant Q6 symmetry subgroup.
3. Compute whether transports intertwine the Fano action.
4. Check every square holonomy and covariant coboundary composition.
5. Compare the resulting blocks with the (1+7+7+49) Q6 sector decomposition without assuming equality of the decompositions.

### Experiment C — B7 foam/Cartan calibration
1. Specify the bipyramid embedding and metric.
2. Supply film areas, tensions, pressures and volume constraints.
3. Compute Plateau junction residuals and Young–Laplace pressure jumps.
4. Build the cellular incidence complex and DEC operators.
5. Specify (g_e) and (\vartheta(e)); compute face holonomy and torsion independently.
6. Check Gauss–Bonnet and distinguish the exact sheaf complex from the curved twisted operator family.

### Experiment D — Grassmannian/developing map
1. Build direction matrices from the transported local equilibrium vectors.
2. Check rank and Plücker relations.
3. Test positivity only for a specified ordering.
4. Specify a Cartan geometry of type ((SO_0(4,2),SO(4)\times SO(2))) before proposing a developing map into (D_{IV}).

## 10. Relation to existing research threads

This bridge is designed to connect, not replace:
- T379–T381: C7 affine holonomy, discrete Cartan torsion, Fano–Singer exact reduction;
- T382–T384: metric rotational connection, amplituhedron positivity audit and related transport work;
- T385–T386: Q6 teleparallel Cartan framework, B7 sheaf and BGTD numerical connection;
- Q6 fibre/orbit, Möbius transport and complement duality;
- Adiprasito local-star and matroid programmes;
- Pellis/GSR/PSU shell scaling and Anti-Twin proposal;
- Wyler (D_{IV}) kernel and CPQR Laurent audit;
- Jessen/Jitterbug, 600-cell and Frolov kinematics;
- Kerr antipodality and two-sheet transport.

None of these side programmes is silently identified with the IDCB: each enters through an explicit map with its own invariance and verification conditions.

## 11. Epistemic status and immediate next step

**Exact local facts:** vesica angle; three-phase vector cancellation; equal-tension planar Plateau balance; Fano Gram identity and global point-vector no-go (subject to the fixed incidence convention).

**Existing certificates/numerics:** cite the exact PR/workflow records in the repository. Do not transfer their verification to new maps.

**Proposed:** the flag-local equilibrium bundle, its transport/holonomy compatibility, its lift to Q6 fibres, and the full compatibility diagram.

**Open:** existence/classification of nonzero globally compatible flag assignments for specified transport; a Q6-equivariant Fano module map; a physical linkage derivation of the Jessen/Jitterbug transports; a foam realization; a Cartan developing map into (D_{IV}); a Q6-derived positive Grassmannian point.

**Next implementation:** Experiment A first. It is the smallest place where the Fano incidence, 120-degree equilibrium and connection/holonomy meet in one finite exact model. Only after it passes should the module be lifted to Q6.
