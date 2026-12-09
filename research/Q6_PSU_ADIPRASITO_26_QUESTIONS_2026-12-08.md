# Q6–PSU–QLG–ZPE: answers to the 26 mathematical questions
**Date:** 2026-12-08  
**Purpose:** preparation dossier for the discussion on combinatorial Hodge theory and the PSU–Anti-Twin construction  
**Epistemic rule:** every statement below is classified as a finite-combinatorial identity, a conditional mathematical construction, a numerical result, or an open physical hypothesis. No physical interpretation is inferred merely from a matching dimension or spectrum.

## Executive position

The programme can be organized as
\[
\text{Q6 cell complex}
\to \text{links / sheaves}
\to \text{Hodge operators}
\to \text{two-sheet connection}
\to \text{positive stiffness}
\to \text{finite-mode ZPE}.
\]
The first and last finite-dimensional algebraic steps can be implemented and tested. The bridge from local combinatorial Hodge theory to a canonical global Lefschetz structure, and the bridge from the effective stiffness to a physical PSU action and renormalized gravitational vacuum stress, remain open.

The relevant Q6 object is the Cartesian product of two 3-cube graphs, equivalently the 6-cube graph, with its standard cubical cell structure. The 64 vertices, 192 edges and 240 square faces are its 2-skeleton data, not the complete list of cells of the 6-cube.

---

# I. Cell complex and local links

### 1. What exactly is Q6?

Let
\[
Q_6=Q_3\square Q_3,\qquad V=\{0,1\}^6.
\]
The graph has 64 vertices and 192 edges. Its standard full cubical cell structure has f-vector
\[
(f_0,\ldots,f_6)=(64,192,240,160,60,12,1).
\]
Thus the 2-skeleton has 64 vertices, 192 edges and 240 square 2-cells. The 160 three-cubes and higher cells must be retained whenever a question concerns links, local manifold structure, or higher boundary maps.

For oriented cellular chains, the boundary operators satisfy
\[
\partial_k\partial_{k+1}=0.
\]
For the cochain convention used in the codebase, \(D_0\) is 192×64 and \(D_1\) is 240×192, with \(D_1D_0=0\). The corresponding 3-cell boundary operator supplies the next identity.

**Status:** exact finite-combinatorial construction. Do not identify the 2-skeleton with the full 6-cube.

### 2. Should the square plaquettes be triangulated?

A square with side length \(a\) is split along one diagonal of length \(a\sqrt2\):
\[
a^2=2\left(\frac{a^2}{2}\right).
\]
Applied to all 240 square faces, this gives 480 triangles and 240 derived diagonal edges, hence 432 edges in the refined 1-skeleton. The original cubical complex remains the reference complex.

The diagonal holonomy is the ordered product along the corresponding two-edge boundary path. It is therefore derived from the original edge data; it is not a new independent \(\mathbb Z_2\) degree of freedom. Mixed diagonal choices are allowed only with consistent orientation and incidence bookkeeping.

**Status:** exact refinement and chain-identity checks are implemented in the stacked Q6 triangulation work. A physical metric is not supplied by combinatorics alone.

### 3. What are the links, and are they spheres?

A link must be defined relative to a specified cell complex and a specified convention (cubical link, simplicial link after subdivision, or link in the face poset). For the standard single 6-cube, the vertex link in the usual cubical-to-simplicial local-direction convention is a 5-simplex. This is not the same local object as the spherical link of an interior point in a closed 6-manifold.

For other faces, boundary status matters: links in a cube-as-ball can be ball-like, whereas links in a closed cubical manifold can be spheres. It is therefore incorrect to assume that every Q6 link is a sphere without specifying the ambient complex and the face.

**Status:** the correct link family is a construction task, not a blanket topological assumption.

### 4. How should the local link structures be built?

Use the face poset and, where useful, its barycentric subdivision. In the order complex, simplices are chains of incident faces; links can then be computed from the lower and upper intervals of the selected face. For each link, record its vertices, facets, dimension, boundary status, homology and incidence matrices.

Construct local cochain complexes and local Hodge operators on each link. Then define restriction/transport maps and test whether the local structures are compatible on intersections and assemble into a global cellular or sheaf complex.

**Status:** proposed exact workflow. A complete all-links certificate is not yet claimed.

---

# II. Hodge operators and combinatorial Lefschetz theory

### 5. What is the correct discrete Hodge Laplacian?

