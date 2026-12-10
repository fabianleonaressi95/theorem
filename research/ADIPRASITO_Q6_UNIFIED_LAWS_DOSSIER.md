# Adiprasito–Q6: unified dossier of laws, theorems, and proof obligations

**Prepared:** 2026-12-10  
**Purpose:** research dossier for scientific discussion with Karim Adiprasito.  
**Repository:** [fabianleonaressi95/theorem](https://github.com/fabianleonaressi95/theorem)  
**Primary reference:** K. Adiprasito, *Combinatorial Lefschetz Theorems Beyond Positivity*, arXiv:1812.10454.

> **Scientific boundary.** This dossier collects (i) the exact statement and hypotheses of Adiprasito's theorem relevant to our programme, (ii) the Q6 constructions and certificates developed to test those hypotheses, and (iii) additional mathematical laws discovered in the RGS–Q6–PSU programme. These classes are related but are not interchangeable. A result in a neighbouring algebra, a finite cell complex, a numerical model, or a physical ansatz is not thereby a proof of Adiprasito's Theorem 9.2.

## 0. Status convention and evidence policy

Every statement is assigned one of the following mathematical statuses:

- **PROVED** — a proof with explicit hypotheses and scope is recorded.
- **EXACT_CERTIFICATE** — an exact finite computation or certificate verifies the stated finite claim. It does not automatically prove a universal theorem.
- **NUMERIC** — floating-point or numerical evidence only.
- **CONDITIONAL** — proved under hypotheses that are explicitly listed but not all discharged in the intended application.
- **OPEN** — not established.
- **REJECTED / SUPERSEDED** — an earlier formulation was falsified, corrected, or replaced.

CI status is a separate axis. A passing workflow verifies only the checks actually run; it does not upgrade a numerical result to a theorem. An exact certificate for one carrier, triangulation, order, or Artinian reduction cannot be transferred to another without a proved map preserving the relevant structures.

No coefficients, dimensions, ranks, or physical interpretations are to be inferred from analogy. Where an older value was corrected, the corrected value is stated and the withdrawn value is identified.

## 1. Adiprasito's Theorem 9.2: the target statement

Let \(M\) be a triangulated rational homology \((d-1)\)-manifold. Let \(\mathcal A^*(M)\) be the relevant Artinian reduction of its face ring, and let \(\mathcal B^*(M)\) denote the quotient by the interior socle. Theorem 9.2 asserts generic Lefschetz isomorphisms
\[
\ell^{\,d-2k}:\mathcal B^k(M)\longrightarrow
\mathcal B^{d-k}(M),\qquad k\le d/2,
\]
for the stated open-dense choices of admissible Artinian/socle reduction and degree-one element \(\ell\). The theorem also contains a biased Poincaré non-degeneracy assertion for squarefree monomial ideals in its specified combinatorial and degree range.

These are two distinct algebraic obligations:

1. generic Lefschetz isomorphisms on the socle-reduced algebra;
2. biased Poincaré non-degeneracy on the prescribed squarefree monomial ideals.

A nonzero Lefschetz determinant for one reduction does not prove the squarefree-ideal clause, nor does it by itself prove the open-dense statement over all admissible reductions.

### 1.1 Railway, tabula, métro: exact terminology

The **railway** is the ordered geometric package \((U,\Delta,\prec)\): an ambient orientable simplicial rational \((d-1)\)-manifold \(U\), an induced \((k-1)\)-dimensional tabula \(\Delta\subset U^\circ\), and a linear order on the vertices of \(\Delta\).

The **métro** is the ambient manifold \(U\) satisfying the geometric regular-neighbourhood conditions. The tabula is not the railway, and the vertex order alone is not a railway.

For each initial segment \(W\), the railway conditions require, in one common triangulation:

1. the prescribed union of vertex stars to be a regular neighbourhood and to satisfy the required strong deformation-retraction identities;
2. the trace on \(\partial U\) to be a regular neighbourhood in the boundary;
3. the terminal-vertex link piece and its complement to have the prescribed regular-neighbourhood and homotopy types;
4. for the full railway, the degree-\(k\) envelope identity \(\mathcal A^k(U)=\mathcal A^k(\Delta)\).

In §9.3, the manifold version replaces the octavian acyclicity clauses by the ambient homology-injection clauses
\[
(5')\quad H_i(N_{W'}U;\mathbb Q)\to H_i(M;\mathbb Q),
\qquad
(6')\quad H_i(C_{W'};\mathbb Q)\to H_i(M;\mathbb Q),
\]
injective for \(i\le k-2\). The explicit §9.3 definition of a manifold métro lists Conditions (1)–(3), (5′), and (6′). It does not add Condition (4) to that métro list. The envelope identity remains a separate railway obligation and must be recorded separately when required by the algebraic transfer.

Canonical note: [Q6_RAILWAY_METRO_EXACT_DISTINCTION_2026-12-10.md](Q6_RAILWAY_METRO_EXACT_DISTINCTION_2026-12-10.md).

## 2. Two distinct Q6 applications of Theorem 9.2

The programme has two legitimate but non-interchangeable carriers. Their dimensions, railway degrees, and homology gates differ.

### 2.1 Track A — the genus-129 three-manifold

