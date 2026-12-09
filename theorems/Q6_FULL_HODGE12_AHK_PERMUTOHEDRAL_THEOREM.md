# Q6 full Hodge-12 matroid and the type-A5 permutohedral Chow ring

**Status:** structural theorem and computational certificate verified. Source PR #255 is merged at commit 4d025fdbcdb1a62e0b90e507949442ae7af29d3b; the final head 1acb62727b4eca60f787c1c426bb8c45b5e19e91 passed the complete GitHub Actions test job, including the test suite and lattice holonomy demonstration.

## 1. Q6 cochain operator

Let \(Q_6\) be the six-dimensional cube graph, with 64 vertices and 192 oriented edges. Let
\[
D_0:C^0(Q_6;\mathbb Q)\to C^1(Q_6;\mathbb Q),\qquad
D_1:C^1(Q_6;\mathbb Q)\to C^2(Q_6;\mathbb Q)
\]
be the vertex-edge and edge-square coboundary matrices. The one-cochain Hodge Laplacian is
\[
\Delta_1=D_0D_0^T+D_1^TD_1.
\]
The full Hodge-12 eigenspace is \(E_{12}=\ker(\Delta_1-12I)\). It is essential to use the full Laplacian: \(D_1^TD_1\) alone does not impose the coclosed condition and does not define the same six-dimensional eigenspace.

## 2. Exact six-axis basis

For each coordinate direction \(a\in\{1,\ldots,6\}\), define a 1-cochain \(\omega_a\) as follows. It vanishes on edges not parallel to \(a\). On the edge parallel to \(a\) whose initial vertex is \(x=(x_1,\ldots,x_6)\) with \(x_a=0\), set
\[
\omega_a(e_x)=(-1)^{\sum_{b\ne a}x_b}.
\]
The tensor-product spectrum of the cube gives
\[
\Delta_1\omega_a=12\omega_a.
\]
Their supports are disjoint, so they are linearly independent. Thus the six \(\omega_a\) form a basis of \(E_{12}\) once the exact eigenspace dimension is certified to be six.

Let \(f(x)=(-1)^{x_1+\cdots+x_6}\). With the canonical edge orientation,
\[
D_0f=-2\sum_{a=1}^6\omega_a.
\]
Consequently the exact 1-dimensional part of \(E_{12}\) is the diagonal line \(\mathbb Q\sum_a\omega_a\), and the coexact part is
\[
E_{12}^{\mathrm{coex}}=
\left\{\sum_{a=1}^6c_a\omega_a:\sum_{a=1}^6c_a=0\right\},
\]
of dimension five. In particular \(E_{12}=\mathbb Q\oplus V_5\) as the diagonal plus standard summand of the coordinate-permutation representation. This is a decomposition of the six-dimensional eigenspace; it does not assert that every symmetry of the cube acts as the full symmetric group on the coexact summand.

## 3. The represented matroid

Represent the full eigenspace by its 192 edge-coordinate functionals in the basis \((\omega_1,\ldots,\omega_6)\). Each edge parallel to axis \(a\) evaluates as a nonzero scalar multiple of the \(a\)-th coordinate functional. Therefore the ground set splits into six parallel classes, one for each axis, each of cardinality 32. One representative from each class is a basis.

It follows that the represented matroid is
\[
M_{12}^{\mathrm{full}}\cong U_{1,32}\oplus U_{1,32}\oplus
U_{1,32}\oplus U_{1,32}\oplus U_{1,32}\oplus U_{1,32}.
\]
It is loopless, has rank six and 192 elements, and its simplification is \(U_{6,6}\). Its flats are precisely the unions of the six parallel classes. Hence its lattice of flats is the Boolean lattice \(B_6\), with rank distribution
\[
(1,6,15,20,15,6,1),
\]
and it has 64 flats, of which 62 are nonempty proper flats.

The parallel-class sizes are important for identifying the Q6 representation, but the abstract lattice of flats (and therefore the fine Bergman fan and the AHK Chow ring) depends only on the six-element simplification.

## 4. Bergman fan and permutohedral variety

A maximal cone of the fine Bergman fan is indexed by a maximal chain of nonempty proper flats. Since the flats are the nonempty proper subsets of \([6]\), these chains are exactly the maximal chains in the Boolean lattice. The resulting fan is the type-\(A_5\) braid fan in
\[
N_\mathbb R=\mathbb R^6/\mathbb R(1,\ldots,1).
\]
Equivalently, it is the normal fan of the five-dimensional standard permutohedron. Its toric variety \(X_{\mathrm{Perm}_6}\) is smooth, complete and projective.

## 5. AHK Chow ring presentation

Over \(\mathbb Q\), the matroid Chow ring is
\[
A^\ast(M_{12}^{\mathrm{full}})=
\frac{\mathbb Q[x_S:\varnothing\ne S\subsetneq[6]]}
{(I_{\mathrm{inc}}+J_{\mathrm{lin}})},
\]
where
\[
I_{\mathrm{inc}}=(x_Sx_T:\ S,T\text{ incomparable by inclusion})
\]
and
\[
J_{\mathrm{lin}}=
\left(
\sum_{S\ni i}x_S-\sum_{S\ni j}x_S:\ i,j\in[6]
\right).
\]
This is the standard toric Chow presentation of the type-\(A_5\) permutohedral variety. The Hilbert vector is the Eulerian vector for \(S_6\):
\[
\dim_\mathbb Q A^k=(1,57,302,302,57,1)_k.
\]
In particular the top degree is five, matching the dimension of the permutohedral variety and the rank-six AHK degree \(r-1=5\).