Let \(C^k\) be the cellular cochains, \(D_k:C^k\to C^{k+1}\), and let \(M_k\) be a positive-definite inner-product matrix on \(C^k\). Then
\[
D_k^*=M_k^{-1}D_k^TM_{k+1},
\]
and
\[
\Delta_k=D_{k-1}D_{k-1}^*+D_k^*D_k.
\]
The mass matrices and orientation conventions are part of the definition. Replacing them silently by identity matrices changes the operator unless the chosen cochain basis is orthonormal.

The harmonic space satisfies
\[
\ker\Delta_k\cong H^k
\]
for a finite complex with positive-definite cochain inner products.

**Status:** standard finite-dimensional Hodge theory; the repository contains weighted Q6 Hodge/FEEC constructions. Each claimed spectrum must identify its precise complex and mass matrices.

### 6. Is discrete Hodge theory already combinatorial Hodge theory in the Lefschetz sense?

No. The cellular Hodge decomposition is an orthogonal decomposition of cochains into exact, coexact and harmonic components. Combinatorial Hodge theory in the Lefschetz/Hodge–Riemann sense requires additional algebraic structure: a graded algebra or module, a degree operator, a candidate Lefschetz element, and bilinear forms with prescribed signatures.

A positive semidefinite graph or cellular Laplacian does not by itself establish Hard Lefschetz or Hodge–Riemann relations.

**Status:** distinction is definitive; a Lefschetz package for the selected Q6 link objects is open.

### 7. Can Hard Lefschetz and Hodge–Riemann be proved on every Q6 link?

The appropriate test is link-by-link. For a graded object \(A^\bullet(L)\) of dimension parameter \(d\) and a candidate \(\ell\in A^1(L)\), test the maps
\[
\ell^{d-2k}:A^k(L)\longrightarrow A^{d-k}(L)
\]
for isomorphism, and test the required signature of the primitive bilinear form on
\[
P^k(L)=\ker\bigl(\ell^{d-2k+1}:A^k(L)\to A^{d-k+1}(L)\bigr).
\]
One must first define \(A^\bullet(L)\), \(\ell\), the grading, and the relevant orientation/positivity hypotheses. The face poset of a cube is not automatically a matroid lattice or a fan satisfying a known Hodge package.

**Status:** open. This is the most focused mathematical question to put to the combinatorial Hodge expert.

### 8. What would such a theorem contribute to the physics programme?

If a valid Lefschetz/Hodge–Riemann structure exists, it would constrain ranks, dimensions, primitive decompositions and signs of certain bilinear forms. It could provide robust algebraic constraints on allowed sectors and local-to-global assembly.

It would not, by itself, determine physical frequencies, Planck units, a vacuum stress tensor or a gravitational coupling. Those require a dynamical action and a physical inner product.

**Status:** conditional mathematical relevance; no direct physical inference.

---

# III. Curvature, transport and global spectrum

### 9. Which discrete curvatures should be compared?

Keep separate at least four constructions:
1. combinatorial curvature from local cell incidence or Euler data;
2. Forman-type curvature on a weighted cell complex;
3. curvature of a discrete connection, obtained from face holonomy;
4. the curvature/torsion terms in a Bochner–Weitzenböck identity for a specified operator.

For a cellular sheaf, also distinguish the sheaf Laplacian from the curvature of an independently supplied connection.

**Status:** a comparison programme; no universal equality is assumed.

### 10. Can Weitzenböck curvature be identified with PSU torsion?

Not without a common operator, connection, metric and convention. A discrete Weitzenböck identity must be derived for the actual cellular/sheaf Laplacian. The normal-bundle connection, the teleparallel coframe-closure defect and the face holonomy are distinct diagnostics in the current PSU work. They must not be renamed as one another.

**Status:** separate finite diagnostics exist in the repository; a common geometric identity and continuum benchmark remain open.

### 11. How does local geometry affect the global spectrum?

For a positive self-adjoint Laplacian,
\[
\operatorname{Tr}(e^{-t\Delta_k})=\sum_j e^{-t\lambda_j}
\]
is the heat trace. Its small-\(t\) behaviour and its response to local changes encode spectral information about the global complex. For finite Q6, the trace is an exact finite sum; asymptotic geometric interpretations require a refinement family and uniform estimates.

**Status:** exact finite identity; continuum asymptotics are open.

### 12. How do the PSU and Anti-Twin sheets enter a sheaf description?

