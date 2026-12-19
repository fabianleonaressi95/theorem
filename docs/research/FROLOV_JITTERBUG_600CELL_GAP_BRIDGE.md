# Frolov–Jitterbug–600-cell: first integrated spectral audit

**Branch:** `research/frolov-jitterbug-600cell-gap-bridge-2026-12-19`  
**Scope:** first reproducible bridge audit; not a completed PSU wormhole model.

## 1. What is now tied together

The programme has four distinct mathematical layers:

1. **Frolov–Novikov exterior geometry**
   \`ds² = -α(l)² c² dt² + dl² + r(l)² dΩ²\`, with a throat at (l=0), (r(0)=b), and two asymptotic ends.
2. **600-cell / binary icosahedral internal geometry**
   The 120 unit quaternions form the vertices of the regular 600-cell in (S^3), with 720 edges and 600 tetrahedral cells. Its vertex graph is 12-regular.
3. **Extended Jitterbug kinematics**
   A linkage is a system of rigid bodies and revolute joints with (SE(3)) closure equations. Its mobility is not determined by the support graph alone.
4. **PSU–Anti-Twin**
   The candidate sheet exchange must act on both the external radial geometry and the internal degrees of freedom. It is an isometry only if the pulled-back metric is invariant.

These layers must communicate through specified maps and operators; visual resemblance or a shared golden-ratio parameter is insufficient.

## 2. Reproduced finite-graph result

The audit script reconstructs the 120 standard quaternionic coordinates numerically from the three standard coordinate families and builds adjacency using the nearest-neighbour inner product

\[
q\cdot q'=\cos(\pi/5)=\varphi/2.
\]

It checks 120 unit vertices, degree 12, and 720 undirected edges. The combinatorial Laplacian (L=12I-A) has spectrum:

| Eigenvalue | Multiplicity |
|---|---:|
| (0) | 1 |
| (9-3\sqrt5) | 4 |
| (10-2\sqrt5) | 9 |
| (9) | 16 |
| (12) | 25 |
| (14) | 36 |
| (10+2\sqrt5) | 9 |
| (15) | 16 |
| (9+3\sqrt5) | 4 |

Thus the first nonzero graph-Laplacian eigenvalue is

\[
\boxed{\lambda_1(L_{600})=9-3\sqrt5\simeq2.2917960675.}
\]

The multiplicities sum to 120. The audit is a numerical reconstruction of this finite graph spectrum; the separate GAP certificate for the quaternion group remains the exact group-law certificate (PR #1505).

If the 600-cell is inscribed in a round (S^3_R), its edge chord is (a=2R\sin(\pi/10)=R/\varphi). A graph operator with every edge weighted by (a^{-2}) would therefore have the scaled gap

\[
\lambda_{1,\mathrm{weighted}}R^2
=\varphi^2(9-3\sqrt5).
\]

This is only a dimensional scaling of the graph operator. It is **not** a proof that this operator converges to the continuum Laplace–Beltrami operator.

## 3. The critical spectral distinction

The repository also contains a different scalar spectral problem: the round spherical space form (S^3/2I). Its scalar harmonics are obtained by projecting the (S^3) harmonics onto (2I)-invariants. The first nonconstant invariant degree in the recovered Molien data is (ell=12), giving

\[
\lambda_{S^3/2I}=\ell(\ell+2)/R^2=168/R^2.
\]

This is not the 600-cell vertex-graph gap. The former is a continuum quotient-sphere scalar Laplacian; the latter is a finite combinatorial graph Laplacian. Their numerical difference is expected and must not be hidden by normalization.

The 600-cell graph is not itself a triangulation of the Frolov throat (S^2). Nor is (S^3/2I) the same space as the two-ended spatial wormhole (ℝ\times S^2). Any bridge must specify the radial slicing, the map of the finite complex to each slice, and the metric weights.

## 4. Frolov radial operator: next mathematically controlled step

For a static spherically symmetric metric, the scalar Laplace–Beltrami operator on a spatial slice with metric

\[
h=dl^2+r(l)^2d\Omega_2^2
\]

is

\[
\Delta_h f
=\frac{1}{r(l)^2}\partial_l\!\left(r(l)^2\partial_l f\right)
+\frac{1}{r(l)^2}\Delta_{S^2}f.
\]

For a separated mode (f(l,\Omega)=u(l)Y_{jm}(\Omega)), where
(-\Delta_{S^2}Y_{jm}=j(j+1)Y_{jm}), the positive operator (-\Delta_h) reduces to

\[
\mathcal L_j u
=-\frac{1}{r(l)^2}\frac{d}{dl}
  \left(r(l)^2\frac{du}{dl}\right)
+\frac{j(j+1)}{r(l)^2}u.
\]

This is the correct first bridge from Frolov geometry to a spectral gap. The lapse α(l) enters the static spacetime wave operator and the time evolution, but not the intrinsic spatial Laplacian above. For a scalar wave equation, the full static metric must be used; do not insert α into the spatial operator by hand.

The finite 600-cell graph may represent an internal fibre or an angular discretization only after a concrete equivariant map and compatible mass/stiffness matrices are supplied. A direct identification with the (S^2) angular harmonics is not available.

## 5. Jitterbug status and the required coupling

The recovered Extended Jitterbug dossier specifies:
- polygonal face bodies and DAP/binary links;
- revolute joints with explicit local axis data;
- loop closure in (SE(3));
- constraint Jacobian (DF(q));
- finite branch continuation and singularity checks;
- spherical indicatrices as compatibility data.

It explicitly does **not** supply a complete labelled support, all hinge axes, or a proved one-degree-of-freedom branch. Therefore the Jitterbug cannot yet be used as a metric deformation (r(l,s)) or as a source of a throat mode.

The needed coupling is not “Jitterbug angle equals Frolov radius”. It must be derived in this order:

1. produce a fully specified linkage configuration branch (q(s));
2. extract a geometrically defined invariant (e.g. a support radius, face-normal field, or area of a designated closed section);
3. define a map from that invariant to a candidate (r(l,s)), with dimensional calibration declared;
4. check whether the resulting (r(l,s)) satisfies the throat and asymptotic conditions;
5. only then compute (mathcal L_j(s)), its spectrum and its gap.

Until step 1 is completed, this coupling is **OPEN**.

## 6. Anti-Twin constraints

For a two-ended radial coordinate, the natural candidate is (l\mapsto-l). For the internal quaternionic fibre, a candidate involution may be quaternionic inversion (q\mapsto q^{-1}=\bar q), or the central antipode (q\mapsto-q). These are different maps and must not be conflated.

The central antipode is central in (2I); quaternionic inversion is not generally a group automorphism (it reverses multiplication). The correct action depends on whether the internal field is scalar, vector, group-valued, or a representation-valued section.

The metric is Anti-Twin symmetric only if
\[
\alpha(l)=\alpha(-l),\qquad r(l)=r(-l),
\]
and the internal metric and bundle connection are invariant under the chosen fibre action. An asymmetric Frolov solution instead has a sheet-exchange defect and a redshift observable
\[
\mathcal E_{AT}=\log(\alpha_+^0/\alpha_-^0).
\]

This quantity is odd under exchanging the two ends. It is a useful physical asymmetry parameter, but no relation between it and the finite graph gap has yet been derived.

## 7. Epistemic status

- **EXACT (standard geometry):** 600-cell f-vector ((120,720,1200,600)); (2I) has order 120; standard Frolov scalar Laplace–Beltrami reduction.
- **NUMERICALLY REPRODUCED HERE:** 120 coordinates, 12-regular graph, 720 edges, finite graph Laplacian spectrum and graph gap.
- **EXACT_CERTIFICATE (existing PR #1505):** quaternionic group closure and binary icosahedral group identification, subject to the PR's recorded GAP certificate.
- **RECOVERED NUMERICALLY VERIFIED / OPEN:** Molien/isotypic records T157 and T159; T158 Molien-to-Green transform remains OPEN.
- **OPEN:** complete Extended Jitterbug mobility; map from Jitterbug branch to (r(l)); metric-consistent 600-cell discretization of Frolov slices; Anti-Twin action on the full internal bundle; relation between redshift asymmetry and graph/continuum gap.

## 8. Reproduction

\`\`\`bash
python scripts/audits/frolov_600cell_gap_bridge.py
python -m pytest -q tests/test_frolov_600cell_gap_bridge.py
\`\`\`

No claim is made here that the Jitterbug mobility, the wormhole matter source, or a physical PSU realization has been established.


## 9. Lapse-dependent wave operator (important correction)

For the full static spacetime metric, the scalar d'Alembertian is

\\[
\\Box_g\\Phi=
-\\frac{1}{\\alpha(l)^2c^2}\\partial_t^2\\Phi
+\\frac{1}{\\alpha(l)r(l)^2}\\partial_l
  \\left(\\alpha(l)r(l)^2\\partial_l\\Phi\\right)
+\\frac{1}{r(l)^2}\\Delta_{S^2}\\Phi.
\\]

For a separated mode \\(\\Phi=e^{-i\\omega t}u(l)Y_{jm}(\\Omega)\\), the massless wave equation becomes

\\[
\\frac{1}{\\alpha r^2}\\frac{d}{dl}
  \\left(\\alpha r^2\\frac{du}{dl}\\right)
+\\left(\\frac{\\omega^2}{\\alpha^2c^2}
-\\frac{j(j+1)}{r^2}\\right)u=0.
\\]

This is where the lapse/redshift asymmetry enters propagation. It is not legitimate to infer a spectral-gap shift from \\(\\mathcal E_{AT}\\) without specifying \\(\\alpha(l),r(l)\\), boundary conditions at both ends, and the self-adjoint operator domain. The spatial Laplacian alone does not contain the lapse.


## 10. The missing geometric bridge: the 600-cell vertex link is an icosahedral S²

A useful correction to the first pass is that the **120-vertex graph is not the throat cross-section**, but the link of any one vertex in the simplicial 600-cell is an icosahedral 2-sphere. The audit `scripts/audits/q6_600cell_vertex_link_s2.py` reconstructs this link from the standard 600-cell coordinates and certifies the resulting integer incidence data:

- 12 link vertices, 30 link edges, 20 triangular faces;
- every link vertex has degree 5;
- every link edge belongs to exactly two link triangles;
- Euler characteristic (12-30+20=2).

The link adjacency characteristic polynomial is computed by integer Faddeev–LeVerrier arithmetic:
[
p_A(x)=(x-5)(x+1)^5(x^2-5)^3.
]
Consequently the unweighted icosahedral graph Laplacian has eigenvalues
[
0 (1),quad 5-\sqrt5 (3),quad 6 (5),quad
5+\sqrt5 (3),
]
and its first graph gap is (5-\sqrt5\simeq2.7639320225).

This is a **better angular candidate** for the Frolov throat than the global 600-cell vertex graph: it is a triangulated (S^2), matching the topology of the angular sections (r(l)^2d\Omega_2^2). It is still a coarse icosahedral graph, not the continuum sphere; the continuum scalar (S^2) eigenvalue is (j(j+1)=2) for (j=1), and no convergence or exact spectral identification is claimed.

A controlled radial discretization can now be specified without pretending it is already built. On radial nodes (l_k), take one copy of the icosahedral link per slice and assemble a generalized operator of the form
[
\mathsf L_h=M_h^{-1}\left(K_{r,h}
+\operatorname{diag}(r_k^{-2})\otimes K_{\Omega,h}\right),
]
where (M_h), (K_{r,h}) and (K_{\Omega,h}) are derived from the Frolov volume and Dirichlet forms, not chosen to fit a desired gap. In the continuum limit the separated operator must recover
[
-\frac1{r^2}\frac d{dl}\left(r^2\frac d{dl}\right)
+\frac{j(j+1)}{r^2}.
]
The icosahedral link supplies the angular topology and a first finite angular operator; the radial metric weights and refinement/convergence proof remain OPEN.

This also clarifies the role required of the Jitterbug: a verified finite-motion branch (q(s)) could deform the link geometry or define a radial section area (A(s)), after which a radius may be defined by (r(s)=\sqrt{A(s)/(4\pi)}). No such map is currently established. The 600-cell link is a geometric candidate for the (S^2) section; Jitterbug kinematics would have to provide a measured/derived family of sections; Frolov supplies the radial metric and wave operator. These are complementary roles, not an identification.

The exact-integer polynomial certificate is conditional on the coordinate-derived adjacency reconstruction; the script labels this honestly. It does not upgrade the global 600-cell gap to an exact continuum or wormhole gap.


### 10.1 Source-level correction: In2Infinity's “Extended Jitterbug” is a polyhedral sequence

The public In2Infinity description names the five-form sequence
[
\text{Octahedron}\to\text{Icosahedron}\to\text{Cuboctahedron}
\to\text{Snub Cube}\to\text{Rhombic Cuboctahedron},
]
with the cuboctahedron at the centre. This is the source's geometric programme; it is **not**, by itself, a fully specified Kiper-type rigid linkage. The public descriptions do not supply a complete body/joint incidence table, all hinge-axis placements, or a certified finite-motion branch. Therefore the T154 kinematic reconstruction must keep two questions separate:

1. reconstruct the source's exact vertex/edge/face correspondences and metric deformation rules between the five solids;
2. only if those data define rigid links and revolute joints, test whether the resulting assembly belongs to the Jitterbug-like linkage class.

The source also makes claims about orbital geometry and atomic radii. Those are not used as physical premises in this audit; only the stated polyhedral sequence is treated as source geometry. Relevant public descriptions: In2Infinity, “D-orbital Geometry – Part 1” (https://in2infinity.com/d-orbital-geometry-part-1) and “Geo-Quantum Mechanics” (https://in2infinity.com/theory/geo-quantum-mechanics). This narrows rather than closes T154: the shape sequence is recovered, while its exact deformation maps and mechanical realization remain OPEN.


## 11. Metric bridge at the icosahedral checkpoint

The icosahedron in the Extended Jitterbug sequence is not merely combinatorially similar to the 600-cell vertex link. The coordinate audit now projects the twelve neighbours of a chosen unit quaternion (q_0\in S^3\) onto its tangent sphere:
[
u_i=\frac{q_i-cq_0}{\sqrt{1-c^2}},\qquad
c=q_0\cdot q_i=\frac{\varphi}{2}.
]
For every link edge (ij), (q_i\cdot q_j=c), and hence
[
u_i\cdot u_j=\frac{c-c^2}{1-c^2}
=\frac{c}{1+c}=\frac1{\sqrt5}.
]
Thus the link is a regular icosahedron on the unit tangent (S^2\), with angular edge angle (\arccos(1/\sqrt5)) and chord
[
a_{S^2}=\sqrt{2-\frac2{\sqrt5}}.
]
On a Frolov sphere of radius (r(l)), the corresponding chord is exactly
[
a_{\rm angular}(l)=r(l)\sqrt{2-\frac2{\sqrt5}}.
]
This gives a concrete angular sampling map from the 600-cell to every spherical section of the Frolov geometry. It does **not** yet give a convergent spherical finite-element scheme; mass and stiffness forms and refinement are still required.

### 11.1 What the original Jitterbug actually supplies

Robert W. Gray's kinematic treatment of the original Fuller Jitterbug gives a parameter (γ) for the rotation of a rigid triangular face and the axial displacement of the moving triangle's face centre:
[
V(\gamma)=\sqrt{\frac23}\,EL\cos\gamma,
\qquad
\cos\theta=\frac{\sqrt3\cos\gamma}{\sqrt{1+2\cos^2\gamma}}.
]
This V is not a vertex radius: vertices follow elliptical arcs on cylinders, while V locates the triangle along its rotation axis. The motion has four fixed rotation axes; the triangles rotate and translate while preserving their edge lengths. This is a genuine kinematic parameterization for the original cuboctahedron–icosahedron–octahedron Jitterbug. The icosahedral checkpoint is therefore a defensible meeting point between the Jitterbug and the 600-cell link.

In2Infinity's Extended Jitterbug adds the snub cube and rhombic cuboctahedron and describes the extension in terms of progressively opening faces and polyhedral checkpoints. Its public description does not provide a complete set of rigid-body transforms, hinge axes, or closure equations for those additional stages. Therefore the original Gray parameter (γ) cannot be extrapolated to the full five-solid sequence without a new kinematic derivation.

### 11.2 Why this still does not determine the Frolov throat radius

The Jitterbug displacement (V(γ)) is a vertex/face kinematic coordinate, whereas Frolov's (r(l)) is the areal radius of a spherical orbit (area (4\pi r(l)^2)). They are different geometric observables. A relation such as (r(l)=\lambda V(\gamma(l))) would require:
1. a specified section whose area is computed from the linkage configuration;
2. a derived map (\gamma=\gamma(l)) with the two-ended symmetry or controlled asymmetry;
3. a scale calibration fixing (\lambda);
4. verification of (r(0)=b), (r'(0)=0), (r''(0)>0), and the required asymptotics.

No such section or map is supplied by the source. In particular, simply identifying (V) with (r) would not automatically produce a throat minimum. The Jitterbug-to-Frolov radial map therefore remains **OPEN**, even though the angular icosahedral map is now explicit.

Sources: R. W. Gray, *The Jitterbug Motion* (2002), https://rwgrayprojects.com/rbfnotes/polyhed/jitterbug/paper01/jbCurve.pdf; In2Infinity, *D-orbital Geometry – Part 1*, https://in2infinity.com/d-orbital-geometry-part-1.


### 11.3 Discrete metric checkpoints for the five uniform solids

As a metric comparison (not yet a common linkage), normalize each standard uniform solid to unit edge length and compare its circumradius (R_c):

| Stage | (R_c), unit edge |
|---|---:|
| Octahedron | (1/\sqrt2\simeq0.707107) |
| Icosahedron | (\sqrt{10+2\sqrt5}/4\simeq0.951057) |
| Cuboctahedron | (1) |
| Snub cube | (1.34371\ldots) |
| Rhombicuboctahedron | (1.39897\ldots) |

The last two numerical values and the cuboctahedral value are the standard Archimedean-solid circumradii tabulated for unit edge length. These values show that a **discrete** increasing size sequence can be assigned once a common edge scale (a) is stipulated: (r_i^{\rm candidate}=aR_{c,i}). But the common-edge hypothesis is not proved for the Extended Jitterbug linkage, and circumradius is not automatically the Frolov areal radius between checkpoints. This table is therefore a calibration dataset, not a derived wormhole profile.

At the 600-cell link checkpoint, the regular icosahedron instead has unit circumradius on its tangent (S^2), and edge chord (\sqrt{2-2/\sqrt5}\). Rescaling it to unit edge gives circumradius (\sqrt{10+2\sqrt5}/4), consistent with the standard icosahedral value above. This is an independent metric cross-check of the tangent-link identification.


### 11.4 The five checkpoints are not yet one kinematic family

The construction taxonomy matters. The standard polyhedral references classify:
- the cuboctahedron as a truncation/rectification product of cube/octahedron geometry;
- the small rhombicuboctahedron as an **expansion** of a Platonic solid;
- the snub cube as a **snubification**, moving cube faces outward with a twist and filling the gaps with triangular ribbons.

These are distinct geometric construction operations. They may be connected by a specially designed mechanism, but their occurrence in one ordered list does not supply that mechanism or a shared hinge graph. In particular, the original Fuller/Gray Jitterbug parameter is justified for the octahedron–icosahedron–cuboctahedron portion only; the two later stages require additional linkage constraints. This is the precise mechanical gap to close, not merely a missing numerical parameter.
