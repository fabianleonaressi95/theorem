# Haramein 64-tetrahedron field: source audit and discrete Cartan specification

**Status:** preliminary research specification; not a validated physical model.  
**Date:** 2026-12-04  
**Source file in this repository:** `the-origin-of-spin-consideration-of-torque-and-coriolis-16jr7v34ep.pdf`

## 1. Scope and provenance

This note separates three objects that must not be identified by cardinality alone:

1. Haramein's claimed 64-tetrahedron spatial construction and its proposed recursive growth.
2. The 8 stellated-tetrahedron description used to motivate that construction.
3. The independent Q6 graph: 64 vertices, 192 edges and 240 square faces.

The Q6 graph is not a tetrahedral mesh, and no bijection between Q6 vertices and Haramein tetrahedra is assumed here. A bridge requires an explicit map preserving the relevant incidence, orientation and geometric data.

The repository contains the PDF named above. The equation and interpretation summarized below are transcribed from the accompanying research discussion and are **not yet page-by-page verified against the PDF** in this note. In particular, equation numbering, definitions and units must be checked against the source before this is promoted from preliminary to source-verified.

## 2. Geometry claims to reconstruct

The Haramein construction is described in two related but not yet reconciled ways:

- a 40-tetrahedron arrangement followed by 24 additional tetrahedra filling remaining edge regions, giving 64;
- eight stellated tetrahedra, each described as containing eight tetrahedra, giving 64.

These descriptions may refer to different construction stages or different decompositions. They are not declared equivalent without coordinates and incidence tables.

The associated Vector Equilibrium / IVM description is a separate geometric layer: eight edge-bounded tetrahedra are used to motivate a cuboctahedral arrangement with 12 radial directions and 24 edge directions. The 12 radial directions and 24 edge directions should be represented as distinct direction families; they are not themselves a proof of the 64-cell incidence structure.

The recursive claim is commonly summarized as a level change 64 → 512 and a scale change by one half. This is a proposed refinement rule, not yet a specified substitution operator. A valid reconstruction must provide, at minimum:

- coordinates for all vertices at level 0;
- an ordered list of 64 tetrahedra, each with four vertex indices and orientation;
- face-to-tetrahedron incidence and boundary-face identification;
- the eight-child subdivision map for each parent tetrahedron;
- a proof or numerical certificate that child tetrahedra tile the parent without gaps or overlaps;
- the similarity ratio and orientation rule at every level.

The factor 512/64 = 8 is consistent with eight children per parent. It does not uniquely determine the child geometry.

## 3. Discrete field data model

Let the candidate level-zero tetrahedral complex be
\[
\mathcal T_0=(V_0,E_0,F_0,T_0),\qquad |T_0|=64.
\]
Each tetrahedron \(\tau=[v_0,v_1,v_2,v_3]\) is an oriented 3-simplex. Store its signed orientation, volume, centroid and four outward-oriented triangular faces. Shared faces must occur with opposite induced orientations in their two incident tetrahedra.

### 3.1 Direction families

Let \(u_a\), \(a=1,\ldots,12\), denote normalized IVM radial directions, and let \(w_b\), \(b=1,\ldots,24\), denote normalized IVM edge directions. Their coordinates must be read from or reconstructed against a declared reference frame; no coordinate list is inferred from the counts alone.

A cellwise vector field can be parameterized as
\[
V_\tau=\sum_{a=1}^{12}\alpha_{\tau a}u_a+
        \sum_{b=1}^{24}\beta_{\tau b}w_b.
\]
The coefficients \(\alpha,\beta\) are model variables. This is a proposed ansatz, not an equation attributed to Haramein. It should be compared with a less constrained Cartesian vector representation to test whether the IVM basis adds explanatory power rather than merely restricting the fit.

### 3.2 Flux representation

For every oriented face \(f\), define an integrated flux
\[
\Phi_f=\int_f V\cdot n_f\,dA.
\]
For a closed tetrahedron, the discrete divergence is
\[
( D_2\Phi)_\tau=\sum_{f\subset\partial\tau}
                 [\tau:f]\,\Phi_f.
\]
A source-free incompressible test field must satisfy \(D_2\Phi=0\) cellwise. Across an interior shared face, the two local outward fluxes must cancel exactly (up to the declared numerical tolerance). These are conservation tests for the proposed discrete field, not evidence for a physical Haramein field.

### 3.3 Connection and Cartan variables

If a tetrad/Cartan interpretation is intended, store a discrete coframe \(e^a\) and an independent connection \(\omega^a{}_b\) on the same oriented complex. The continuum target identities are
\[
T^a=de^a+\omega^a{}_b\wedge e^b,\qquad
R^a{}_b=d\omega^a{}_b+\omega^a{}_c\wedge\omega^c{}_b.
\]
A discrete implementation must specify the degrees of freedom (edge or face cochains), parallel transport convention, wedge/cup product, and orientation signs. It must not infer torsion merely from a nonzero torque.

