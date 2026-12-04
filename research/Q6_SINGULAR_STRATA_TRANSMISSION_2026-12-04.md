# Q6 singular strata and transmission conditions — 2026-12-04

## Purpose and scope

This note isolates the singular-stratum issue that must be settled before interpreting a refined Q6 1-form spectrum as a continuum Maxwell spectrum. It concerns the **2-skeleton** of the 6-cube, not the full six-dimensional cube. These are different geometric objects:

- The full cubical 6-cell is a six-dimensional manifold with corners; its interior is not singular.
- Its 2-skeleton, considered by itself as a two-dimensional polyhedral complex, is non-manifold along every edge and at every vertex.

The local combinatorics below are exact. The analytic self-adjoint realization and its continuum limit remain open.

## 1. Exact local links of the Q6 2-skeleton

Write the vertices of the 6-cube as (v\in\{0,1\}^6). Its 2-skeleton has

\[
N_0=2^6=64,\qquad N_1=6\,2^5=192,\qquad
N_2=\binom62 2^4=240.
\]

Every edge is parallel to one coordinate axis. A square containing that edge is obtained by choosing one of the other five coordinate axes. Thus

\[
\boxed{\text{each 1-cell belongs to exactly five square 2-cells}.}
\]

At an interior point of an edge, a sufficiently small transverse link in the 2-skeleton is therefore a set of five points, not the two points that occur for a surface without boundary. The local model is a **five-page book**: five half-planes share their common boundary line.

At a vertex, the link has six vertices (the six coordinate directions) and one link-edge for every pair of directions (the corresponding square corner). Hence

\[
\boxed{\operatorname{Lk}(v)=K_6,\quad |V(K_6)|=6,\quad |E(K_6)|=15.}
\]

A surface vertex would have link a circle (or an interval at a boundary); (K_6) is neither. This proves that the 2-skeleton is not a 2-manifold at its vertices either.

These statements are independent of any metric, mass matrix, eigensolver, or spectral threshold.

## 2. What the singularity means analytically

A differential operator on this stratified complex is not specified by incidence matrices alone. One must choose:

1. a Hilbert space and inner product on each open square (and compatible edge/vertex trace spaces);
2. a global form domain specifying which traces are identified across the five pages;
3. a closed differential (d) and its Hilbert adjoint (\delta);
4. boundary conditions on the external boundary, if any;
5. the resulting self-adjoint operator domain.

For a scalar (H^1)-type energy on the five-page book, the natural glued form domain identifies the five page traces on the common spine. The weak Euler–Lagrange equation then gives a Kirchhoff balance: the sum of the five outward conormal fluxes is zero, in the absence of a line source. This is a **candidate natural transmission condition**, not a theorem about every possible extension.

For a 1-form Maxwell/Hodge problem, the analogous construction must be made from the global de Rham complex. In a conforming lowest-order discretization, the edge degree of freedom is single-valued and shared by all incident pages. This enforces the discrete tangential-trace identification. The complementary flux balance must arise from the adjoint and the chosen energy form; it must not be inserted as an arbitrary extra penalty.

At vertices, the (K_6) link creates a second junction problem. Edgewise conditions alone do not automatically settle the vertex domain. The vertex trace/capacity behavior and any residual vertex flux balance must be derived from the closure of the global quadratic form.

## 3. Variational definition to use for the Maxwell audit

Let (C^0\xrightarrow{D_0}C^1\xrightarrow{D_1}C^2) be the cochain complex, with positive definite mass matrices (M_0,M_1,M_2). The natural discrete 1-form energy is

\[
q_1(\omega)=
\|M_0^{-1/2}D_0^TM_1\omega\|_2^2+
\|M_2^{1/2}D_1\omega\|_2^2.
\]

Equivalently,

\[
q_1(\omega)=
(D_0^TM_1\omega)^TM_0^{-1}(D_0^TM_1\omega)
+(D_1\omega)^TM_2(D_1\omega).
\]

The generalized eigenproblem is

\[
\boxed{
\left(M_1D_0M_0^{-1}D_0^TM_1+D_1^TM_2D_1\right)\omega
=\lambda M_1\omega.
}
\]

This formula is for the stated cochain inner products and incidence convention. It makes the role of the mass matrices explicit. The unweighted matrix (D_0D_0^T+D_1^TD_1) is a combinatorial probe, not the geometric Maxwell operator on a specified continuum domain.

