# Q6 polar caps: mesh refinement and Mosco test protocol

**Date:** 7 December 2026  
**Status:** executable research specification; no refinement/Mosco theorem is claimed by this document.  
**Related note:** `MOSCO_CONVERGENCE_VARIABLE_DISCRETE_COMPLEXES_PARONETTO_2026-12-07.md`

## 1. Objective

Turn the exact Q6 polar-kernel identity into a controlled mesh-refinement experiment. The experiment must answer, separately:

1. how the two seven-vertex polar caps are represented on a geometric reference mesh;
2. how the coarse polar subspace is prolonged to refined meshes;
3. whether the refined covariant-curvature operator has a corresponding seven-dimensional kernel;
4. whether the associated quadratic forms satisfy the two Mosco conditions;
5. whether any observed stability is combinatorial, geometric, or dependent on the chosen connection and boundary conditions.

The experiment is not a proof that the polar caps are the PSU–Anti-Twin throat. That requires a separate geometric map and metric/interface analysis.

## 2. Reference geometry: the six-cube

Use the unit six-cube
\[
\Omega=[0,1]^6
\]
with its standard Euclidean metric as the first reference domain. Label its 64 corners by bit strings
\[
v=(v_1,\ldots,v_6)\in\{0,1\}^6,
\qquad
x(v)=v.
\]
The Q6 antipode is
\[
\sigma(v)=v\oplus(1,1,1,1,1,1),
\]
which is the geometric central inversion (x\mapsto\mathbf1-x) on the corners.

Define the two polar caps:
\[
S_+=\{v:|v|\geq5\}
=\{31,47,55,59,61,62,63\},
\]
\[
S_-=\{v:|v|\leq1\}
=\{0,1,2,4,8,16,32\}.
\]
They are antipodal, each has seven vertices, and are disjoint.

**Interpretive limit:** this is a six-dimensional reference realization of the Q6 combinatorics. It is not a claim that the physical continuum has six spatial dimensions. A later geometric map may send this reference complex into a lower-dimensional or spacetime geometry, but that map must be specified independently.

## 3. Nested mesh family

For level \(m\geq0\), let
\[
\mathcal T_m=\{[i_1 2^{-m},(i_1+1)2^{-m}]\times\cdots\times
[i_6 2^{-m},(i_6+1)2^{-m}]:0\leq i_j<2^m\}
\]
be the uniform cubical mesh. Thus \(h_m=2^{-m}\), and every level is a nested refinement of the preceding one.

For the first implementation use cubical cochains (not an arbitrary triangulation), with oriented cells and incidence matrices. This preserves a transparent tensor-product structure and makes the coarse-to-fine maps unambiguous. A simplicial/Kuhn subdivision can be added later as an independent discretization check.

At each level construct:
- cochain spaces \(C^j(\mathcal T_m)\);
- incidence matrices \(D_m^j:C^j\to C^{j+1}\);
- positive mass/Hodge matrices \(M_{m,j}\);
- a discrete covariant differential \(d_{m,U}^j\), with link transports induced by a specified connection on the refined edges.

For an untwisted complex verify exactly \(D_m^{j+1}D_m^j=0\). For a gauged differential, do not impose this identity unless the connection/curvature convention actually implies it. The operator under investigation is
\[
F_m(U)=d_{m,U}^{1}d_{m,U}^{0}:C^0(\mathcal T_m)\to C^2(\mathcal T_m).
\]

## 4. Coarse-to-fine transport of the polar space

At level zero the coarse vertex basis is indexed by \(\{0,1\}^6\). Let
\[
W_\star=\operatorname{span}\{e_v:v\in S_+\},
\qquad
W_- = \operatorname{span}\{e_v:v\in S_-\}.
\]

Define the prolongation \(P_m^0:C^0(\mathcal T_0)\to C^0(\mathcal T_m)\) by tensor-product multilinear (Q1) interpolation of coarse nodal data. Equivalently, prolong each coarse nodal basis vector by its tensor-product hat function sampled at the refined vertices. Then set
\[
W_{\star,m}^{\mathrm{tr}}=P_m^0W_\star,
\qquad
W_{-,m}^{\mathrm{tr}}=P_m^0W_-.
\]
Record the rank and Gram matrix of each prolonged basis. Do not silently re-orthogonalize using the Euclidean coefficient metric: orthonormalization, when needed, must use the level-dependent vertex mass matrix.

This prolongation is a candidate geometric transport of the coarse subspace, not a claim that it is the kernel of \(F_m(U)\).

## 5. Curvature-kernel tests at each refinement level

For each level and each prescribed connection:
1. assemble \(F_m(U)\);
2. compute its numerical rank with a documented tolerance and singular-value gap;
3. compute a high-precision or exact rank certificate on the smallest levels;
4. compute an orthonormal basis of \(\ker F_m(U)\) in the chosen vertex inner product;
5. compare it with \(W_{\star,m}^{\mathrm{tr}}\) and \(W_{-,m}^{\mathrm{tr}}\).

Report at least:
\[
\dim\ker F_m(U),\quad
\dim W_{\star,m}^{\mathrm{tr}},\quad
\|P_{\ker F_m(U)}-P_{W_{\star,m}^{\mathrm{tr}}}\|_{M_{m,0}},
\]
and the principal angles between the two spaces. Also report the support distribution of kernel vectors over the two polar neighborhoods and the mesh interior.

Use at least three connection classes:
- trivial/flat connection;
- generic non-flat link phases;
- gauge-transformed copies of the same connection.