Represent torque or angular-momentum exchange by a separately declared source/current cochain, say \(J_{\rm ang}\). A constitutive or field equation coupling \(J_{\rm ang}\) to \(T^a\) must be stated and independently justified. The kinematic identity \(\tau=dL/dt\) is not itself a Cartan field equation.

## 4. Audit of the torque/Coriolis and Kerr–Newman claims

The accompanying discussion gives the following candidate correction (reported there as Eq. 54):
\[
ds^2=ds^2_{\rm KN}+
\frac{\pi l^2 W r^4\Theta\cos^2\theta}{2mR}\,dr^2,
\]
so that
\[
g_{rr}=\frac{\rho^2}{\Delta}+
\frac{\pi l^2 W r^4\Theta\cos^2\theta}{2mR},
\quad
\rho^2=r^2+a^2\cos^2\theta,\quad
\Delta=r^2-2mr+a^2+q^2.
\]
Here this is recorded as a **reported expression**, pending direct comparison with the PDF. The source definitions and dimensions of \(W,\Theta,R,l,m\) must be transcribed before the term can be accepted dimensionally.

### 4.1 Dimensional gate

In geometrized coordinates with \(r,t,m,a,q\) carrying length and \(\theta,\phi\) dimensionless, the coefficient added to \(g_{rr}\) must be dimensionless. The dimensions assigned to \(W\) and especially \(R\) are not sufficiently specified in the present transcription to decide whether the correction passes. Record each unit convention explicitly and calculate
\[
[ l^2 W r^4/(mR) ].
\]
Do not silently treat a curvature scalar, a curvature radius and a path-length parameter as interchangeable.

### 4.2 Horizon and regularity gate

In Boyer–Lindquist coordinates, the factor \(g_{rr}=\rho^2/\Delta\) is singular at a Kerr–Newman horizon where \(\Delta=0\); that coordinate behavior alone is not a curvature singularity. Adding a finite radial term does not by itself prove removal of a horizon, avoidance of collapse, or regularity. Required checks include:

- metric determinant and signature throughout the proposed domain;
- locations and causal character of candidate horizons;
- curvature invariants and, if torsion is present, torsion invariants;
- extension in coordinates regular at the candidate horizon;
- geodesic completeness and causal structure;
- field equations and stress-energy (or modified-gravity source) supporting the metric.

### 4.3 Torque is not torsion

The mechanical identity \(\tau=dL/dt\) describes angular-momentum change. Cartan torsion is the antisymmetric part of an independent affine connection, equivalently the torsion 2-form above. A nonzero torque or an asymmetric stress tensor does not alone establish nonzero connection torsion. The model must provide the independent connection and its field equation/source coupling.

### 4.4 Coriolis and centrifugal terms

Terms involving time-space connection coefficients can encode gravitoelectric or gravitomagnetic effects, and rotating coordinates also produce Coriolis/centrifugal terms. Their appearance in a coordinate expression is not by itself evidence for a new invariant interaction. The audit must identify the frame, calculate the relevant connection/curvature quantities, and state an observable that distinguishes the proposed model from standard GR in the same regime.

### 4.5 Stationarity and jets

Standard Kerr–Newman is a stationary, axisymmetric electrovacuum solution with constant parameters. If the proposed torque changes angular momentum in time, a stationary Kerr–Newman background plus an ad hoc radial correction is not automatically a solution. A time-dependent ansatz requires corresponding field equations, source terms, boundary conditions and conservation laws. Claims about preventing collapse or generating polar jets require a dynamical solution and comparison with standard GR/MHD; they do not follow from the displayed radial term alone.

## 5. How the tetrahedral field could couple to the Cartan model

A defensible bridge is a **discrete spatial discretization**, not an asserted derivation of the Kerr–Newman correction:

1. Build and validate \(\mathcal T_0\) from explicit coordinates and incidence.
2. Place coframe and connection degrees of freedom on its cells, with a stated transport rule.
3. Define face fluxes and verify local conservation and shared-face antisymmetry.
4. Define discrete torsion and curvature using the declared discrete exterior calculus.
5. Introduce angular-momentum/torque sources independently, then test a specified coupling equation.
6. Only after these steps, define a continuum-limit comparison to a 4D Lorentzian tetrad/connection model.

The 12+24 IVM direction families may be used as a basis for a spatial vector ansatz. They do not determine the temporal coframe, Lorentzian signature, connection, torque source, or metric correction. Those are independent model inputs.

## 6. Required falsification and regression tests