For a refined complex, the mass assembly must respect the same global trace identifications. Otherwise a numerically stable spectrum can correspond to a different operator/domain.

## 4. A controlled five-page local model

Before solving the full Q6 refinement problem, construct a local model consisting of five unit squares glued along one common edge. Assemble:

- one shared pair of spine vertices and one shared spine edge;
- five independent outer vertex pairs and their page edges;
- one square per page;
- local (M_0,M_1,M_2) contributions, assembled by identifying shared global degrees of freedom.

Then compare three explicitly different domains:

A. **Conforming/glued:** one shared trace on the spine (the canonical complex assembled from shared DOFs).

B. **Decoupled pages:** duplicate spine DOFs, so each page has its own trace. This is a direct sum of five page operators, not the glued Q6 operator.

C. **Penalty coupling:** duplicate traces with a penalty \eta\sum_{a<b}\|\operatorname{tr}_a-\operatorname{tr}_b\|^2. Track eigenvalues as \eta\to\infty. This is a convergence experiment toward A, not a substitute for defining A.
C. **Penalty coupling:** duplicate traces with a penalty \(\eta\sum_{a<b}\|\operatorname{tr}_a-\operatorname{tr}_b\|^2\). Track eigenvalues as \(\eta\to\infty\). This is a convergence experiment toward A, not a substitute for defining A.

For each model, check positivity, kernel dimension, exact chain identity, and eigenvalue behavior. Do not compare raw eigenvalues across models without accounting for their different mass matrices and domains.

## 5. Required falsification checks

- The five-page edge incidence is exactly five at every Q6 edge.
- Every vertex link is exactly (K_6).
- The assembled incidence maps satisfy (D_1D_0=0) exactly over integers.
- Shared edge degrees of freedom are represented once in the conforming model.
- The mass matrices are symmetric positive definite on the assembled spaces (after any explicitly declared essential constraints).
- The generalized Maxwell operator is self-adjoint in the (M_1) inner product and nonnegative.
- Kernel dimensions are reported, not silently discarded; harmonic 1-forms must be interpreted using the topology and boundary conditions.
- Refinement comparisons use the same geometric domain and compatible mass scaling.

## 6. Epistemic status

**EXACT_CERTIFICATE:** Q6 cell counts; five square pages per edge; vertex link (K_6); non-manifold character of the 2-skeleton.

**MATHEMATICAL_FORMULATION:** global cochain energy and the mass-weighted generalized 1-form eigenproblem above.

**CANDIDATE:** five-page local FEEC transmission benchmark and penalty-to-glued comparison.

**OPEN:** precise closed form domain at edge and vertex strata; proof of self-adjointness for the chosen stratified realization; compactness/resolvent convergence under cubical refinement; Mosco convergence; convergence of Maxwell eigenspaces; relation between the 2-skeleton model and the full six-dimensional cubical-cell model.

No continuum Maxwell convergence claim is made here.


## 7. Refinement warning: the local page count is not uniformly five

The five-page statement above applies to the **unrefined boundary Q6 2-skeleton**. Devin's (3^6)-vertex level-1 grid is a different object: the 2-skeleton of the full subdivided six-cube. Its local incidence varies with the position of an edge.

For an edge parallel to axis (i), let (k_j\in\{0,1,2\}) be its fixed grid coordinate on each transverse axis (j\ne i). The number of unit squares containing that edge is exactly

\[
p(e)=\sum_{j\ne i}\left(\mathbf 1_{k_j>0}+\mathbf 1_{k_j<2}\right).
\]

Thus (5\le p(e)\le10): a boundary-transverse edge has five pages, while an edge interior in all five transverse coordinates has ten. At a grid vertex (v\), let (m_i(v)\in\{1,2\}) be the number of available incident coordinate directions along axis (i). The link graph of the 2-skeleton has (\sum_i m_i(v)) vertices and, for every pair (i\ne j), all (m_i(v)m_j(v)) edges joining the two direction classes. At a fully interior grid vertex this is the complete 6-partite graph with two vertices in each part, with 12 vertices and 60 edges.