Use a rank-two sheet fibre or a direct sum of sheetwise coefficient systems:
\[
\mathcal F=\mathcal F_+\oplus\mathcal F_-.
\]
Edge transports act within each sheet; inter-sheet maps encode the relative identification. Face-normal reversal is a separate orientation-reversing transition and must not be hidden inside an SU(2) gauge map.

**Status:** a natural mathematical model; a fully gauge-covariant Spin(1,3)-Pin sheaf construction remains open.

---

# IV. Two-sheet PSU operator and the Q6 mode sectors

### 13. What is the uncoupled and coupled two-sheet operator?

For identical sheet operators \(H_Q\), the uncoupled operator is
\[
H_0=H_Q\oplus H_Q.
\]
A general self-adjoint coupled operator has block form
\[
H=\begin{pmatrix}H_+&C\\C^*&H_-\end{pmatrix}.
\]
The matrix \(C\) must be derived from declared transport and geometric data; it is not fixed by the existence of two sheets alone.

**Status:** exact block algebra; physical interpretation depends on the specified operator.

### 14. When do symmetric and antisymmetric sheet sectors diagonalize?

If the two sheet operators are identical and the coupling is exchange-symmetric, the orthogonal transformation
\[
U=\frac1{\sqrt2}\begin{pmatrix}I&I\\I&-I\end{pmatrix}
\]
diagonalizes the sheet-exchange symmetry. For a stiffness with diagonal blocks \(D+C\) and off-diagonal blocks \(-C\),
\[
U^TKU=\operatorname{diag}(D,D+2C).
\]
If \(H_+\ne H_-\), or the coupling does not respect sheet exchange, this exact splitting does not follow.

**Status:** exact conditional linear algebra.

### 15. What is the geometry-derived coupling in the current implementation?

For each oriented Q6 edge \(e=(i,j)\), take SU(2) transports \(U^+_{i\leftarrow j}\), \(U^-_{i\leftarrow j}\), and an orientation-preserving sitewise spin-frame identification \(S_i\). The relative closed transport is
\[
W_{ij}=U^+_{i\leftarrow j}S_j
       (U^-_{i\leftarrow j})^\dagger S_i^\dagger.
\]
Under independent site gauge transformations on the two sheets, \(W_{ij}\) transforms by conjugation at vertex \(i\). Hence its trace and SU(2) conjugacy angle are gauge invariant.

For the two spatial embeddings \(X_\pm\), define
\[
\ell^\pm_{ij}=|X_\pm(i)-X_\pm(j)|,\qquad
\epsilon_{ij}=\frac{\ell^+_{ij}-\ell^-_{ij}}
{(\ell^+_{ij}+\ell^-_{ij})/2}.
\]
With \(\theta_{ij}\) the relative SU(2) conjugacy angle and a positive effective scale \(\lambda_{\rm ZPE}\), set
\[
w_{ij}=\lambda_{\rm ZPE}(\theta_{ij}^2+\epsilon_{ij}^2),\qquad
C_{\rm geom}=B^T\operatorname{diag}(w)B.
\]
Then
\[
x^TC_{\rm geom}x=\sum_{(ij)}w_{ij}(x_i-x_j)^2\geq0.
\]
This proves symmetry and positive semidefiniteness conditional on valid input links and embeddings.

The scale \(\lambda_{\rm ZPE}\) remains an effective parameter. The present adapter uses a time-gauge SU(2) Ashtekar–Barbero reduction and supplied midpoint samples; it does not solve a QLG connection equation or derive the scale from the PSU action.

**Status:** implemented conditional gauge-covariant construction; physical coefficient and full Lorentzian interface open.

### 16. How are the 1+7+7+49 sectors retained?

Write \(\mathbb R^8=\langle q_0\rangle\oplus V_7\), where \(q_0\) is the normalized constant vector and \(V_7=q_0^\perp\). Then
\[
\mathbb R^{64}=\mathbb R^8\otimes\mathbb R^8
=(1\otimes1)\oplus(V_7\otimes1)\oplus(1\otimes V_7)
\oplus(V_7\otimes V_7),
\]
with dimensions \(1+7+7+49=64\). Construct the four orthogonal projectors from the tensor factors and verify
\[
P_a^2=P_a=P_a^T,\quad P_aP_b=0\ (a\ne b),\quad
\sum_aP_a=I_{64}.
\]
The 49-dimensional sector is a genuine tensor-product subspace; it must not be dropped by replacing the decomposition with a binary label count.