| Test | Required result | Failure means |
|---|---|---|
| Tetrahedron count | exactly 64 oriented 3-cells | construction not reproduced |
| Face incidence | every interior face has two incident cells with opposite orientation | invalid/non-manifold complex |
| Boundary | boundary faces explicitly identified | incomplete topology |
| Volume tiling | sum of signed child volumes equals parent volume | subdivision invalid |
| Refinement | exactly 8 children per parent and 512 cells at level 1 | 64→512 rule not reproduced |
| Scale | child geometry matches declared 1/2 similarity rule | octave claim not reproduced |
| Flux | interior flux cancellation; source-free cell divergence zero | conservation failure |
| Cartan | torsion and curvature computed from independent \(e,\omega\) | no discrete Cartan model |
| Torque coupling | source equation stated and tested separately | torque/torsion conflation |
| Metric | dimensions, signature, invariants and field equations pass | no consistent spacetime solution |

## 7. Epistemic status

- **Repository fact:** the cited PDF is present on the repository's `main` branch.
- **Reported source claim, pending page verification:** the radial metric correction and the torque/Coriolis interpretation summarized above.
- **Geometric reconstruction target:** the 64 tetrahedra, the 8 stellated tetrahedra and the 64→512 refinement.
- **Proposed mathematical formalization:** the vector ansatz, flux cochain, discrete coframe/connection and test suite.
- **Not established:** equivalence of the 40+24 and 8×8 descriptions; explicit tetrahedral coordinates/incidence; a unique fractal substitution; a torque-to-torsion field equation; a regular Kerr–Newman extension; a physical jet/collapse mechanism; or a map from Q6 to the tetrahedral complex.

## 8. Next source-verification step

Extract the PDF's exact pages containing the displayed metric equation, definitions of every symbol, torque/Coriolis derivation and any stated field equations. Record page and equation numbers verbatim, then revise Section 4. Until that is done, this note must remain marked preliminary and must not be cited as a verified reproduction of the paper.


## 9. Candidate Q6 ↔ 64-tetrahedron correspondence (new research hypothesis)

The shared cardinality suggests a candidate bijection, but the useful question is whether it can preserve **labelled local structure**. Let
\[
b=(b_1,\ldots,b_6)\in\{0,1\}^6,
\qquad
\tau_b\in T_0,
\]
where \(b\) is the six-line binary encoding of an hexagram and \(\tau_b\) is one tetrahedron. A bijection \(F:b\mapsto\tau_b\) is only the first layer; it has no mathematical content until its incidence constraints are tested.

### 9.1 What matches, and what does not

- Q6 has 64 vertices, 192 edges and degree 6. Its six incident edges at \(b\) are labelled by the six bit flips \(b\mapsto b\oplus e_i\).
- The bipartition is canonical: \(\epsilon(b)=(-1)^{b_1+\cdots+b_6}\). It gives 32 even and 32 odd vertices. Under \(F\), this could encode two tetrahedron orientation classes, two star families, or two sheets. Which interpretation is correct must be decided by the actual coordinates and orientations.
- A tetrahedron has six **edges**, four triangular faces and four face-neighbour slots. Therefore Q6's degree six cannot be identified with ordinary face-sharing adjacency of tetrahedra: a tetrahedron has at most four face-neighbours. A degree-six Q6 relation would need to encode a different local relation (for example six labelled edge/direction channels), or the proposed graph is not the face-dual graph. This is a useful falsification constraint, not a reason to discard the correspondence.
- Q6's 240 square 2-faces are also not automatically the triangular faces of the tetrahedral mesh. Any map between them must specify what a square represents (a commuting pair of bit flips, a closed transport loop, or a cell in a separate cubical complex).

### 9.2 A stronger, testable structure-preserving map

Use the six Q6 generators as six **labelled transition channels**, not prematurely as six tetrahedron face-neighbours. For each \(b\) and bit index \(i\), define
\[
F(b\oplus e_i)=N_i(F(b)),
\]
where \(N_i\) is a geometrically defined transition on the tetrahedral data. The six transitions must be globally consistent and satisfy
\[
N_iN_j(\tau_b)=N_jN_i(\tau_b)
\]
whenever the corresponding Q6 square is present, with the appropriate orientation/holonomy convention. If transitions are not involutions, or if the square transport has nontrivial holonomy, record that explicitly rather than calling it a graph isomorphism.

At minimum, test these invariants:

1. **Bijection:** all 64 tetrahedra occur exactly once.
2. **Six labelled transitions:** every tetrahedron has six well-defined transition incidences, one per bit coordinate.
3. **Involution:** \(N_i^2=1\) if the bit flip is meant to reverse along the same undirected relation.
4. **Commuting squares:** all 240 Q6 squares close as combinatorial paths; geometric transport around them has recorded holonomy.
5. **Parity/orientation:** determine whether \(\epsilon(b)\) matches tetrahedron orientation, star membership, or another independently defined binary label.
6. **Symmetry:** compare the subgroup of Q6 automorphisms preserving the tetrahedral coordinates/incidence with the actual geometric symmetry group; do not infer equality from vertex count.

### 9.3 Six tetrahedral edges as a possible local carrier