This distinction is essential: the original Q6 boundary 2-skeleton has edge link five points and vertex link (K_6); the refined full-cube 2-skeleton has position-dependent edge and vertex links. Neither should be confused with the full six-dimensional cubical complex, whose higher-dimensional cells fill these local sectors. The singularity analysis must state which of these three objects is being refined.

The regression suite reconstructs vertex links from the incident square corners (rather than hard-coding the expected graph). For the fully interior level-1 grid vertex it uses signed coordinate directions and verifies all 60 cross-axis link edges of the complete 6-partite graph. The focused GitHub Actions run `47359729861` passed after this stronger incidence-based check.


## 8. Five-page book: explicit cochain benchmark

### 8.1 Incidence model

Take five oriented unit squares. In page i, orient the boundary as

`-s + a_i + c_i + b_i`,

where s is the common spine edge and (a_i,c_i,b_i) are the three page-private edges. The page has two spine endpoints and two private vertices.

- **Glued complex:** 12 vertices, 16 edges (one shared spine edge), 5 faces.
- **Decoupled complex:** 20 vertices, 20 edges, 5 faces (each page has its own spine copy).

With the incidence convention used in the regression, the integer matrices satisfy (D_1D_0=0) exactly. Their ranks are respectively

- glued: rank (D_0=11), rank (D_1=5);
- decoupled: rank (D_0=15), rank (D_1=5).

In both cases (dim C^1=operatorname{rank}D_0+operatorname{rank}D_1), so the first cohomology and harmonic 1-form kernel vanish. This agrees with the topology: a union of disks glued along a common interval is contractible.

### 8.2 Conforming assembly from page-local unit masses

Let (P_0) and (P_1) duplicate the two shared spine vertices and the shared spine edge into the five page-local copies. They obey the exact chain-map identities

[
D_0^{
m dec}P_0=P_1D_0^{
m glue},qquad
D_1^{
m dec}P_1=D_1^{
m glue}.
]

Thus both the 0-cochain and 1-cochain traces are identified compatibly with the differential. Starting from identity local masses on each page, the assembled masses are

[
M_0=P_0^TP_0=operatorname{diag}(5,5,1,ldots,1),
qquad
M_1=P_1^TP_1=operatorname{diag}(5,1,ldots,1),
qquad M_2=I_5.
]

For this explicitly stated toy inner product, the 1-form stiffness is

[
K_1=M_1D_0M_0^{-1}D_0^TM_1+D_1^TM_2D_1,
qquad K_1x=lambda M_1x.
]

The regression computes the generalized spectrum

[
oxed{1^{(4)}, 2^{(2)}, 3^{(8)}, 4^{(2)}}.
]

The superscript denotes multiplicity. This is a finite-dimensional benchmark with unit page-local cochain masses, **not** a geometric Whitney mass matrix or a continuum Maxwell prediction.

### 8.3 Decoupled pages

For five independent unit-mass square complexes, the direct-sum 1-form matrix is

[
K_1^{
m dec}=D_0^{
m dec}(D_0^{
m dec})^T+
(D_1^{
m dec})^TD_1^{
m dec}.
]

Its spectrum is

[
oxed{2^{(10)}, 4^{(10)}}.
]

The difference from the glued spectrum is expected: this is a different cochain complex and a different operator domain, not a numerical approximation to the glued one.

### 8.4 Edge-only penalty: a deliberate negative control

Let (B) compare the five copies of the spine **1-cochain** and set

[
K_eta=K_1^{
m dec}+eta B^TB.
]

As (eta	oinfty), four jump modes become stiff. The remaining 16 eigenvalues converge to the spectrum of the edge-equality constrained subspace:

[
oxed{2^{(6)}, 3^{(4)}, 4^{(6)}}.
]

This is **not** the conforming glued spectrum above. The reason is structural, not a failed eigensolver: the penalty identifies the common edge coefficient but leaves the duplicated spine endpoint 0-cochains independent. It therefore does not impose the full subcomplex identification, nor the adjoint associated with the assembled (M_0,M_1).

This negative control is important. A penalty on tangential 1-form traces alone cannot be advertised as convergence to the glued Maxwell operator. A valid penalty-to-glued theorem must couple the 0- and 1-cochain trace constraints compatibly and derive the adjoint from the resulting constrained inner products.

### 8.5 Status and next analytic step