## 6. Hard Lefschetz and Hodge–Riemann

Let \(\ell\in A^1(M_{12}^{\mathrm{full}})\) be the class of any ample torus-invariant divisor associated with the standard permutohedron. Since \(X_{\mathrm{Perm}_6}\) is smooth and projective, the usual toric hard Lefschetz and Hodge–Riemann theorems apply. Explicitly, for \(0\le k\le 2\),
\[
\ell^{5-2k}:A^k\longrightarrow A^{5-k}
\]
is an isomorphism. The primitive subspace is
\[
P^k=\ker\!\left(\ell^{6-2k}:A^k\to A^{6-k}\right),
\]
and the Hodge–Riemann bilinear form
\[
(a,b)\longmapsto (-1)^k\deg(a\,b\,\ell^{5-2k})
\]
is positive definite on \(P^k\) (with the standard real convention).

This establishes the AHK/permutohedral Lefschetz package for the full rank-six Q6 Hodge-12 matroid: the exact representation certificate and its tests are green. It is not a new proof of the general AHK theorem; it is an exact identification of the Q6 matroid with a classical smooth projective toric case.

## 7. The correct D5 observable target and the remaining analytic problem

The notation \(\mathcal H^\ast(D^{IV}_5)\) must not be read as ordinary de Rham cohomology. The bounded symmetric domain \(D^{IV}_5\) is contractible, so its positive-degree de Rham cohomology vanishes. An injective graded realization of the nontrivial AHK Chow ring in that cohomology is impossible.

The correct algebraic target is the algebra of piecewise-polynomial observables on the D5 tangent chart, pulled back from the type-\(A_5\) braid fan. The A5 action on the six parallel classes has permutation character \((6,2,0,1,1)\); removing the diagonal invariant line gives the Q6 coexact character \((5,1,-1,0,0)\). Hence the coexact Q6 module is A5-equivariantly isomorphic to the augmentation subspace
\[
V=\{x\in\mathbb R^6:\sum_i x_i=0\}.
\]
After choosing an orthogonal intertwiner \(U\), the map \(\mu(z)=U(\operatorname{Re}z)\) sends the D5 domain to \(V\). Its image contains a neighborhood of the origin, so restriction of braid-fan piecewise-polynomial functions is injective. Quotienting by pulled-back global linear functions realizes the AHK Chow ring as a graded algebra of D5 piecewise-polynomial observables.

This algebraic realization preserves products and the defining flat relations. It does **not** identify the AHK degree with the analytic Bergman integral. The cutoff Bergman functional on representatives does not automatically descend through the full linear ideal: symmetry annihilates a bare linear observable, but not every product of a linear form with a degree-four piecewise-polynomial observable. A noncanonical signed-measure existence theorem is now established: because the degree-five spline space is finite-dimensional, Hahn–Banach and Riesz representation give a finite signed measure on the braid-fan sphere representing the AHK degree and annihilating the full linear ideal. It can be chosen finitely atomic and A5-invariant, then transported through a local real-linear section of the D5 observable map to a signed measure supported inside the D5 domain. This is an existence result, not a canonical Bergman residue: explicit rational spline basis, unisolvent points and weights, Bergman-selected regularization, and lower-degree Lefschetz compatibility remain open.

The algebraic realization and its exact A5 parallel-class character test are recorded in [Q6–AHK–D5 piecewise-polynomial observable realization](https://github.com/fabianleonaressi95/rgs-qlg-quaternion-bridge/blob/main/docs/Q6_AHK_D5_PIECEWISE_POLYNOMIAL_BRIDGE.md), PR #256. The signed-measure existence theorem is recorded in [Q6 D5 signed AHK degree current](https://github.com/fabianleonaressi95/rgs-qlg-quaternion-bridge/blob/main/docs/Q6_D5_SIGNED_AHK_DEGREE_CURRENT.md), PR #258. A canonical refinement is now available: the Riesz representative of the AHK degree for the L2 inner product induced by the D5 Bergman tangent metric at the origin gives a unique signed spline density on the braid-fan sphere; it changes sign and transports to a signed measure supported inside D5. This is not the Bergman volume form or a Bergman-kernel residue. Its explicit coefficients and analytic kernel derivation remain open; see PR #259. The global Q6 Wilson-to-D5 measure selection and lower-degree pairing compatibility remain open.

## 8. Reproducibility and dependency

The exact construction, flat enumeration, A5 invariance checks, decomposition audit and rank-six assertions are maintained in:

- fabianleonaressi95/rgs-qlg-quaternion-bridge, PR #255, file src/q6_hodge12_matroid.py and tests/test_q6_hodge12_matroid.py.
- The preceding coexact rank-five construction is in merged PR #254.

Required computational gates that were required and have now passed at the merged source PR head: exact rank six; six parallel classes of size 32; no loops; 64 flats with the Boolean rank distribution above; exact \(\Delta_1\)-eigenvalue 12; exact \(1+5\) decomposition; and A5 invariance of the represented subspace and its flat lattice.