A tetrahedron has six edges, so a natural *candidate* is to associate the six Q6 bit labels \(i=1,\ldots,6\) with its six local edge slots. This is not yet a canonical global assignment: the edge slots must be ordered consistently across all 64 tetrahedra, and adjacent tetrahedra may share edges. The test is whether the Haramein construction supplies a global edge-colouring/parallelization that makes the six channels well-defined and compatible with the 64-cell incidence.

If such a labelling exists, it gives a concrete bridge between the six binary coordinates and a local tetrahedral frame. It could also provide a discrete transport basis for the IVM vector field. If it does not exist, the failure identifies exactly where the analogy breaks.

### 9.4 Relationship to the 12+24 IVM directions

The IVM's 12 radial plus 24 edge directions form a 36-direction catalogue, whereas Q6 supplies six labelled generator directions at each vertex. These counts describe different levels: a global direction catalogue versus local transition labels. A possible model is to assign each of the six Q6 channels a pair of opposite spatial directions, yielding 12 oriented radial channels; the remaining 24 IVM edge directions would then need an independently specified mapping (for example, as secondary/face transport channels). This is only a candidate factorization, not a derived identity. It must be checked against the actual IVM coordinates and the tetrahedral edge vectors.

### 9.5 Relation to the 8 stellated tetrahedra and the 64→512 step

The Q6 decomposition into 32 even and 32 odd vertices is a two-colour split, not an eightfold split. To connect it to eight stellated tetrahedra, one must provide an additional partition map
\[
\pi:\{0,1\}^6\to\{1,\ldots,8\}
\]
with eight fibres of eight vertices each (or a different explicitly justified block structure). The natural candidate is to split the six bits into three pairs and use three binary block labels, but that is a combinatorial choice only; it has no geometric status until aligned with the eight star centres/axes in the tetrahedral construction.

Likewise, the Q6 vertex set alone does not determine the 64→512 geometric refinement. A refinement correspondence would require a map from the eight children of each parent tetrahedron to a specified eight-state extension of its binary label, plus coordinate-level tiling and scale checks. The number 8 is compatible with both constructions, but is not proof of a shared substitution rule.

### 9.6 Falsification outcomes

The Q6 bridge should be classified into one of three outcomes:

- **Strong correspondence:** a bijection preserves a declared six-channel transition system, parity/orientation, square closure and the required geometric symmetries.
- **Partial correspondence:** a bijection and some invariants survive, but the six channels or square holonomies do not reproduce the tetrahedral incidence. This may still be useful as a state-space or indexing scheme, not as geometric equivalence.
- **Rejected correspondence:** no assignment satisfies the declared incidence/transition constraints. The shared 64 then remains a cardinality coincidence.

Until coordinates and tetrahedron incidence are available, the correct status is **testable hypothesis, not established correspondence**.


## 10. Exact factorization: \(Q_6=Q_3\square Q_3\) as eight candidate star blocks

A stronger decomposition than an arbitrary 8-by-8 partition is obtained by splitting each six-bit label into two ordered triples:
\[
b=(s_1,s_2,s_3\mid t_1,t_2,t_3)=(s\mid t).
\]
This gives the exact Cartesian-product identity
\[
Q_6\cong Q_3^{(s)}\square Q_3^{(t)}.
\]
Use \(s\in\{0,1\}^3\) as the candidate label of one of eight stellated-tetrahedron blocks, and \(t\in\{0,1\}^3\) as the candidate label of one of eight tetrahedron slots inside that block:
\[
\mathcal B_s=\{(s\mid t):t\in\{0,1\}^3\},\qquad |\mathcal B_s|=8.
\]
This is an exact combinatorial partition, not a geometric identification.

### 10.1 Exact counts

For each fixed \(s\), the induced subgraph on \(\mathcal B_s\) is exactly a 3-cube:
- 8 vertices;
- 12 internal edges;
- degree 3 at every vertex;
- 6 internal square faces.

Across all eight blocks this gives 96 internal edges and 48 internal squares. The other three Q6 generators flip one of the prefix bits \(s_i\); they give 96 cross-block edges. Thus:
\[
192=8\cdot12+96=96_{\rm internal}+96_{\rm cross}.
\]
Every Q6 vertex has a precise degree split \(3+3\): three transitions within its candidate star block and three transitions to other star blocks. The quotient graph on the eight blocks is another \(Q_3\); each adjacent pair of blocks is joined by eight matching edges (one for each suffix \(t\)).

The 240 Q6 squares split into 48 wholly internal squares and 192 squares that involve at least one prefix direction. This decomposition is generated exactly by the six coordinate directions; no numerical fitting is involved.

### 10.2 Why this is more than a count match

If the eight tetrahedra inside each stellated-tetrahedron unit are face-adjacent according to a cube graph, the internal Q3 degree 3 is compatible with the upper bound of four face-neighbours for a tetrahedron. This is a plausible adjacency hypothesis to compare with Haramein's geometric construction. It is not yet a claim that the eight tetrahedra actually have Q3 face-dual adjacency.