- **EXACT_CERTIFICATE:** incidence chain identities; chain-map identities for (P_0,P_1); page/vertex/edge/face counts; vanishing first cohomology for these finite complexes.
- **NUMERICALLY_VERIFIED:** the three spectra for the stated finite matrices and unit local masses; four penalty jump modes diverge while the 16 edge-constrained modes approach the edge-only limit.
- **OPEN:** a penalty family on the full compatible 0-/1-cochain trace system whose resolvents converge to the assembled glued operator; replacement of unit local masses by metric/Whitney mass matrices; uniform estimates as the number of pages and refinement level grow.

No continuum or physical Maxwell claim follows from this local toy spectrum.


## 9. Compatible trace quotient: identify C0 and C1 before taking the adjoint

The edge-only negative control in §8.4 leaves the two spine endpoint values duplicated. The corrected algebraic construction therefore introduces **two** jump maps on the five-page decoupled complex:

- (C_0:C^0_{\rm dec}\to\mathbb R^8): four page-to-page comparisons for each of the two spine endpoint values;
- (C_1:C^1_{\rm dec}\to\mathbb R^4): four comparisons of the five spine-edge coefficients.

Let (P_0:C^0_{\rm glue}\to C^0_{\rm dec}) and (P_1:C^1_{\rm glue}\to C^1_{\rm dec}) be the local-copy injections. The exact constraints are

\[
C_0P_0=0,\qquad C_1P_1=0,
\]
\[
\ker C_0=\operatorname{im}P_0,\qquad
\ker C_1=\operatorname{im}P_1.
\]

The regression certifies the equalities by exact integer annihilation and matching rank/nullity:
\[
\operatorname{rank}C_0=8,\quad \operatorname{rank}P_0=12,
\qquad
\operatorname{rank}C_1=4,\quad \operatorname{rank}P_1=16.
\]

The quotient must commute with the differential:
\[
D_0^{\rm dec}P_0=P_1D_0^{\rm glue},\qquad
D_1^{\rm dec}P_1=D_1^{\rm glue}.
\]
This is the chain-map compatibility condition. It is stronger than merely forcing equality of the five edge coefficients.

### Adjoint after quotienting

With identity page-local masses, the induced global masses are
\[
M_0=P_0^TP_0,\qquad M_1=P_1^TP_1,\qquad M_2=I_5.
\]
The codifferential is then defined on the quotient complex, not copied from the five disconnected pages:
\[
\delta_1=M_0^{-1}(D_0^{\rm glue})^TM_1.
\]
Consequently,
\[
K_1=M_1D_0^{\rm glue}\delta_1
 +(D_1^{\rm glue})^TM_2D_1^{\rm glue},
\qquad K_1x=\lambda M_1x.
\]
The regression additionally checks the adjoint identity
\[
\langle D_0u,w\rangle_{M_1}
=\langle u,\delta_1w\rangle_{M_0}
\]
for a deterministic numerical probe. The resulting generalized spectrum is exactly the previously reported glued benchmark
\[
1^{(4)},\;2^{(2)},\;3^{(8)},\;4^{(2)}.
\]

### What this does—and does not—establish

**EXACT_CERTIFICATE:** both trace kernels are precisely the images of their quotient injections; both differentials commute with the quotient; induced masses are positive definite; the codifferential satisfies the mass-adjoint identity.

**NUMERICALLY_VERIFIED:** the quotient Maxwell matrix has the stated finite-dimensional spectrum for the declared unit page-local masses.

**NOT YET PROVED:** convergence of a soft penalty family as \(\eta\to\infty\), norm-resolvent or Mosco convergence, or uniform estimates under refinement. In particular, adding \(\eta C_0^TC_0\) and \(\eta C_1^TC_1\) to unrelated blocks of a decoupled Laplacian is not automatically a valid Maxwell penalty: the adjoint must be induced by the constrained masses. The new test therefore certifies the compatible **hard quotient** and its adjoint first. A soft-penalty theorem must be built from this quotient form and proved separately; no penalty-convergence claim is made in this PR.


## 11. Simultaneous soft penalty on the full cochain complex

The nested construction in §10 still imposed the 0-cochain trace exactly. The next finite-dimensional step softens the **0- and 1-cochain trace constraints simultaneously**, while retaining the quotient differential and its induced adjoint as the target operator.

