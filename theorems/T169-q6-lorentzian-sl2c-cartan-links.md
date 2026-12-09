# T169 — Lorentzian \(SL(2,\mathbb C)\) Cartan links on the branched Q6 4-complex

**Classification:** explicit finite Lorentzian coframe and global \(SL(2,\mathbb C)\) edge connection; face curvature/torsion and cubical Bianchi identities numerically audited. The carrier remains the T163 branched 4-complex, not a PL 4-manifold. A variational action and continuum limit remain open.

**Dependencies:** [T129 — Q6 cut-and-project shape map](T129-q6-cut-project-purcell-shape-map.md) (golden \(3+3\) projection); [T146 — Q6–IVM–PSU spinorial lift](T146-q6-ivm-psu-spinorial-lift.md) (Q6 spatial \(SU(2)\) edge lift); T161/T163 (golden Lorentzian 4D cut-project frame); T164 (quaternionic three-branch junction); T165 (\(SL(2,\mathbb C)\simeq\operatorname{Spin}^+(1,3)\)); T166 (raw vertex-link obstruction).

## 1. Lorentzian coframe inherited from T163

Let
\[
\Pi_4=\begin{pmatrix}\widehat c^T P_\perp\\P_\parallel\end{pmatrix},
\qquad \widehat c=(1,1,2)/\sqrt6,
\qquad \Pi_4\Pi_4^T=I_4,
\]
and
\[
X_4(q)=\Pi_4(q-\tfrac12\mathbf1),\qquad
\eta=\operatorname{diag}(1,-1,-1,-1).
\]
For an oriented Q6 edge \(e=(g,h)\), define the independent coframe increment
\[
\theta_e=X_4(h)-X_4(g),\qquad \theta_{\bar e}=-\theta_e.
\]
The six coordinate edge vectors are all spacelike. Their squared Minkowski norms, in axis order, are
\[
(-0.49663956,-0.19849717,-0.49120227,
 -0.34213107,-0.38483617,-0.08669377).
\]
The selected internal-time row is a declared T163 gauge choice, not a dynamically derived preferred time.

## 2. A geometrically fixed boost for each Q6 direction

Write the \(j\)-th column of \(\Pi_4\) as \((t_j,x_j)\in\mathbb R^{1,3}\). Since \(|t_j|<\|x_j\|\), define
\[
n_j=\frac{x_j}{\|x_j\|},\qquad
\chi_j=\operatorname{artanh}\!\left(\frac{t_j}{\|x_j\|}\right),
\qquad
\ell_j=\sqrt{\|x_j\|^2-t_j^2}.
\]
The Hermitian Pauli representation of the pure boost is
\[
B_j=\cosh(\chi_j/2)I_2+\sinh(\chi_j/2)n_j\cdot\sigma
\in SL(2,\mathbb C).
\]
It obeys the exact identity
\[
B_j\,X(0,\ell_j n_j)\,B_j^\dagger=X(t_j,x_j),
\qquad
X(t,x)=tI_2+x\cdot\sigma.
\]
Thus the boost rapidity is not fitted: it is determined by the T163 internal-time tilt of the corresponding projected Q6 edge.

## 3. Global spin link from the T146 spatial lift

Let \(F(q)\in\mathbb R^3\) be the T146 golden signed-vector realization. The T129 projection identity uses the bit-relabel mask \(m=53\):
\[
P_\parallel(q-\tfrac12\mathbf1)
=\frac{1}{2\sqrt2}F(q\oplus m).
\]
For every positively oriented Q6 edge \(g\to h\), let \(q_{gh}\in SU(2)\) be the shortest spatial spin lift from \(F(g\oplus m)\) to \(F(h\oplus m)\), as in T146, and let \(U_{gh}\) be its \(2\times2\) Pauli matrix.

For the coordinate direction \(j\) flipped by the edge, define
\[
\boxed{A_{gh}=B_jU_{gh}\in SL(2,\mathbb C),\qquad
A_{hg}=A_{gh}^{-1}.}
\]
This gives a single-valued link on every one of the 192 unoriented Q6 edges. The rotational part reuses the established T146 lift; the boost part is fixed by T163. Their product is a declared connection ansatz, not the output of a gravitational variational principle.

The vector representation is defined without ambiguity by
\[
X(\Lambda(A)x)=A\,X(x)\,A^\dagger.
\]
For every edge,
\[
\Lambda(A)^T\eta\Lambda(A)=\eta,\qquad
\det\Lambda(A)=1,\qquad
\Lambda(A)^0{}_0>0.
\]
Hence \(\Lambda(A)\in SO^+(1,3)\).