The remaining three Q6 transitions per tetrahedron cannot all be interpreted as additional face-neighbours if the internal three already use three face slots. They must represent another declared relation (edge/vertex contact, orientation transport, long-range channel, or a connection/field degree of freedom), or this proposed interpretation must be rejected. This makes the model testable rather than forcing all six graph edges into face adjacency.

### 10.3 Exact computational audit

The branch adds:
- `scripts/audit_q6_q3xq3_stellated_blocks.py`: standard-library construction of Q6 vertices, edges and square faces; computes the block partition and all counts;
- `tests/test_q6_q3xq3_stellated_blocks.py`: regression tests for the 64/192/240 baseline, eight blocks of eight, 12 internal edges per block, 96+96 edge split, degree split 3+3 and 48 internal squares.

An independent execution of the same finite combinatorial construction gives:
\[
|V|=64,\quad |E|=192,\quad |F_2|=240,\quad
|E_{\rm internal}|=96,\quad |E_{\rm cross}|=96.
\]
The tests validate only this graph factorization. They do not validate tetrahedral coordinates, face incidence, a physical vector field, or the Haramein 64→512 refinement.


### 10.4 Signed-sum geometry: each block is a translated 3-parallelotope

Combine this block split with the six-antipodal-axis candidate from `research/q6_haramein_64_tetrahedra_correspondence_2026-12-04.md`. Write the six axes as \(n_1,\ldots,n_6\), and split the label as \(b=(s\mid t)\). Then
\[
X(s,t)=\sum_{i=1}^{3}(-1)^{s_i}n_i+
       \sum_{j=1}^{3}(-1)^{t_j}n_{j+3}
       =A_s+B_t.
\]
For fixed \(s\), the eight points are a translate by \(A_s\) of the eight signed sums of \(n_4,n_5,n_6\). If these three vectors are linearly independent, they are the eight vertices of a 3-parallelotope (a possibly oblique parallelepiped); its 12 edges are exactly the induced Q3 edges. The eight values of \(s\) give eight translated copies, with cross-block Q6 edges changing one of the first three signs.

This is the most concrete geometric interpretation of the factorization so far:
- each candidate 8-tetrahedron star block has the combinatorics of a Q3;
- under the signed-sum embedding, each block has the geometry of a translated 3-parallelotope;
- the full 64-state set is the sum of two 3-generator signed-sum sets.

It is **not** yet a tetrahedralization of the parallelotope. Eight tetrahedra do not follow from eight parallelotope vertices without an explicit subdivision, and a parallelotope has six quadrilateral boundary faces rather than four triangular faces. The next geometric test must determine whether the eight tetrahedra in a Haramein star can be placed/labelled so their centroids or transport channels correspond to these eight points, and whether their face incidence realizes the Q3 edges without overlap or missing faces.


## 11. Next falsifiable step: an eight-tetrahedron geometric incidence audit

The Q3 block hypothesis now has a concrete input contract rather than relying on a visual comparison. The new script `scripts/audit_q3_tetrahedron_geometric_incidence.py` accepts one proposed star as eight labelled tetrahedra, each specified by four vertex IDs, plus a coordinate table in \(\mathbb R^3\).

For one star, it checks:

1. exactly eight unique suffix labels \(t\in\{0,1\}^3\);
2. four distinct vertices and nonzero signed volume for every tetrahedron;
3. triangular-face incidence no greater than two;
4. the face-dual graph against the 12 edges of \(Q_3\), reporting missing and extra adjacencies separately;
5. the centroid-parallelotope identity. For the four opposite pairs, the sums
   \[
   c_{000}+c_{111},\quad c_{001}+c_{110},\quad
   c_{010}+c_{101},\quad c_{011}+c_{100}
   \]
   must all agree within the declared tolerance;
6. full dimensionality of the centroid parallelepiped through the determinant of three independent centroid edge vectors.

The opposite-pair identity is necessary and sufficient for eight labelled points to be the vertices of an affine image of a 3-cube, with nonzero determinant selecting the full-dimensional case. It is stronger than merely fitting a scale and rotation to arbitrary points.

The audit deliberately reports geometric overlap as **not tested**. Face incidence and centroid identities alone do not prove that tetrahedra have disjoint interiors or tile a specified region. A later stage must add robust tetrahedron-intersection and boundary-coverage checks, once the actual coordinates and intended domain are supplied.

The test file `tests/test_q3_tetrahedron_geometric_incidence.py` covers the 12-edge Q3 target, a shared triangular face, the exact opposite-pair identity for cube vertices, and rejection of a perturbed centroid set. These are unit tests of the audit machinery, not evidence that the Haramein star has passed it.


## 12. Explicit 64-tetrahedron construction generated from Q6