### Full quotient data

Let the decoupled page-local complex have dimensions
\[
(\dim C^0_{\rm dec},\dim C^1_{\rm dec},\dim C^2_{\rm dec})=(20,20,5),
\]
and the glued quotient have dimensions
\[
(\dim C^0_{\rm glue},\dim C^1_{\rm glue},\dim C^2_{\rm glue})=(12,16,5).
\]
Set
\[
\mathcal P=\operatorname{diag}(P_0,P_1,I_5):\mathbb R^{33}\to\mathbb R^{45},
\qquad
\mathcal C=\operatorname{diag}(C_0,C_1,0):\mathbb R^{45}\to\mathbb R^{12}.
\]
The face variables are already page-distinct, so there is no C2 jump constraint in this five-page model. The exact identities
\[
\mathcal C\mathcal P=0,\qquad
\ker\mathcal C=\operatorname{im}\mathcal P,\qquad
\operatorname{rank}\mathcal C=12
\]
follow from the degree-wise trace certificates. The chain-map identities remain
\[
D_0^{\rm dec}P_0=P_1D_0^{\rm glue},\qquad
D_1^{\rm dec}P_1=D_1^{\rm glue}.
\]

### Quotient Hodge form

With the induced positive masses
\[
M_k=P_k^TP_k\quad(k=0,1),\qquad M_2=I_5,
\]
form the three symmetric coordinate stiffness matrices
\[
K_0=D_0^TM_1D_0,
\]
\[
K_1=M_1D_0M_0^{-1}D_0^TM_1+D_1^TM_2D_1,
\]
\[
K_2=M_2D_1M_1^{-1}D_1^TM_2.
\]
Here and below, the D matrices in the quotient formulas are the glued incidence maps. These are the degree-wise Hodge Laplacian quadratic forms (M_k\Delta_k), not three unrelated penalties. Their generalized spectra retain the harmonic dimensions: for this contractible five-page book, \(b_0=1\), \(b_1=b_2=0\).

Write \(K=\operatorname{diag}(K_0,K_1,K_2)\) and \(M=\operatorname{diag}(M_0,M_1,M_2)=\mathcal P^T\mathcal P\). A minimum-norm left inverse and one symmetric nonnegative ambient extension are
\[
R=M^{-1}\mathcal P^T,\qquad A=R^TKR.
\]
Then
\[
R\mathcal P=I_{33},\qquad
\mathcal P^TA\mathcal P=K,\qquad
\mathcal P^T\mathcal P=M.
\]
Thus the restricted Rayleigh quotient on \(\ker\mathcal C=\operatorname{im}\mathcal P\) is exactly the full quotient Hodge problem in all three degrees.

### Simultaneous penalty and its exact spectrum

Define
\[
A_\eta=A+\eta\mathcal C^T\mathcal C,\qquad \eta>0,
\]
on the 45-dimensional ambient direct-sum cochain space with Euclidean mass. Since \(A\) has range in \(\operatorname{im}\mathcal P=\ker\mathcal C\), the quotient and constraint-normal subspaces are orthogonal invariant blocks for this chosen extension. Therefore, in this particular minimum-norm extension, the 33 low eigenvalues are **exactly** the union (with multiplicity) of the three quotient generalized Hodge spectra, while the 12 stiff eigenvalues are exactly
\[
\eta\,\operatorname{spec}_{>0}(\mathcal C\mathcal C^T)
=\eta\,(1^{(9)},5^{(3)}).
\]
The Gram spectrum follows from the actual jump rows: the eight C0 rows form two copies of \(I_4+\mathbf1\mathbf1^T\), and the four C1 rows form one copy. No C2 rows are present. This exact block split is stronger than merely observing convergence at large \(\eta\).

For a general symmetric extension that couples the quotient and constraint-normal subspaces, the finite-dimensional min-max penalty theorem gives convergence of the low eigenvalues to the constrained quotient spectrum and divergence of the 12 normal modes; finite-\(\eta\) corrections need not vanish. The exact finite-\(\eta\) equality above is specific to the stated minimum-norm extension.

### Verification and epistemic status

The regression checks exact integer chain-map and trace-kernel identities, positive induced masses, nonnegative degree-wise Hodge spectra, the Betti kernel dimensions, the 33-dimensional constrained spectrum, and all 12 stiff slopes at \(\eta=10^2,10^3,10^4\).