## 4. Face curvature and Cartan torsion

For an oriented square with lower vertex \(v\), directions \(i,j\), and opposite corner \(v_{ij}\), define the two path transports
\[
P_{ij}=\Lambda_{v_i v_{ij}}\Lambda_{v v_i},\qquad
P_{ji}=\Lambda_{v_j v_{ij}}\Lambda_{v v_j},
\]
and based holonomy
\[
H_p=P_{ji}^{-1}P_{ij}\in SO^+(1,3).
\]
Its curvature is \(H_p-I\).

Let \(P_{v\to u}\) denote the ordered Lorentz transport along the prefix of a face path from \(v\) to \(u\). The developed coframe closure defect is
\[
\boxed{
T_p=\sum_{e=(u,w)\in\partial p}
P_{v\to u}^{-1}\theta_e.
}
\]
Under local \(S_v\in SL(2,\mathbb C)\),
\[
A_{vw}\mapsto S_wA_{vw}S_v^{-1},\qquad
\theta_{vw}\mapsto\Lambda(S_v)\theta_{vw},
\]
so
\[
H_p\mapsto\Lambda(S_v)H_p\Lambda(S_v)^{-1},
\qquad
T_p\mapsto\Lambda(S_v)T_p.
\]
Curvature and torsion are therefore distinct gauge-covariant observables.

## 5. Cubical Bianchi identity

There are 160 coordinate 3-cubes in Q6. For each cube, compare the six orderings of its three positive coordinate steps. Each adjacent transposition defines a square holonomy; parallel-transport these six based face loops to the cube's lower vertex and multiply them in the permutohedron order. The resulting group product is the identity for any edge connection. The numerical \(SO^+(1,3)\) representation residual is at most \(1.29\times10^{-11}\) on the 160 cubes and \(1.57\times10^{-11}\) after a generic local \(SL(2,\mathbb C)\) gauge transformation.

This is the discrete groupoid/cubical Bianchi consistency identity. It is not a continuum Einstein or Cartan field equation.

## 6. Numerical audit

The reproducible audit is scripts/audit_q6_lorentzian_sl2c_cartan.py, with tests in tests/test_q6_lorentzian_sl2c_cartan.py.

For the declared T163 frame and unit boost parameter:
- maximum \(|\det A_e-1|\): \(6.76\times10^{-16}\);
- maximum Lorentz metric residual: \(2.94\times10^{-15}\);
- maximum Lorentz determinant residual: \(3.34\times10^{-15}\);
- minimum time-orientation component \(\Lambda^0{}_0\): \(1.003377469616\);
- all 240 square faces have nonzero curvature and nonzero torsion;
- curvature norm min/mean/max: \(0.07552514,\ 4.00793308,\ 58.38570974\);
- torsion norm min/mean/max: \(0.33914636,\ 2.01962716,\ 15.38435098\);
- maximum face-holonomy gauge-covariance residual: \(3.35\times10^{-14}\);
- maximum face-torsion gauge-covariance residual: \(3.32\times10^{-13}\).

The script checks all 192 oriented links, 240 squares, 160 3-cubes, reverse-link inverses, \(SL(2,\mathbb C)\) determinants, Lorentz metric preservation, time orientation, nonzero face curvature/torsion, cubical Bianchi and local gauge covariance.

## 7. Exact boundary of the result

**Closed at finite level:**
- T163 Lorentzian 4D affine coframe on each nondegenerate projected 4-simplex;
- explicit global \(SL(2,\mathbb C)\) links on all Q6 edges;
- proper-orthochronous Lorentz vector links and inverse-edge law;
- gauge-covariant face curvature and torsion;
- cubical Bianchi consistency on all 160 3-cubes.

**Still open:**
- T166's vertex-link obstruction: the raw 4-skeleton is not a PL 4-manifold;
- a global PL resolution or a compatible manifold thickening carrying the 160/60 higher-cell data;
- an action selecting the boost/rotation connection and its field equations;
- a global manifold spin structure after resolution;
- the continuum limit, self-adjoint Dirac operator, gapless fermion branch and Mosco convergence;
- the induced-gravity/Sakharov coefficients on a resolved 4D manifold.

The construction closes the finite Lorentzian spin-connection assignment on the branched Q6 complex. It does not erase the branch singularities or turn the complex into a smooth spacetime.