We can construct a concrete candidate without waiting for externally supplied tetrahedron coordinates. This section defines one such construction. It is a **Q6-derived point configuration**, not a claim that the resulting tetrahedra reproduce Haramein's geometry.

### 12.1 Six rational axes and 64 projected states

Choose the six integer vectors
\[
\begin{aligned}
n_1&=(-1,-1,1),& n_2&=(0,-1,-2),\\
n_3&=(-2,0,2),& n_4&=(0,-1,1),\\
n_5&=(-6,7,-7),& n_6&=(-1,-2,6).
\end{aligned}
\]
For each Q6 state \(b\in\{0,1\}^6\), define
\[
X(b)=\sum_{k=1}^6(-1)^{b_k}n_k.
\]
These choices give 64 distinct points in \(\mathbb Z^3\). The vectors are explicit rational data, not fitted to Haramein source figures.

### 12.2 Four-neighbour tetrahedron at every Q6 state

For each state \(b\), let
\[
\tau_b=\operatorname{conv}\{
X(b\oplus e_1),X(b\oplus e_2),
X(b\oplus e_3),X(b\oplus e_4)\}.
\]
This constructs exactly 64 labelled tetrahedra from the 64 hexagrams. Each tetrahedron uses four distinct projected Q6 vertices. The construction is deterministic and uses no SVD, optimization, or floating-point fitting.

An exact integer determinant audit gives 64 nonzero signed six-volume determinants. Their absolute values are
\[
8,\ 24,\ 40,\ 56,\ 72,\ 88,\ 120,
\]
with multiplicities respectively
\[
8,\ 8,\ 8,\ 8,\ 8,\ 8,\ 8.
\]
Thus every tetrahedron is nondegenerate, and the ordinary Euclidean volumes are the corresponding values divided by six. The script scripts/audit_q6_constructed_64_tetrahedra.py generates the coordinates and reports these exact integer checks; tests/test_q6_constructed_64_tetrahedra.py locks the counts and determinant spectrum.

### 12.3 The important obstruction: this is not yet a tetrahedral mesh

The construction is explicit, but its incidence audit exposes a limitation rather than concealing it:

- 64 distinct projected Q6 vertices;
- 64 nondegenerate tetrahedra;
- 0 pairs sharing a complete triangular face;
- 192 pairs sharing an edge (two vertices);
- geometric interior overlap and domain coverage are not tested.

The zero shared-face result follows from the chosen four-neighbour rule: two distinct tetrahedra tau_b, tau_c can share at most two of their four Q6-labelled vertices. Hence their face-dual graph is empty. This candidate therefore cannot be advertised as a face-to-face tetrahedralization or as a connected tetrahedral complex. Projection may also create geometric intersections not captured by the abstract vertex-incidence count.

This is still useful: it gives a fully explicit 64-tetrahedron realization indexed by Q6, and it pinpoints exactly what the first naive construction does not achieve. The next construction must change the four-vertex selection rule or add a subdivision/gluing operation so that triangular faces are shared with opposite orientations. It must then pass robust interior-overlap and boundary-coverage tests.

### 12.4 Epistemic classification

- **Exact:** 64 Q6 labels; 64 distinct integer-coordinate points; 64 nondegenerate tetrahedra; determinant spectrum; abstract edge/face incidence counts.
- **Not tested:** geometric intersections, non-overlap, domain coverage, boundary topology, IVM alignment, and the 64→512 refinement.
- **Not established:** equivalence with Haramein's 64 tetrahedra or with the eight stellated-tetrahedron construction.

The construction is a first explicit model, not the final geometric answer. Its incidence obstruction is part of the result.


## 13. Face-to-face construction: 64 tetrahedra as eight octahedral stars

The first four-neighbour construction in Section 12 was nondegenerate but had no shared triangular faces. A better construction uses the exact Q6 factorization from Section 10 and a standard geometric fact: **joining the centre of an octahedron to each of its eight triangular boundary faces partitions the octahedron into eight tetrahedra**.

### 13.1 One octahedral star

Let the octahedron be
\[
\mathcal O=\operatorname{conv}\{\pm e_1,\pm e_2,\pm e_3\}
=\{x\in\mathbb R^3:|x_1|+|x_2|+|x_3|\leq1\},
\]
with centre \(O=0\). Its eight triangular facets are indexed by
\(t=(t_1,t_2,t_3)\in\{0,1\}^3\), with vertices
\[
v_1(t)=(-1)^{t_1}e_1,\quad
v_2(t)=(-1)^{t_2}e_2,\quad
v_3(t)=(-1)^{t_3}e_3.
\]
Define
\[
\tau_t=\operatorname{conv}\{O,v_1(t),v_2(t),v_3(t)\}.
\]
These are eight nondegenerate tetrahedra. Each has volume \(1/6\), so their total volume is \(8/6=4/3\), exactly the volume of \(\mathcal O\). More strongly, every ray from the centre meets exactly one boundary facet except on shared edges, so the eight cones cover the octahedron with disjoint interiors. Their common intersections are precisely the prescribed shared triangular faces, edges and vertices.