- **PROVED (finite-dimensional):** the quotient restriction and orthogonal block decomposition for the specified extension; the penalty spectrum is the quotient spectrum plus the 12 exact stiff modes.
- **EXACT_CERTIFICATE:** \(\mathcal C\mathcal P=0\), rank/nullity, chain-map identities, and the Gram eigenvalue multiplicities \(1^{(9)},5^{(3)}\).
- **NUMERICALLY_VERIFIED:** computed finite matrices, positivity, harmonic dimensions, and the three penalty values.
- **OPEN:** geometric Whitney/Hodge mass matrices; a continuum closed-form domain on the stratified book; Mosco or norm-resolvent convergence on a stratified space; uniform estimates under refinement; and any physical Maxwell limit. This finite-dimensional result does not settle those analytic or physical questions.


## 12. Geometric cubical Whitney/FEEC masses on the five-page book

Section 11 used identity page-local cochain masses. This section replaces that simplifying inner product with **geometric local mass matrices** for the Euclidean unit square. The result is still a finite five-page benchmark; it is not yet a refinement or continuum theorem.

### Local tensor-product Whitney basis

Use local vertex order \((00,10,01,11)\), local edge order \((\text{bottom},\text{left},\text{top},\text{right})\), and the orientations already encoded by the local incidence matrices. In particular, the right edge is oriented downward, which fixes the negative sign in the vertical off-diagonal mass entry.

For the one-dimensional linear basis on \([0,1]\), set
\[
G=\begin{pmatrix}1/3&1/6\\1/6&1/3\end{pmatrix}.
\]
The degree-zero tensor-product mass is
\[
M_{0,\mathrm{loc}}=G\otimes G
=\begin{pmatrix}
1/9&1/18&1/18&1/36\\
1/18&1/9&1/36&1/18\\
1/18&1/36&1/9&1/18\\
1/36&1/18&1/18&1/9
\end{pmatrix}.
\]
For the cubical Whitney 1-form basis, the horizontal and vertical blocks are orthogonal in the Euclidean metric:
\[
M_{1,\mathrm{loc}}=
\begin{pmatrix}
1/3&0&1/6&0\\
0&1/3&0&-1/6\\
1/6&0&1/3&0\\
0&-1/6&0&1/3
\end{pmatrix}.
\]
The degree-two basis is the constant unit-area form, so
\[
M_{2,\mathrm{loc}}=(1).
\]
These are integrals of the local tensor-product basis inner products over the unit square, not identity or lumped masses. Both nontrivial local mass matrices are symmetric positive definite.

### Geometric assembly and quotient

Let \(M_{\mathrm{dec}}=\operatorname{diag}(M_{0,\mathrm{dec}},M_{1,\mathrm{dec}},M_{2,\mathrm{dec}})\) be assembled as the direct sum of the five local square contributions. The geometric quotient mass is the pullback
\[
M_{\mathrm{q}}=\mathcal P^T M_{\mathrm{dec}}\mathcal P
=\operatorname{diag}(M_{0,\mathrm{q}},M_{1,\mathrm{q}},M_{2,\mathrm{q}}).
\]
This replaces the previous counting masses \(P_k^TP_k\). The quotient differentials remain the same exact glued incidence maps, and their codifferentials are recomputed from the geometric masses:
\[
\delta_1=M_{0,\mathrm{q}}^{-1}D_0^TM_{1,\mathrm{q}},
\qquad
\delta_2=M_{1,\mathrm{q}}^{-1}D_1^TM_{2,\mathrm{q}}.
\]
The three coordinate Hodge stiffnesses are
\[
K_0=D_0^TM_{1,\mathrm{q}}D_0,
\]
\[
K_1=M_{1,\mathrm{q}}D_0\delta_1+D_1^TM_{2,\mathrm{q}}D_1,
\qquad
K_2=M_{2,\mathrm{q}}D_1\delta_2.
\]
The generalized problems are \(K_kx=\lambda M_{k,\mathrm{q}}x\). Thus the metric enters both the energy and the Hilbert adjoint.

### Correctly weighted soft penalty