For gauge covariance test
\[
F_m(U^g)=G_{m,2}F_m(U)G_{m,0}^{-1},
\qquad
\ker F_m(U^g)=G_{m,0}\ker F_m(U),
\]
with residuals reported in the mass norms. This is a separate check from dimension stability.

**Important:** the level-zero identity \(F_0(U)W_\star=0\) does not imply \(F_m(U)P_m^0W_\star=0\) for \(m>0\). That is exactly one of the hypotheses to test, not an assumption.

## 6. Quadratic forms and Mosco convergence

For a fixed degree \(k\), define
\[
q_m^k(u_m)=\|d_{m,U}^ku_m\|_{M_{m,k+1}}^2
+\|\delta_{m,U}^ku_m\|_{M_{m,k-1}}^2,
\]
omitting absent endpoint terms. The discrete codifferential must be assembled as the adjoint with respect to the actual mass matrices:
\[
\delta_{m,U}^k=M_{m,k-1}^{-1}(d_{m,U}^{k-1})^*M_{m,k}.
\]

Choose explicit reconstruction maps \(J_m^k:C^k(\mathcal T_m)\to L^2\Lambda^k(\Omega)\), e.g. cubical Whitney reconstruction with a stated metric convention. Extend the forms to the fixed continuum Hilbert space by \(+\infty\) outside the reconstructed discrete subspaces.

Test the two Mosco conditions independently:

### (M1) Weak liminf

For sequences with bounded energy and \(J_m^ku_m\rightharpoonup u\), verify/establish
\[
q^k(u)\leq\liminf_{m\to\infty}q_m^k(u_m).
\]
Numerical experiments can search for counterexamples but cannot prove this universal statement. The proof needs uniform mass stability, weak identification of both \(d_mu_m\) and \(\delta_mu_m\), and correct boundary-domain handling.

### (M2) Strong recovery

For a dense smooth core, construct \(u_m\) with
\[
J_m^ku_m\to u,
\qquad
\limsup_m q_m^k(u_m)\leq q^k(u).
\]
Record separately the field, differential, and codifferential errors. Extend from the core by a density argument only after the relevant uniform estimates are proved.

Do not infer Mosco convergence from convergence of a finite list of eigenvalues or from convergence of the polar kernel dimension.

## 7. Geometry and boundary/interface variants

Run the reference experiment first on the full cube with one fixed boundary convention. Then add, as separate experiments:
- a pair of polar subdomains/neighborhoods with an explicitly defined interface;
- a curvilinear deformation with uniformly bounded and non-degenerate Jacobian;
- a neck-like geometry whose minimum cross-section is controlled by a parameter.

For each variant specify whether the polar caps are interior neighborhoods, boundary patches, or interface patches. These are analytically different cases and must not be conflated.

A candidate throat limit requires an explicit family of metrics/domains and a limiting interface condition. A shrinking neck can lead to different limit forms (decoupling, coupling, or an interface energy) depending on the scaling; Mosco convergence must determine which one occurs.

## 8. Required output artifacts

Each run should save:
- mesh parameters and cell counts by degree;
- connection seed/edge phases and gauge convention;
- mass-matrix construction and conditioning;
- prolongation matrices or reproducible construction metadata;
- singular values, rank tolerances, and exact certificates where available;
- kernel principal angles and polar-support diagnostics;
- M1/M2 test fields and separate energy/error tables;
- software versions and deterministic seeds.

Suggested machine-readable summary: `audits/Q6_POLAR_MESH_MOSCO_LEVELS.json`.

Suggested implementation entry point: `scripts/audit_q6_polar_mesh_mosco.py`.

## 9. Acceptance criteria and epistemic labels

| Claim | Minimum evidence | Status before the experiment |
|---|---|---|
| Two seven-vertex caps are antipodal | Exact Hamming combinatorics | PROVED |
| Level-zero polar kernel identity | Exact symbolic monomial cancellation already reported for the Q6 operator | PROVED, subject to retaining its certificate |
| Prolongation preserves dimension 7 | Full column rank of \(P_m^0|_{W_\star}\) | To test |
| Refined curvature kernel contains transported cap | Exact identity or verified residual at each level; symbolic proof for theorem status | OPEN |
| Refined kernel has dimension exactly 7 | Exact rank/kernel certificate | OPEN |
| Mosco M1 | Uniform analytic liminf proof | OPEN |
| Mosco M2 | Recovery construction and density proof | OPEN |
| Spectral convergence | Mosco plus suitable compactness and kernel control | OPEN |
| Polar caps map to PSU/Anti-Twin throat data | Explicit geometric map and interface metric analysis | CONJECTURAL |

## 10. Immediate implementation order

1. Implement the six-cube cubical mesh and incidence matrices for levels 0 and 1; verify \(D^{j+1}D^j=0\) exactly.
2. Implement Q1 prolongation and verify it reproduces all 64 coarse nodal basis vectors at level zero and preserves the rank of the seven-column polar basis.
3. Add a connection data model and gauge transformation tests.
4. Assemble \(F_m(U)\) and test whether the prolonged polar space lies in its kernel. Do not assume it does.
5. Add mass matrices, Whitney reconstruction, and the degree-zero Dirichlet form first.
6. Establish scalar Mosco M1/M2 before attempting the full Hodge form and adjoint consistency.
7. Only then add curvilinear maps and neck/interface variants.

The first deliverable is a reproducible discrete refinement experiment. The mathematical deliverables are separate: a kernel-persistence theorem, scalar Mosco convergence, and finally Hodge-form Mosco convergence. None should be inferred from another without proof.