Let \(H\) be the PL handlebody built from the Q6 graph and let
\[
M_3=D(H)\cong\#^{129}(S^1\times S^2).
\]
The induced core is the exact 3-subdivision of Q6, with 448 vertices, 576 edges, no triangles, and cycle rank 129. Here
\[
d=4,\qquad \dim\Delta=1,\qquad k=2.
\]
The nontrivial Lefschetz maps are
\[
\ell^4:\mathcal B^0(M_3)\to\mathcal B^4(M_3),
\qquad
\ell^2:\mathcal B^1(M_3)\to\mathcal B^3(M_3).
\]
The manifold-métro injections (5′)–(6′) stop at \(k-2=0\): this is an \(H_0\)-only gate.

**What is certified.** The cubical vertex-ball / product-handle model has 64 vertex 3-balls and 192 1-handles, with incidence graph Q6. For all 63 proper nonempty Gray prefixes and their complements, the induced graph pieces are connected. The two inclusion maps are represented in component bases by \([1]:\mathbb Q\to\mathbb Q\), hence are injective. This is an **EXACT_CERTIFICATE** for the \(H_0\) gate of that cubical block/handle model.

**What is not certified.** This is not the full star-adapted triangulated métro. Conditions (1)–(3), common-triangulation star-union identities, boundary and hereditary link compatibility, the face-ring Artinian/socle algebra, the Lefschetz maps, and the biased Poincaré pairings remain **OPEN**.

Sources:
- [Q6_PL_HANDLEBODY_DOUBLE_THEOREM.md](../docs/Q6_PL_HANDLEBODY_DOUBLE_THEOREM.md)
- [Q6_THEOREM_9_2_BRIDGE.md](../docs/Q6_THEOREM_9_2_BRIDGE.md)
- [Q6_M3_METRO_H0_INCLUSION_CERTIFICATE_2026-12-10.md](Q6_M3_METRO_H0_INCLUSION_CERTIFICATE_2026-12-10.md)

### 2.2 Track B — the six-sphere and the cubical 2-skeleton

Let \(C=[0,1]^6\), let \(M_6=D(C)\cong S^6\) be its full-boundary PL double, and let
\[
\Delta=C^{(2)}\subset M_6.
\]
The tabula has
\[
(f_0,f_1,f_2)=(64,192,240),\qquad \dim\Delta=2.
\]
For a closed 6-manifold, \(d=7\), and the railway degree is \(k=3\). The four required Lefschetz maps are
\[
\ell^7:\mathcal B^0\to\mathcal B^7,\quad
\ell^5:\mathcal B^1\to\mathcal B^6,\quad
\ell^3:\mathcal B^2\to\mathcal B^5,\quad
\ell:\mathcal B^3\to\mathcal B^4.
\]
The homology injections (5′)–(6′) must hold through degree \(k-2=1\). Since \(H_1(S^6;\mathbb Q)=0\), every required neighbourhood and complementary piece must itself have \(H_1=0\). Connectivity alone is insufficient.

**Exact core fact.** The cubical 2-skeleton has \(H_1(\Delta;\mathbb Q)=0\). Equivalently, the 240 square boundaries span the cycle space of the Q6 graph, whose cycle rank is \(192-64+1=129\), and \(\operatorname{rank}\partial_2=129\). This verifies a fact about the core, not the homology of every railway neighbourhood or complement.

**Local métro evidence.**
- The codimension-two link-interval audit covers 222,720 ambient codimension-two faces and 303 prefix cuts, i.e. 67,484,160 link/cut states. Every selected portion is empty, the full cycle, or one connected interval. This is a local boundary-regularity gate, not a global PL-manifold theorem.
- The codimension-three link-disk programme records a sphere/disk threshold dichotomy as a reproducible audit; its note explicitly records CI as pending at the time of writing. It must not be labelled CI-verified until the workflow has passed.
- The codimension-four-to-six screen is a structural diagnostic only. It does not recognize PL balls or spheres.
- The cap calculus proves local surface-capping and link criteria under its stated hypotheses, but does not construct one globally compatible codimension-zero métro.

**Status:** the six-sphere target and its exact railway degree are correctly identified; the global métro and the complete Theorem 9.2 application remain **OPEN**.

Sources:
- [Q6_THEOREM_9_2_TARGET_AND_RAILWAY_DEGREE_AUDIT_2026-12-09.md](Q6_THEOREM_9_2_TARGET_AND_RAILWAY_DEGREE_AUDIT_2026-12-09.md)
- [Q6_METRO_CODIM2_AND_CAP_HOMOLOGY_2026-12-09.md](Q6_METRO_CODIM2_AND_CAP_HOMOLOGY_2026-12-09.md)
- [Q6_METRO_CODIM3_LINK_DISKS_2026-12-09.md](Q6_METRO_CODIM3_LINK_DISKS_2026-12-09.md)
- [Q6_METRO_CODIM4_6_LINK_SCREEN_2026-12-09.md](Q6_METRO_CODIM4_6_LINK_SCREEN_2026-12-09.md)
- [Q6_PL_CAP_CALCULUS_AND_RAILWAY_REPAIR.md](../docs/Q6_PL_CAP_CALCULUS_AND_RAILWAY_REPAIR.md)

## 3. Q6 combinatorial and cellular laws

### 3.1 The carrier and its incidence data

The Q6 carrier used in the cubical Hodge programme is the 2-skeleton of the six-cube, not the flag complex of the graph:
\[
Q_6=(\mathbb Z_2)^6,\qquad
(f_0,f_1,f_2)=(64,192,240).
\]
The full cubical 6-cube has
\[
(f_0,\ldots,f_6)=(64,192,240,160,60,12,1)
\]
and is contractible. Its 2-skeleton has Betti numbers
\[
(b_0,b_1,b_2)=(1,0,111).
\]
The missing 3-cells are exactly why 111 independent 2-dimensional homology classes remain in the 2-skeleton. The cubical boundary is a separate complex homotopy equivalent to \(S^5\).