A geometric mass changes the orthogonal complement of the trace kernel. The ambient left inverse must therefore be mass weighted:
\[
R=M_{\mathrm{q}}^{-1}\mathcal P^TM_{\mathrm{dec}},
\qquad R\mathcal P=I,
\qquad A=R^TKR.
\]
The penalty eigenproblem is now the generalized problem
\[
\boxed{(A+\eta\mathcal C^T\mathcal C)x
=\lambda M_{\mathrm{dec}}x.}
\]
It would be incorrect to retain the Euclidean-mass formula from §11 unchanged. In the ambient geometric inner product, the quotient and constraint-normal spaces split orthogonally for this minimum-norm extension. The twelve stiff slopes are the positive eigenvalues of
\[
\mathcal C M_{\mathrm{dec}}^{-1}\mathcal C^T,
\]
which the assembled unit-square Whitney matrices give as
\[
\boxed{(4,4,4,8,8,8,20,24,24,24,40,120).}
\]
Consequently the 33 quotient eigenvalues are exactly the union of the degree-wise geometric Hodge spectra, and the 12 stiff eigenvalues are \(\eta\) times the listed slopes for this particular extension.

### Numerical spectrum and status

For the Euclidean unit-square convention above, the degree-wise generalized spectra are:

\[
\operatorname{spec}(\Delta_0)=
(0,3^{(4)},12^{(2)},15^{(4)},24),
\]
\[
\operatorname{spec}(\Delta_1)=
(3^{(4)},12^{(2)},15^{(10)},24^{(2)}),
\]
\[
\operatorname{spec}(\Delta_2)=
(15^{(4)},24).
\]
The multiplicities sum to dimensions 12, 16, and 5 respectively. There is one harmonic 0-form and no harmonic 1- or 2-forms, as expected for this contractible complex with the stated cochain realization.

The regression assembles the local masses, checks positive definiteness, verifies the geometric pullback mass and mass-weighted left inverse, and compares all 45 generalized eigenvalues at \(\eta=10^2,10^3,10^4\) against the exact quotient-plus-stiff-mode split.

- **PROVED (finite-dimensional):** the weighted orthogonal splitting and exact penalty spectrum for the specified cubical Whitney masses and minimum-norm extension.
- **EXACT_CERTIFICATE:** local mass formulas by basis integration; trace kernel and chain-map identities inherited from the integer quotient maps.
- **NUMERICALLY_VERIFIED:** positive definiteness, degree-wise generalized spectra, and the 12 geometric penalty slopes and full spectrum at three penalty strengths.
- **OPEN:** anisotropic/non-unit cell geometry; higher-order cubical or simplicial FEEC spaces; mass assembly on the refined Q6 grid; refinement-uniform spectral estimates; convergence of discrete resolvents/eigenspaces; a closed continuum domain at the book spine and its vertices.

The result is a genuine geometric FEEC mass benchmark on five unit squares, but not a continuum Maxwell convergence theorem and not yet a full-Q6 refinement result.


### Exact rational characteristic-polynomial certificate

The geometric spectra and penalty slopes are not merely rounded eigenvalue observations. With the local mass entries represented as exact rationals, the degree-wise generalized characteristic polynomials factor as
\[
\det(K_0-\lambda M_{0,\mathrm q})=
\frac{25}{2821109907456}\lambda(\lambda-24)
(\lambda-15)^4(\lambda-12)^2(\lambda-3)^4,
\]
\[
\det(K_1-\lambda M_{1,\mathrm q})=
\frac{5}{241864704}(\lambda-24)^2
(\lambda-15)^8(\lambda-12)^2(\lambda-3)^4,
\]
\[
\det(K_2-\lambda M_{2,\mathrm q})=
-(\lambda-24)(\lambda-15)^4.
\]
The exact characteristic polynomial of the geometric constraint Gram matrix is
\[
\det(\lambda I-\mathcal C M_{\mathrm{dec}}^{-1}\mathcal C^T)
=(\lambda-120)(\lambda-40)(\lambda-24)^3
(\lambda-20)(\lambda-8)^3(\lambda-4)^3.
\]
The test suite checks these factorizations over rational arithmetic using SymPy. Accordingly, the displayed degree-wise eigenvalue multisets and all twelve penalty slopes have **EXACT_CERTIFICATE** status for the declared unit-square cubical Whitney convention; the floating-point penalty runs remain an independent numerical regression.