Two tetrahedra \(\tau_t,\tau_{t'}\) share a triangular face exactly when \(t,t'\) differ in one bit. Indeed, they share the centre and the two signed axis vertices corresponding to the unchanged bits. Thus the face-dual graph is exactly \(Q_3\): 8 tetrahedra, 12 shared triangular faces, and 8 outer boundary triangles. Every tetrahedron has three internal face-neighbours and one boundary face.

### 13.2 Eight stars and the Q6 product labels

Use the exact split \(b=(s\mid t)\) with \(s,t\in\{0,1\}^3\). Place eight translated octahedra at
\[
C_s=4(s_1,s_2,s_3),\qquad s\in\{0,1\}^3,
\]
and define
\[
\tau_{s,t}=\operatorname{conv}\{
C_s,\ C_s+(-1)^{t_1}e_1,\ C_s+(-1)^{t_2}e_2,\
C_s+(-1)^{t_3}e_3
\}.
\]
The prefix \(s\) labels the star; the suffix \(t\) labels one of its eight tetrahedra. This gives exactly
\[
8\text{ stars}\times8\text{ tetrahedra per star}=64
\]
tetrahedra, with a direct bijection to the Q6 states.

The octahedra have \(\ell^1\)-radius 1 and distinct centres separated by at least 4 in \(\ell^1\), so their interiors and closures are disjoint. The result is a union of eight disjoint tetrahedral 3-balls. Within each star the face-dual graph is exactly Q3. The other three Q6 generators, which flip a prefix bit \(s_i\), connect star labels in the quotient Q3; in this realization they are **inter-star transition labels, not shared tetrahedral faces**. This distinction preserves the degree-six Q6 structure without falsely assigning six face-neighbours to a tetrahedron.

### 13.3 Exact incidence and volume counts

Across all eight stars:
- 64 tetrahedra, each with signed six-volume determinant \(\pm1\), hence volume \(1/6\);
- 56 distinct geometric vertices (one centre and six octahedron vertices per star);
- 96 shared triangular faces (12 per star);
- 64 boundary triangles (8 per star);
- no face has incidence greater than two;
- total tetrahedral volume \(64/6=32/3\), equal to eight octahedron volumes \(8\cdot4/3=32/3\).

These are exact integer/rational facts. The script scripts/audit_q6_octahedral_star_64_tetrahedra.py constructs the 64 cells and reports the counts; tests/test_q6_octahedral_star_64_tetrahedra.py checks the per-star Q3 face-dual graph, face incidence and exact determinant/volume data.

### 13.4 What this construction establishes—and what it does not

**Established mathematically:** a face-to-face tetrahedralization of eight octahedra into 64 tetrahedra, indexed by Q6 through the exact product split \(Q_6=Q_3\square Q_3\). It gives a concrete geometric realization of the 8×8 combinatorial organization and a natural role for the two triples of bits.

**Not established:** that Haramein's eight stellated tetrahedra are these octahedra, that the original construction uses this incidence, or that its 40+24 description is equivalent to this partition. The present construction is an explicit, internally consistent candidate geometry. To claim reproduction of Haramein, compare the source's actual coordinates, orientations, boundary identifications and symmetries against this model.

It also does not yet produce one connected 64-tetrahedron 3-manifold: the eight stars are disjoint components. Connecting them by face-pairings would change the boundary and incidence data and must be specified explicitly, not inferred from the Q6 cross-block edges.


## 14. Connected construction: glue the eight octahedral stars along a Q3 Hamiltonian path

Section 13 constructed eight disjoint octahedral stars. Here we connect them by explicit triangular face-pairings, while retaining the exact 8×8 Q6 labelling and checking the local topology of the quotient.

### 14.1 Prefix path and face selection

Choose the Gray/Hamiltonian path in the prefix cube
\[
000\to001\to011\to010\to110\to111\to101\to100.
\]
Each consecutive pair differs in exactly one prefix bit, so these are seven of the twelve edges of the prefix \(Q_3\). For each star, use one octahedral facet for the incoming gluing and one for the outgoing gluing:
- first star: outgoing facet \(t=000\);
- each intermediate star: incoming facet \(t=000\), outgoing facet \(t=111\);
- last star: incoming facet \(t=000\).

The incoming and outgoing facets of every intermediate octahedron are opposite and therefore disjoint. The seven pairings form a tree (a path) of octahedral 3-balls.

### 14.2 Explicit face maps and orientation

The facet indexed by \(t\) has vertices \(v_i(t)=(-1)^{t_i}e_i\), \(i=1,2,3\). Pair corresponding vertices by an axis permutation. To reverse the induced boundary orientation:
- for a \(000\leftrightarrow000\) pairing, swap axes 1 and 2;
- for a \(111\leftrightarrow000\) pairing, use the identity axis map.

This is the parity rule
\[
\operatorname{sgn}(\pi)=
-(-1)^{|t_{\rm right}|-|t_{\rm left}|},
\]
equivalently the permutation parity is odd when the two facet sign parities agree and even when they differ. Every face map is an isometry of the equilateral triangular facet and reverses its induced boundary orientation. The quotient is therefore orientable.

### 14.3 Exact combinatorial and local-manifold audit

The quotient contains:
- 64 tetrahedra, still bijectively labelled by \(b=(s\mid t)\in Q_6\);
- 7 inter-star triangular face pairings, following a Hamiltonian path in the prefix \(Q_3\);
- 103 interior shared faces (96 within the eight octahedral stars plus 7 inter-star gluings);
- 50 boundary triangles;
- no face with incidence greater than two;
- f-vector \((V,E,F,T)=(35,123,153,64)\), Euler characteristic 1;
- connected tetrahedron face-dual graph;
- 35 vertex links: 27 disks and 8 spheres;
- 123 edge links: all paths or cycles;
- boundary surface: 50 triangles, 75 edges, 27 vertices, connected, every boundary edge incident to two boundary triangles, Euler characteristic 2.

The construction starts with eight 3-balls and glues consecutive balls along one boundary triangle, with no cycle in the cell-gluing graph. Inductively, gluing a new 3-ball along a boundary 2-disk produces a 3-ball. The link audits independently verify the local manifold condition, and the boundary audit gives a connected triangulated 2-sphere.

The executable audit is scripts/audit_q6_connected_octahedral_chain_64_tetrahedra.py; focused regression tests are tests/test_q6_connected_octahedral_chain_64_tetrahedra.py. The dedicated workflow .github/workflows/q6-connected-octahedral-chain.yml runs the exact construction and tests.

### 14.4 Exact global Euclidean realization

The face gluings admit an explicit straight-line realization in one Euclidean \(\mathbb R^3\). Let
\[
C_k=\frac{2k}{3}(1,1,1),\qquad k=0,\ldots,7.
\]
Use the identity orientation for the first octahedron and alternate the following two rational orthogonal matrices thereafter:
\[
R_A=\frac13
\begin{pmatrix}
-2&1&-2\\
1&-2&-2\\
-2&-2&1
\end{pmatrix},\qquad
R_B=
\begin{pmatrix}
0&-1&0\\
-1&0&0\\
0&0&-1
\end{pmatrix}.
\]
Thus \(R_0=I\), \(R_1=R_A\), and for \(k\ge2\), \(R_k=R_A\) when k is odd and \(R_k=R_B\) when k is even. The vertices of star k are
\[
C_k,\qquad C_k\pm R_ke_1,\quad
C_k\pm R_ke_2,\quad C_k\pm R_ke_3.
\]
All coordinates are rational. Direct substitution verifies that each prescribed pair of triangular facets has exactly the same three coordinates under its specified axis permutation. The matrices satisfy exactly \\(R_A^TR_A=R_B^TR_B=I\\) and \\(\\det R_A=\\det R_B=1\\); consequently every tetrahedron has absolute six-volume determinant 1 and volume \\(1/6\\). The total volume is \\(64/6=32/3\\), equal to the sum of the eight octahedron volumes \\(8\\cdot4/3=32/3\\).

We then apply the **exact separating-axis theorem** to every pair of octahedra. The candidate axes are the face normals of both octahedra and all cross-products of an edge direction from each. All projections are rational, so no tolerance is used:
- the seven consecutive pairs have maximum interval gap exactly zero and share exactly their prescribed triangular face;
- the other 21 pairs have a strictly positive separating-axis gap and no common vertex;
- the eight octahedra therefore have pairwise disjoint interiors, with intersections only along the seven prescribed faces;
- the union has exactly 35 distinct geometric vertices.

The code records the rational centres and rotation matrices and performs this exact SAT audit in audit_global_embedding; the focused tests require all 28 pairwise checks to pass. Consequently the connected tetrahedral complex is not merely abstract: it has a **global non-overlapping Euclidean realization as a face-to-face chain of eight octahedra, each subdivided into eight tetrahedra**.

### 14.5 Remaining structural limits

Only seven of the twelve prefix-Q3 transitions are used as face gluings (a Hamiltonian path). The other five prefix transitions remain labelled inter-star channels, not additional face adjacencies. This is forced by the local face budget: each tetrahedron already has three internal face-neighbours and has only one outer face available. We do not identify all six Q6 generators with six tetrahedral face-neighbours, which is impossible for a tetrahedron.

**Status:** exact Q6 labelling; exact rational global embedding; exact separating-axis non-overlap audit; orientable PL 3-ball and manifold-link checks. Equivalence to Haramein's specific coordinates and the 40+24 construction remains open.