The exact cubical boundary operators satisfy \(\partial_{j-1}\partial_j=0\). The recorded ranks are
\[
\operatorname{rank}\partial_1=63,\quad
\operatorname{rank}\partial_2=129,\quad
\operatorname{rank}\partial_3=111,\quad
\operatorname{rank}\partial_4=49,\quad
\operatorname{rank}\partial_5=11,\quad
\operatorname{rank}\partial_6=1.
\]
The full cube has trivial reduced homology, as required.

The Q6 reference decomposition
\[
\boxed{64=1+7+7+49}
\]
is retained throughout this programme. It is not replaced by a 3+3 split of the low edge eigenspaces. The separate Hamming grading is
\[
64=1+6+15+20+15+6+1.
\]

Source: [T197 — Q6 cubical complex and Hodge theory](../theorems/T197-q6-cubical-complex-hodge.md).

### 3.2 Hamming-sector spectral law (T173)

For the bare Q6 two-skeleton FEEC pencil at refinement \(n=1\), the vertex space decomposes into Walsh/Hamming sectors
\[
V_k=\operatorname{span}\{\chi_T:|T|=k\},\qquad
\dim V_k=\binom 6k.
\]
The recorded generalized mass and stiffness scalars are
\[
m_0(k)=\frac{2(8-k)^2+7}{36},\qquad
l_0(k)=\frac{k(17-2k)}3,\qquad
\mu_k=\frac{l_0(k)}{m_0(k)}.
\]
In particular, \(\mu_1=12/7\) and \(\mu_2=24/13\). Scalarity of the mass and stiffness on each Hamming sector and the vertex–edge antipodal intertwining are certified in exact rational arithmetic under the stated refinement hypotheses. The parity assignment on full edge eigenspaces is only numerically verified at \(n=1\).

**Correction preserved:** the former interpretation as two independent 3-dimensional edge triplets is superseded. The low edge eigenspaces have dimensions 6 and 15; a 3+3 split was a truncated-eigensolver basis artifact. Material phonon interpretation, a continuum limit, and chirality remain **OPEN**.

Source: [T173](../theorems/T173-q6-vertex-sector-spectral-theorem.md).

### 3.3 Antipodal and discrete gauge laws

The vertex antipode \(P_v\) and signed edge antipode \(A_1=-P\) satisfy the exact intertwining
\[
d_0P_v=A_1d_0.
\]
The central \(SU(2)\) gauge element \(g(x)=(-1)^{|x|}I\) induces a \(\mathbb Z_2\) link sign and leaves plaquette holonomy and Wilson action invariant. The central \(\mathbb Z_2\) is a gauge redundancy at this level, not a demonstrated physical superselection sector. A non-central grading requires additional PSU/Anti-Twin structure or explicit boundary conditions.

The cubical chain ranks \(63\) and \(129\), \(\chi=112\), and \(b_1=0\) are exact in the recorded T175 audit. Area law, mass gap, loop spectra, and a refinement family remain **OPEN**.

Sources: [T174](../theorems/T174-q6-antipodal-equivariance-gauge-covariance.md), [T175](../theorems/T175-q6-wilson-action-antipodal-gauge-sectors.md).

### 3.4 Jitterbug plane partition and Cartan sectors

The 15 coordinate planes split as
\[
15=3+9+3:
\quad ss=\{01,02,12\},\quad sr=\text{nine mixed planes},\quad rr=\{34,35,45\}.
\]
The exact combinatorial product is \(Q_6=Q_3^{\rm sign}\square Q_3^{\rm rep}\), with each factor carrying octahedral automorphism group of order 48. The Jitterbug kinematic interpretation is still conjectural.

For the recorded relative-curvature experiment, the energy shares are 71.4% intra-shell, 25.2% mixed, and 3.4% inter-shell. These are **NUMERIC**, not exact universal coefficients. A separate discrete \(SO(3)\) Cartan audit reports curvature concentrated in the intra-shell sector and torsion concentrated in the mixed sector; its joint sector classification is numerical. The two polar caps have a reported exact \(2\pi/3\) intra-shell holonomy in that specific finite construction. None of these observations alone establishes a continuum Cartan field equation or a physical black-hole/Anti-Twin interpretation.

Sources: [T188](../theorems/T188-q6-jitterbug-bridge-angular-radial.md), [T190](../theorems/T190-q6-discrete-cartan-rt.md).

## 4. Matroid Chow theory and the permutohedral AHK ring

### 4.1 The Q6 Hodge-12 matroid and braid fan

For the Q6 edge-coordinate construction, the rank-six matroid is
\[
M=U_{1,32}^{\oplus6}.
\]
After quotienting its six-dimensional parallel-class lineality, its simplification is \(U_{6,6}\), whose Bergman fan is the rank-five type-\(A_5\) braid fan. Its rays are indexed by nonempty proper subsets \(S\subsetneq[6]\), and cones are chains of subsets.

The associated matroid/toric Chow presentation is
\[
A^*(B_6)=
\mathbb Z[x_S:\varnothing\ne S\subsetneq[6]]
\Big/
\left(
x_Sx_T\ \text{for incomparable }S,T,\ 
\sum_{S\ni i}x_S-\sum_{S\ni j}x_S
\right).
\]
Its top degree is 5 and its Hilbert vector is
\[
(1,57,302,302,57,1).
\]
The Adiprasito–Huh–Katz matroid Hard Lefschetz and Hodge–Riemann theorems apply to this Boolean-matroid Chow ring. This is a theorem-level application to that ring.