For ZPE sector accounting, transform the square-root stiffness into this orthonormal mode basis before taking diagonal-block traces. Such traces are a bookkeeping decomposition of the total energy, not separately conserved sector energies unless the operator commutes with every sector projector.

**Status:** exact tensor-product decomposition; operator invariance of each sector must be tested for each chosen dynamics.

---

# V. From the operator to zero-point energy

### 17. What dynamical input is required to define frequencies?

Start from a quadratic action
\[
L(q,\dot q)=\frac12\dot q^TM\dot q-\frac12q^TKq,
\qquad M=M^T\succ0,\quad K=K^T.
\]
The normal modes solve
\[
Ku_j=\omega_j^2Mu_j.
\]
Only after specifying \(M\), \(K\), boundary conditions and the physical mode space can eigenvalues be interpreted as squared frequencies.

**Status:** standard oscillator theory; a PSU-derived mass matrix and complete action are not yet established.

### 18. How does the geometry-derived coupling enter the oscillator model?

For 64 modes on each sheet, let \(D=\operatorname{diag}(\omega_A^2)\) and use
\[
K_{\rm geom}=\begin{pmatrix}
D+C_{\rm geom}&-C_{\rm geom}\\
-C_{\rm geom}&D+C_{\rm geom}
\end{pmatrix}.
\]
In the sheet-even/odd basis this is \(D\oplus(D+2C_{\rm geom})\). Consequently the finite-mode vacuum energy is exactly
\[
E_0=\frac{\hbar}{2}
\left[\operatorname{Tr}\sqrt D+
\operatorname{Tr}\sqrt{D+2C_{\rm geom}}\right],
\]
and the coupled-minus-uncoupled shift is
\[
\Delta E_0=\frac{\hbar}{2}
\left[\operatorname{Tr}\sqrt{D+2C_{\rm geom}}-
\operatorname{Tr}\sqrt D\right].
\]
This is a finite-dimensional oscillator result, conditional on the chosen \(D\) and \(C_{\rm geom}\). It is not yet a renormalized gravitational vacuum energy.

**Status:** exact conditional matrix formula and finite numerical implementation.

### 19. What is needed for a continuum limit?

Define a refinement sequence of complexes, embeddings, mass matrices and operators. Specify prolongation/restriction maps and prove or numerically bound:
- convergence of low eigenvalues and eigenspaces;
- consistency of the discrete quadratic forms;
- control of spurious modes and changing nullspaces;
- stability under triangulation choices and diagonal flips;
- convergence of heat traces or suitably subtracted spectral quantities.

A single finite Q6 spectrum cannot establish continuum convergence.

**Status:** open.

### 20. How should zero, gauge and physical modes be treated?

Separate:
1. gauge directions, removed by constraints or gauge fixing;
2. harmonic modes, determined by cohomology and boundary conditions;
3. physical positive-frequency modes;
4. negative eigenvalues of the stiffness, which signal instability rather than oscillator vacuum modes.

A harmonic cochain is not automatically a propagating zero-frequency oscillator. The physical mode space must be obtained after constraints and gauge reduction.

**Status:** necessary framework; full PSU constraint reduction remains open.

### 21. How should the finite sum be related to a physical vacuum energy?

For a finite model, \(E_0=(\hbar/2)\sum_j\omega_j\) is an unambiguous finite oscillator quantity. In a continuum limit, the sum generally diverges and requires a regulator plus a renormalization prescription. Spectral zeta regularization, heat-kernel subtraction or a physically defined Casimir difference are possible only after the operator, domain and asymptotic regime are specified.

Regularization does not by itself determine the physical counterterms or justify identifying the result with a cosmological constant.

**Status:** finite-mode formula exact; renormalized stress-energy open.

### 22. What robustness checks are required?

At minimum compare:
- cubical and triangulated descriptions of the same complex;
- all admissible face-diagonal choices;
- independent gauge transformations on both sheets;
- different common-frame choices and the Pin transition;
- mass normalizations and boundary conditions;
- Q6 refinements and low-spectrum convergence;
- the result under removal of gauge/harmonic modes;
- changes of the effective scale \(\lambda_{\rm ZPE}\).

Report dimensionless ratios and uncertainty bounds before assigning physical units.

**Status:** test programme; not all gates have passed.