### 4.2 Exact top-degree functional and the fixed ample class

The degree-five functional is reduced by an exact integer recursion on chain-supported monomials. The \(S_6\)-invariant orbit-sum basis has 126 coordinates and spans 19,502 degree-five monomials.

The standard permutohedral support-function class is
\[
D_{\Pi_6}=
\sum_{\varnothing\ne S\subsetneq[6]}
\frac{|S|(6-|S|)}2\,x_S.
\]
The exact top self-intersection recorded in the current open PR is
\[
\boxed{\deg(D_{\Pi_6}^5)=155\,520=5!\,6^4.}
\]
This is an **EXACT_CERTIFICATE** for the top-degree functional and selected ample class. The theorem-level Hard Lefschetz isomorphisms follow from AHK for the Boolean-matroid Chow ring:
\[
D_{\Pi_6}^5:A^0\overset{\sim}{\to}A^5,\quad
D_{\Pi_6}^3:A^1\overset{\sim}{\to}A^4,\quad
D_{\Pi_6}:A^2\overset{\sim}{\to}A^3.
\]
The explicit lower multiplication matrices and their determinant certificates have not been computed in the current audit. This does not invalidate the AHK theorem application; it limits the repository's explicit verification of this particular class.

**Separate open target:** the Artinian reduction of the 538-vertex simplicial \(S^6\) has socle degree 7 and Hilbert vector
\[
(1,531,6081,16427,16427,6081,531,1).
\]
Its four candidate Lefschetz maps and a canonical degree-one class remain **OPEN**. The AHK theorem for \(A^*(B_6)\) cannot be transferred to this distinct ring without a product-compatible map and proof that the relevant hypotheses and ample class are preserved.

Source: [Q6 AHK Hard Lefschetz scope, PR #1304](https://github.com/fabianleonaressi95/theorem/pull/1304); [exact degree-five Chow vector](../theorems/Q6_AHK_DEGREE5_EXACT_CHOW_VECTOR.md).

## 5. Adiprasito's torus C4 test: an exact generic Lefschetz witness

For the closed 2-dimensional toroidal C4 triangulation, the relevant map is
\[
\mathcal B^1(M)\xrightarrow{\cdot\ell}\mathcal B^2(M).
\]
The degree-three multiplication pairing has dimensions 9 and 15 before quotienting by the degree-two interior socle; its exact rank is 9, and the reduced target has dimension 9. For the rational class
\[
\ell=(1,1,1,1,1,1,1,1,1)
\]
in the recorded free degree-one basis, the exact determinant is
\[
\boxed{\det Q_\ell=-\frac{92}{8775}\ne0.}
\]
Thus the generic \(k=1\) Lefschetz map is certified for this specific toroidal surface and this Artinian reduction; nonvanishing gives a nonempty Zariski-open dense set of \(\ell\) for that reduction.

**Scope:** this is a 2-manifold example with \(d=3\). It is not the genus-129 3-manifold and not the six-sphere target. It does not prove genericity over all admissible Artinian reductions.

Source: [ADIPRASITO_C4_GENERIC_LEFSCHETZ.md](../docs/ADIPRASITO_C4_GENERIC_LEFSCHETZ.md).

## 6. Giesler, Kodaira–Spencer, and the permutohedral hypersurface

This bridge uses three distinct algebraic objects: the AHK Chow ring of the ambient permutohedral toric variety, the cohomology of a smooth ample hypersurface in that variety, and Giesler's interior-Jacobian modules. They must not be identified by notation or by matching dimensions alone.

### 6.1 Exact polytope and Jacobian dimensions

For the standard five-dimensional permutohedron \(\Pi_6\), the exact lattice counts are
\[
|\Pi_6\cap M|=2932,\qquad
|\operatorname{Int}(\Pi_6)\cap M|=560,\qquad
f_4(\Pi_6)=62.
\]
Over the universal coefficient field \(K=\mathbb Q(A_x:x\in\Pi_6\cap M)\), the recorded exact dimensions are
\[
\dim R_f^1=2926,\quad \dim R_{\mathrm{Int},f}^1=560,
\]
\[
\dim R_f^2=45106,\quad \dim R_{\mathrm{Int},f}^2=23289,
\]
\[
\dim R_{\mathrm{Int},f}^3=67984,\quad
\operatorname{rank}_K U_{f,3}=170308.
\]
These are universal-field exact dimensions. The earlier degree-two interior value 5199 is withdrawn; the corrected value is 23289.

### 6.2 AHK restriction to a smooth ample fourfold

For the universal generic nondegenerate Laurent polynomial, its toric closure \(Y_A\) is a smooth ample fourfold in the smooth permutohedral toric fivefold \(X\). The exact restriction ranks are
\[
\operatorname{rank}(H^{2k}(X)\to H^{2k}(Y_A))
=(1,57,302,57,1,0),
\]
and the ambient image has Hilbert vector
\[
\boxed{\operatorname{Hilb}(Q_Y)=(1,57,302,57,1).}
\]
The ambient restriction theorem and the induced Poincaré-duality/Lefschetz structure on this image are **PROVED** for the universal generic smooth ample model. The primitive middle cohomology is separately identified with the weight-four interior-Jacobian Hodge components in the corresponding theorem card.

This compact smooth ample model is not silently identified with Giesler's distinct minimal-model compactification.

### 6.3 Kodaira–Spencer and infinitesimal Torelli

The polytope hypotheses recorded for \(\Pi_6\) include fine-support and canonical-closure conditions, six affinely spanning interior lattice points, and the absence of Demazure roots in the Giesler minimal-model fan. For a nondegenerate Laurent polynomial \(f\), the recorded kernel formula is
\[
\ker\kappa_{P,f}=\operatorname{Lie}(T)\cdot f,
\qquad \dim\ker\kappa_{P,f}=5.
\]
This is a kernel statement, not a calculation of the full Kodaira–Spencer image or cokernel. The application of the infinitesimal-Torelli theorem is conditional on choosing a nondegenerate polynomial in the stated locus.

### 6.4 Exact obstruction to a naive comparison

The 62 affine facet-slack generators in the proposed naive degree-one map lie in the six-dimensional logarithmic-Jacobian span. The identity is exact over the universal coefficient ring. This is an **EXACT_CERTIFICATE** that this particular proposed map collapses; it is not a no-go theorem for every possible AHK–Giesler comparison.

Sources:
- [Q6_AHK_GIESLER_AMBIENT_COHOMOLOGY_BRIDGE.md](../theorems/Q6_AHK_GIESLER_AMBIENT_COHOMOLOGY_BRIDGE.md)
- [Q6_AHK_GIESLER_PRIMITIVE_HODGE_ISOMORPHISM.md](../theorems/Q6_AHK_GIESLER_PRIMITIVE_HODGE_ISOMORPHISM.md)
- [Q6_PERMUTOHEDRAL_BATYREV_INTERIOR_JACOBIAN_DIMENSIONS.md](../theorems/Q6_PERMUTOHEDRAL_BATYREV_INTERIOR_JACOBIAN_DIMENSIONS.md)
- [Q6_PERMUTOHEDRAL_KODAIRA_SPENCER_TORELLI_THEOREM.md](../theorems/Q6_PERMUTOHEDRAL_KODAIRA_SPENCER_TORELLI_THEOREM.md)
- [Q6_GIESLER_AHK_DEGREE1_OBSTRUCTION.md](../theorems/Q6_GIESLER_AHK_DEGREE1_OBSTRUCTION.md)

## 7. Additional mathematical laws discovered in the RGS–Q6 programme

The following laws are original results or formalized discoveries in our programme. They are included because they are part of the mathematical body of work to be communicated, but they are **not presented as consequences of Adiprasito's Theorem 9.2** unless an explicit bridge is proved.

### 7.1 Covariance-mediated barycentric response (T171) — PROVED

For landmarks \(v_i\in\mathbb R^d\), positive weights \(a_i\), and scalar potentials \(\phi_i\), define
\[
p_i(\tau)=\frac{a_i e^{\tau\phi_i}}{\sum_j a_j e^{\tau\phi_j}},
\qquad c(\tau)=\sum_i p_i(\tau)v_i.
\]
Then
\[
\boxed{\frac{dc}{d\tau}=\operatorname{Cov}_{p(\tau)}(v,\phi).}
\]
If \(\phi_i=g^Tv_i+\phi_0\), then
\[
\boxed{\frac{dc}{d\tau}=\Sigma(\tau)g,}
\]
where \(\Sigma\) is the weighted covariance matrix of the landmarks. Equivalently, the log-partition function has gradient equal to the barycentre and Hessian equal to the covariance. This is a general finite-dimensional theorem; its use in a Jitterbug continuation or physical constitutive law is a separate application.

Source: [T171](../theorems/T171-covariance-mediated-barycentric-response-law.md).

### 7.2 Discrete gradients, barycentres, moments, and resistance (T130) — PROVED under rank/positivity hypotheses

For projected Q6 shape coordinates \(x_v\in\mathbb R^2\), the weighted least-squares gradient is
\[
G_v=\sum_{w\sim v}\omega_{vw}(x_w-x_v)(x_w-x_v)^T,\quad
b_v=\sum_{w\sim v}\omega_{vw}(x_w-x_v)(f_w-f_v),
\]
\[
\nabla_{Q6}f(v)=G_v^{-1}b_v,
\]
when \(G_v\) is positive definite. Affine fields are recovered exactly when the local star spans the shape tangent plane.

For weighted traction points, the moment-origin law is
\[
M_c=M_o-(x_c-o)\times F_h.
\]
For the declared local-drag model,
\[
R_h=\sum_i w_iJ_i^TD_iJ_i,\qquad
\dot q^TR_h\dot q\ge0
\]
when each \(D_i\) is positive definite. This proves positive dissipation for that local model, not for a general nonlocal Stokes/BEM operator. Hydrodynamic calibration and continuum convergence remain **OPEN**.

Source: [T130](../theorems/T130-q6-discrete-gradients-barycentres-resistance.md).

### 7.3 FEEC anisotropic triplet transport and Hodge-energy excess — PROVED as a finite-dimensional theorem

Let \(d_c^0,d_c^1\) and \(d_f^0,d_f^1\) be coarse and fine cochain differentials, with positive-definite mass matrices. Assume commuting cochain maps
\[
d_f^0I_0=I_1d_c^0,\qquad d_f^1I_1=I_2d_c^1
\]
and mass isometries
\[
I_k^TM_{k,f}I_k=M_{k,c},\qquad k=0,1,2.
\]
With mass codifferentials \(\delta_\bullet\), define
\[
R=\delta_fI_1-I_0\delta_c.
\]
Then the projected codifferential identity and orthogonality are
\[
I_0^*\delta_fI_1=\delta_c,\qquad
I_0^TM_{0,f}R=0,
\]
and the exact degree-one Hodge-energy law is
\[
\boxed{\mathcal E_{1,f}(I_1x)=\mathcal E_{1,c}(x)+\|Rx\|_{M_{0,f}}^2.}
\]
The energy excess is positive semidefinite. Equality holds for a vector exactly when \(Rx=0\).

For two full-rank three-dimensional sectors \(Y_A,Y_B\), the metric Gram blocks must be measured, not assumed orthogonal. After metric whitening, define the traceless anisotropy tensor \(D_s\). Anisotropy is equivalent to \(D_s\ne0\); the cross-energy block measures coupling between the two sectors. The stability estimate
\[
\|\operatorname{dev}(H_s+E_s)\|_F
\ge
\|\operatorname{dev}(H_s)\|_F-\|\operatorname{dev}(E_s)\|_F
\]
gives a sufficient condition for anisotropy to persist under a positive energy excess. Positivity alone does not guarantee persistence.

**Application boundary:** the theorem is exact under the full cochain-commuting and mass-isometry hypotheses. It does not prove that archived RGS sectors are Hodge eigenspaces, symmetry irreducibles, or continuum modes. Their archive dimensions, hashes, ordering, cross-Gram blocks, and anisotropy values must be reported from the actual archive audit.

Sources:
- [THEOREM_RGS_ANISOTROPIC_FEEC_TRANSPORT.md](THEOREM_RGS_ANISOTROPIC_FEEC_TRANSPORT.md)
- [RGS_Q6_ANISOTROPIC_TRIPLETS_FEEC_FORMALISM.md](RGS_Q6_ANISOTROPIC_TRIPLETS_FEEC_FORMALISM.md)
- [RGS_Q6_ANISOTROPIC_TRIPLETS_ACTUAL_ARCHIVE_AUDIT_2026-12-04.md](RGS_Q6_ANISOTROPIC_TRIPLETS_ACTUAL_ARCHIVE_AUDIT_2026-12-04.md)

### 7.4 Torus quotient and classical Hard Lefschetz (T212) — VERIFIED

The cubical quotient \(T^6=I^6/(\text{opposite-face identifications})\) has cellular Betti vector
\[
(1,6,15,20,15,6,1),\qquad H^*(T^6;\mathbb Q)\cong\Lambda^*\mathbb Q^6.
\]
For
\[
\omega=a_1a_2+a_3a_4+a_5a_6,
\]
the classical maps \(L^{3-k}:H^k(T^6)\to H^{6-k}(T^6)\) are isomorphisms for \(k=0,1,2,3\). This is the ordinary Kähler/Hard-Lefschetz theorem on the torus quotient. It is not the face-ring theorem for the cubical ball or the six-sphere railway carrier.

Source: [T212](../theorems/T212-torus-lefschetz.md).

### 7.5 PSU/Anti-Twin normal-bundle and discrete Weitzenböck bridge — exact lattice identities, conditional geometry

For null normals \(\ell,n\) to a spacelike two-surface, normalized by \(\ell^2=n^2=0\) and \(\ell\cdot n=-1\), the normal-bundle connection is
\[
\varpi_A=-n_\mu\nabla_A\ell^\mu.
\]
Under a local boost \(\ell\mapsto e^\eta\ell\), \(n\mapsto e^{-\eta}n\), it transforms as \(\varpi_A\mapsto\varpi_A+D_A\eta\); its curvature is boost-gauge invariant.

For discrete Lorentz transports \(\Lambda_{ij}\), the edge quantity
\[
\varpi_{ij}=\frac12\log\frac{a_{ij}}{b_{ij}}
\]
obeys the exact lattice gauge law
\[
\varpi_{ij}\mapsto\varpi_{ij}+\eta_j-\eta_i.
\]
Thus oriented cycle sums are gauge invariant. Separately, Lorentz holonomy measures curvature and transported coframe closure defect measures torsion. A flat Lorentz connection may have nonzero coframe closure defect.

The normal-bundle connection and teleparallel torsion are not identified by definition. A common tetrad/spin connection, continuum matching, Kerr benchmark, and PSU throat equations remain **OPEN**. No Einstein equation, spontaneous rotation, Sakharov term, or black-hole entropy law is claimed.

Source: [PSU_NORMAL_BUNDLE_WEITZENBOCK_BRIDGE_2026-12-08.md](PSU_NORMAL_BUNDLE_WEITZENBOCK_BRIDGE_2026-12-08.md).

### 7.6 Two-sheet cellular throat and integral transfer (T238–T239) — EXACT_CERTIFICATE

The genus-11 orientation double cover of the Johnson surface has
\[
(f_0,f_1,f_2)=(40,180,120),\qquad
H_*(\widetilde\Sigma_J;\mathbb Z)
=(\mathbb Z,\mathbb Z^{22},\mathbb Z).
\]
The product collar \(K_{11}=\widetilde\Sigma_J\times[-1,1]\times I_t\) has an explicit integral chain contraction onto the shared interface at \(l=0\). The identity
\[
\partial H+H\partial=\operatorname{id}-ip
\]
is checked on every product cell. The two-sheet transfer sends a base cell to the sum of its two lifts and commutes with the integral boundary in the audited degrees.

These are exact finite cellular results. They do not establish a Lorentzian metric, a gravitational field equation, or physical traversability.

Sources: [T238](../theorems/T238-genus11-psu-throat-collar.md), [T239](../theorems/T239-johnson-surface-transfer-to-genus11-interface.md).

## 8. Obstructions and negative results that must remain visible

A rigorous dossier must retain failed candidates, not only positive results.

1. **The Q6 2-skeleton is not itself a Lefschetz manifold.** It is a 2-dimensional cubical complex with \(b_2=111\), not a closed simplicial manifold. It cannot be substituted for the ambient \(S^6\) face-ring carrier.
2. **The relative pair \((I^6,Q_6^{(2)})\) has cohomology concentrated in degree 3.** Its positive-power Lefschetz maps are vacuous; this is not a nontrivial Lefschetz module.
3. **The naive cubical intersection pairing on \(\ker\partial_3\) vanishes.** The audited restriction has rank zero on the 49-dimensional kernel. This is an obstruction for that pairing, not a theorem that no alternative pairing exists.
4. **The standard product Kähler class restricts to an exact class on the cubical 2-skeleton.** It cannot supply a nontrivial cup-product Lefschetz operator there.
5. **Whitney compatibility is not Hodge-star compatibility.** The Whitney subspace is \(d\)-compatible but not closed under the discrete Hodge star in the recorded constructions. A circumcentric dual or another carrier is required for a valid star construction.
6. **The old 3+3 low-edge-triplet interpretation is rejected.** The exact Hamming eigenspace dimensions are 6 and 15; archived anisotropic triplets must be treated as supplied subspaces, not presumed invariant eigenspaces.
7. **The naive AHK–Giesler degree-one facet-form map collapses to a six-dimensional logarithmic-Jacobian span.** This rules out that proposed map only, not all comparisons.
8. **The genus-129 H0 certificate does not prove the six-sphere H0+H1 railway gates.** The carriers and homology degrees differ.

Sources: T204, T211, T173, T177, Q6 Giesler obstruction, and the two-target railway audit.

## 9. Proof-obligation matrix for the Adiprasito programme

| Obligation | Track A: genus-129 \(M_3\) | Track B: \(S^6\) |
|---|---|---|
| Freeze one global simplicial ambient triangulation and embedded tabula | Construction exists; common railway realization still to be certified | Required; cubical CW data alone are insufficient |
| Railway Condition (1): star unions and strong deformation retractions | OPEN | OPEN |
| Railway Condition (2): boundary regular neighbourhoods | OPEN | OPEN |
| Railway Condition (3): terminal-link pieces and complements | OPEN | Local link diagnostics only; global compatibility OPEN |
| Manifold-métro homology injections | \(H_0\) exact for cubical block/handle model; star-adapted transfer OPEN | \(H_0\) and \(H_1\) required; full prefix certificates OPEN |
| Railway envelope Condition (4) | OPEN | OPEN |
| Face-ring Artinian/socle quotient on the same triangulation | OPEN | OPEN |
| Generic Lefschetz maps | OPEN | OPEN |
| Biased Poincaré pairings for required squarefree ideals | OPEN | OPEN |

The first practical theorem target is Track A because its railway homology threshold is only \(H_0\). Track B is stronger: its \(H_1\)-vanishing must be proved for every required prefix neighbourhood and complement. Neither target is complete.

## 10. Canonical source index

### Adiprasito / railway / métro
- [Q6_ADIPRASITO_THEOREM_9_2_PROOF_ROADMAP.md](Q6_ADIPRASITO_THEOREM_9_2_PROOF_ROADMAP.md)
- [Q6_ADIPRASITO_9_2_TWO_TARGETS_AND_GATE_MATRIX_2026-12-09.md](Q6_ADIPRASITO_9_2_TWO_TARGETS_AND_GATE_MATRIX_2026-12-09.md)
- [Q6_THEOREM_9_2_TARGET_AND_RAILWAY_DEGREE_AUDIT_2026-12-09.md](Q6_THEOREM_9_2_TARGET_AND_RAILWAY_DEGREE_AUDIT_2026-12-09.md)
- [Q6_RAILWAY_METRO_EXACT_DISTINCTION_2026-12-10.md](Q6_RAILWAY_METRO_EXACT_DISTINCTION_2026-12-10.md)
- [Q6_THEOREM_9_2_BRIDGE.md](../docs/Q6_THEOREM_9_2_BRIDGE.md)
- [Q6_CUBICAL_RAILWAY_NEIGHBOURHOODS.md](../docs/Q6_CUBICAL_RAILWAY_NEIGHBOURHOODS.md)
- [Q6_PL_CAP_CALCULUS_AND_RAILWAY_REPAIR.md](../docs/Q6_PL_CAP_CALCULUS_AND_RAILWAY_REPAIR.md)

### Matroid / Chow / Lefschetz / Giesler
- [Q6_FULL_HODGE12_AHK_PERMUTOHEDRAL_THEOREM.md](../theorems/Q6_FULL_HODGE12_AHK_PERMUTOHEDRAL_THEOREM.md)
- [Q6_AHK_DEGREE5_EXACT_CHOW_VECTOR.md](../theorems/Q6_AHK_DEGREE5_EXACT_CHOW_VECTOR.md)
- [Q6_AHK_GIESLER_AMBIENT_COHOMOLOGY_BRIDGE.md](../theorems/Q6_AHK_GIESLER_AMBIENT_COHOMOLOGY_BRIDGE.md)
- [Q6_AHK_GIESLER_PRIMITIVE_HODGE_ISOMORPHISM.md](../theorems/Q6_AHK_GIESLER_PRIMITIVE_HODGE_ISOMORPHISM.md)
- [Q6_PERMUTOHEDRAL_BATYREV_INTERIOR_JACOBIAN_DIMENSIONS.md](../theorems/Q6_PERMUTOHEDRAL_BATYREV_INTERIOR_JACOBIAN_DIMENSIONS.md)
- [Q6_PERMUTOHEDRAL_KODAIRA_SPENCER_TORELLI_THEOREM.md](../theorems/Q6_PERMUTOHEDRAL_KODAIRA_SPENCER_TORELLI_THEOREM.md)
- [Q6_GIESLER_AHK_DEGREE1_OBSTRUCTION.md](../theorems/Q6_GIESLER_AHK_DEGREE1_OBSTRUCTION.md)
- [ADIPRASITO_C4_GENERIC_LEFSCHETZ.md](../docs/ADIPRASITO_C4_GENERIC_LEFSCHETZ.md)

### Original Q6 / RGS / PSU laws
- [T130 — discrete gradients, barycentres, resistance](../theorems/T130-q6-discrete-gradients-barycentres-resistance.md)
- [T171 — covariance-mediated barycentric response](../theorems/T171-covariance-mediated-barycentric-response-law.md)
- [T173 — Q6 vertex-sector spectral theorem](../theorems/T173-q6-vertex-sector-spectral-theorem.md)
- [T177 — FEEC energy-excess sector isotropy](../theorems/T177-q6-feec-energy-excess-sector-isotropy.md)
- [T188 — Jitterbug/Q6 angular-radial bridge](../theorems/T188-q6-jitterbug-bridge-angular-radial.md)
- [T190 — discrete Cartan curvature and torsion](../theorems/T190-q6-discrete-cartan-rt.md)
- [T197 — Q6 cubical complex and Hodge theory](../theorems/T197-q6-cubical-complex-hodge.md)
- [T212 — torus quotient and Lefschetz](../theorems/T212-torus-lefschetz.md)
- [RGS anisotropic FEEC transport theorem](THEOREM_RGS_ANISOTROPIC_FEEC_TRANSPORT.md)
- [PSU normal-bundle / Weitzenböck bridge](PSU_NORMAL_BUNDLE_WEITZENBOCK_BRIDGE_2026-12-08.md)
- [T238 — genus-11 PSU–Anti-Twin throat collar](../theorems/T238-genus11-psu-throat-collar.md)
- [T239 — integral two-sheet transfer](../theorems/T239-johnson-surface-transfer-to-genus11-interface.md)

## 11. Immediate research programme

1. **Freeze the carrier.** Choose Track A or Track B for each theorem claim; freeze the exact triangulation, embedded tabula, order, coefficients, and chain conventions.
2. **Finish the global métro.** Construct one codimension-zero PL submanifold in the same triangulation and verify Conditions (1)–(3) for every prefix, including all lower-dimensional links and complementary pieces.
3. **Close the homology gates.** For Track A, prove the star-adapted \(H_0\) inclusions. For Track B, prove both \(H_0\) and \(H_1\) inclusions for every required prefix.
4. **Prove the envelope identity separately.** Do not infer Condition (4) from local link certificates or from the definition of a manifold métro.
5. **Build the exact face-ring algebra on that same triangulation.** Compute the Artinian reduction, interior socle, quotient \(\mathcal B^*(M)\), and multiplication tables.
6. **Certify generic Lefschetz maps.** Produce exact nonzero determinants for a fixed admissible reduction and then prove the required open-dense statement at the correct quantifier level.
7. **Prove the biased Poincaré clause.** Treat every required squarefree monomial ideal as its own non-degeneracy obligation.
8. **Connect the original laws only through explicit maps.** In particular, do not identify the Boolean-matroid Chow ring, the ambient simplicial sphere face ring, Giesler's interior Jacobian, and the PSU/FEEC cochain spaces merely because their Hilbert vectors or dimensions resemble one another.

## 12A. The theorem dependency graph

The dossier is accompanied by a separate dependency document that orders the results into proof chains, identifies the exact missing bridges, and distinguishes the two Q6 carriers from the parallel AHK, Giesler, FEEC, barycentric, and PSU branches:

- [ADIPRASITO_Q6_THEOREM_DEPENDENCY_GRAPH.md](ADIPRASITO_Q6_THEOREM_DEPENDENCY_GRAPH.md)

**Important refinement:** T177 has mixed status. The antipodal chain-map and signed-generator identities are certified in the stated setup, while the energy-excess spectral scalarity, polynomial representation, and covariance are numerically verified at refinements n=2,3,4,5; their exact arithmetic certificate remains open and the normalized sector fractions are still drifting. The abstract FEEC energy identity is a separate theorem conditional on commuting cochain maps and mass isometries. These statements must not be conflated.

The T242–T243 covariant-Hodge / Weitzenböck workstream is also a separate open branch. The incomplete rough-Laplacian candidate that omitted incident edge pairs not lying in a common face is rejected; the full vertex-star and face couplings must be derived before any discrete Weitzenböck formula can be claimed.

## 12. Bibliographic anchor

Karim Adiprasito, *Combinatorial Lefschetz Theorems Beyond Positivity*, arXiv:1812.10454. The present dossier follows the distinctions between the manifold theorem (Theorem 9.2), the railway construction (§§7.1 and 9.3), and the algebraic transfer and biased Poincaré statements. All claims about the source theorem should be checked against the paper's exact hypotheses and notation before external circulation.

---

**Editorial rule for future updates:** add a new law here only with (a) a precise statement, (b) hypotheses, (c) a proof or exact certificate reference, (d) a status label, and (e) an explicit statement of what it does not prove. Never promote a numerical observation, a CI pass, or a physical interpretation into a theorem by wording alone.