---

# VI. Mathematical status and discussion with the combinatorial Hodge expert

### 23. Is Q6 a suitable object for combinatorial Hodge theory?

It is a finite regular cubical complex with a well-defined face poset and a natural family of links. This makes it suitable for asking local combinatorial Hodge questions. It is not yet established that the selected face-poset or link algebra belongs to a class for which a Hard Lefschetz/Hodge–Riemann theorem applies automatically.

The right mathematical question is whether one can define a canonical graded algebra or module on each relevant link, with a compatible Lefschetz element and a local-to-global restriction system.

**Status:** suitable test object; theorem hypotheses unverified.

### 24. What is proved, conditional, and open?

| Layer | Current status |
|---|---|
| Q6 counts and cubical incidence identities | Exact finite-combinatorial construction |
| 2-skeleton and 240-square triangulation | Exact refinement with derived diagonals |
| Q6 1+7+7+49 decomposition | Exact orthogonal tensor-product decomposition |
| Weighted cellular Hodge operators | Defined once mass matrices are specified |
| Hard Lefschetz / Hodge–Riemann on every link | Open |
| PSU two-sheet surface action | Effective ansatz; not a derived fundamental action |
| Normal-bundle and teleparallel diagnostics | Separate discrete constructions |
| SU(2) spinorial 720° representation | Exact representation theory |
| Pin lift of the adapted face-normal reflection | Exact local algebra under the declared frame convention |
| Geometry-derived Q6 coupling \(C_{\rm geom}\) | Conditional gauge-covariant PSD construction |
| Finite 128-mode ZPE and Gaussian entropy | Exact conditional oscillator calculation |
| \(\lambda_{\rm ZPE}\) from PSU dynamics | Open |
| Full Spin(1,3)-Pin interface and throat matching | Open |
| Continuum limit, renormalized vacuum stress and backreaction | Open |
| ER=EPR theorem from this construction | Not established |

### 25. What precise theorem could be pursued?

A realistic target is a **local-to-global Hodge compatibility theorem for a specified Q6 subdivision and coefficient system**.

Candidate structure:
1. specify the regular cubical complex and its barycentric subdivision;
2. compute the link complex \(L(\sigma)\) for every face \(\sigma\);
3. assign a finite-dimensional coefficient space and positive inner product to each cell;
4. define restriction/transport maps satisfying the sheaf functoriality conditions;
5. define local differentials and adjoints on every link;
6. prove that the local Laplacians are positive and that the local harmonic data assemble compatibly;
7. only if a graded algebra and Lefschetz element are available, prove Hard Lefschetz and Hodge–Riemann relations separately.

The theorem should not claim a Lefschetz package merely from positivity of the Laplacian. The main open point is the construction of the graded algebra and its Lefschetz element, not the numerical diagonalization of a finite matrix.

### 26. What is the minimum required before claiming a physical PSU ZPE?

The minimum chain is:
1. a specified PSU two-sheet geometry and frame/Pin transition;
2. a gauge-covariant dynamical action, including the kinetic/mass form;
3. a derived, not fitted, inter-sheet coupling and its physical units;
4. a constrained physical mode space and a certified positive spectrum;
5. a controlled refinement/continuum limit;
6. a renormalization prescription for the vacuum stress tensor;
7. a derivation of how that stress sources the gravitational equations.

Until these steps are complete, the accurate claim is **finite geometry-dependent ZPE in an effective two-sheet oscillator model**, not a derivation of gravitational vacuum energy.

---

## Focused questions for the meeting

1. For the barycentric subdivision of a cubical complex, which link objects and graded algebras are the natural domain of combinatorial Hodge theory?
2. Which hypotheses would allow Hard Lefschetz and Hodge–Riemann relations to hold on every link, including boundary links?
3. Is there a canonical Lefschetz element for the face poset of a cube, or must one pass to a fan, matroidal, or other auxiliary structure?
4. Can local Hodge data on links be assembled into a global cellular-sheaf Hodge package, and what compatibility theorem is available?
5. What is the smallest nontrivial Q6 link on which we should test the full algebraic package first?
6. Which part of the proposed programme is mathematically well-posed, and which assumption should be removed before proceeding?

**Proposed stance:** ask for a mathematical diagnosis of the Q6 links and the existence (or obstruction) of a Lefschetz structure. Do not ask the mathematician to endorse the physical PSU or ZPE interpretation.
