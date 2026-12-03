# Q6 link-based Cartan geometry and cubical FEEC program

**Purpose:** make the symbolic, barycentric, cubical and cut-and-project constructions serve the derivation of curvature, torsion and the independent Cartan equations on Q6.

**Status:** link/face kinematics, cubical FEEC gradient identities, and a first gauge-covariant link-based Palatini functional are implemented. An analytic forward-mode derivative of the implemented finite matrix-log polynomial has now been added, together with directional finite-difference comparison tests, a link-gradient gauge-covariance test and a vertex Noether contraction test. The focused tests pass in GitHub Actions run #18 on commit `f3efa1f30273df8ad825d42cd77e11ee3b329e16`; they cover one representative coordinate 4-cell, not an exhaustive audit of all 60 cells. The exact principal-log branch/error control, full gradient-array audit, Cartan Euler-Lagrange/torsion equivalence and continuum/refinement recovery remain OPEN.

## 1. The actual discrete variables

Use the Q6 1-skeleton and 2-skeleton:
\[
|Q_6^0|=64,\qquad |Q_6^1|=192,\qquad |Q_6^2|=240.
\]
For each oriented edge \(u\to v\), store independently:
\[
U_{uv}\in \mathrm{Spin}(1,3)\simeq SL(2,\mathbb C),
\qquad E_{uv}\in\mathbb R^{1,3}.
\]
The convention is that \(U_{uv}\) transports the frame at \(v\) to the frame at \(u\), so
\[
U_{vu}=U_{uv}^{-1}.
\]
The coframe edge integral \(E_{uv}\) is based at \(u\); it is not obtained from \(U_{uv}\). This is the essential independence needed to avoid imposing a Levi-Civita connection.

At vertices, a gauge transformation \(g_u\in SL(2,\mathbb C)\) acts by
\[
U_{uv}\mapsto g_uU_{uv}g_v^{-1},\qquad
E_{uv}\mapsto \mathrm{Ad}_{g_u}E_{uv}.
\]
For a reversed edge, the coframe must first be transported into the reversed starting frame and then change sign:
\[
E_{vu}=-\mathrm{Ad}_{U_{vu}}E_{uv}.
\]

## 2. Curvature from the 240 face links

For an oriented square \(f=(v_0v_1v_2v_3)\), define the based face holonomy
\[
H_f=U_{v_0v_1}U_{v_1v_2}U_{v_2v_3}U_{v_3v_0}.
\]
It transforms by conjugation at its base vertex:
\[
H_f\mapsto g_{v_0}H_fg_{v_0}^{-1}.
\]
For holonomies sufficiently close to the identity and a fixed principal branch,
\[
\boxed{\mathcal F_f=\frac{1}{A_f}\log H_f\in\mathfrak{sl}(2,\mathbb C)}
\]
is the face curvature. The logarithm branch and face area \(A_f\) must be tracked; \((H_f-I)/A_f\) is only a small-curvature approximation, not the exact Lie-algebra logarithm.

The implementation uses a convergent near-identity matrix-log series and checks determinant one, nontrivial face holonomy, tracelessness and gauge-covariant conjugation. It uses distinct deterministic link data on all 192 edges rather than one connection matrix repeated by coordinate direction.

## 3. Torsion from transported coframe closure

The face torsion/closure defect is
\[
\boxed{
\mathcal T_f=
E_{v_0v_1}
+\mathrm{Ad}_{U_{v_0v_1}}E_{v_1v_2}
+\mathrm{Ad}_{U_{v_0v_1}U_{v_1v_2}}E_{v_2v_3}
+\mathrm{Ad}_{U_{v_0v_1}U_{v_1v_2}U_{v_2v_3}}E_{v_3v_0}.
}
\]
It is based at \(v_0\) and transforms as
\[
\mathcal T_f\mapsto\mathrm{Ad}_{g_{v_0}}\mathcal T_f.
\]
For a pure exact coframe and trivial links, the ordinary oriented sum closes. With an independent non-flat connection, transported closure is generally nonzero. This is a discrete torsion diagnostic; it is not by itself the connection Euler–Lagrange equation.

## 4. Baricentres and complete cubical gradients

The triangular vesica construction supplies affine barycentric coordinates on each simplex:
\[
\sum_i\lambda_i=1,\qquad \sum_i\nabla\lambda_i=0.
\]
The same partition-of-unity principle is extended to a cubical 4-cell by tensor-product \(Q_1\) shape functions. For \(v\in\{0,1\}^4\),
\[
N_v(x)=\prod_{i=1}^4
\begin{cases}
x_i,&v_i=1,\\
1-x_i,&v_i=0.
\end{cases}
\]
Their complete gradients are
\[
\partial_jN_v(x)
=(2v_j-1)\prod_{i\ne j}
\begin{cases}
x_i,&v_i=1,\\
1-x_i,&v_i=0.
\end{cases}
\]
Thus
\[
\sum_vN_v=1,\qquad\sum_v\nabla N_v=0.
\]
For nodal data \(q_v\), the interpolant and its full gradient are
\[
q_h(x)=\sum_vq_vN_v(x),\qquad
\nabla q_h(x)=\sum_vq_v\nabla N_v(x).
\]

For edge 1-forms, use the tensor-product lowest-order cubical Whitney/Nédélec basis. For an edge in direction \(i\), with transverse bits \(\hat v\),
\[
\phi_{i,\hat v}(x)=
\left[\prod_{j\ne i}x_j^{\hat v_j}(1-x_j)^{1-\hat v_j}\right]dx_i.
\]
Its edge integral is one on its own edge and zero on the other parallel edges. Its exterior derivative is obtained by differentiating every transverse factor:
\[
d\phi_{i,\hat v}
=\sum_{j\ne i}\partial_j
\left[\prod_{k\ne i}x_k^{\hat v_k}(1-x_k)^{1-\hat v_k}\right]
dx_j\wedge dx_i.
\]
This is the cubical FEEC analogue of the triangular barycentric-gradient construction. On simplicial subdivisions the ordinary Whitney barycentric basis can be used instead; the two local descriptions must be related by an explicit subdivision/interpolation map.

The incidence identity
\[
d_h^1d_h^0=0
\]
is checked exactly on every square of a 4-cube. It is the discrete boundary-of-boundary identity and must remain exact under refinement.

## 5. From face data to a 4-cell Palatini functional

The implemented first link-based action is not the previous constant-field commutator truncation. It is assembled from independent edge coframes and face holonomies. In each Q6 coordinate 4-cell, directional coframes are averaged from its eight parallel edges after transport to a common base vertex; each complementary face curvature is averaged from the four parallel square-face logarithms after transport to that base. This defines a one-point cubical quadrature for:
\[
e_h\in W_h^1\otimes\mathbb R^{1,3},\qquad
F_h\in W_h^2\otimes\mathfrak{so}(1,3),
\]
\[
\boxed{
S_h[e,U]=
\sum_{C\in Q_6^{(4)}}\int_C
\varepsilon_{abcd}\,
e_h^a\wedge e_h^b\wedge F_h^{cd}(U).
}
\]
There are 60 coordinate 4-subcubes in Q6. The 4D action is integrated on each such cell, but a physically meaningful 6D-to-4D cut-and-project model still needs a specified irrational splitting, window and induced cell geometry.

Because the fields at different vertices live in different Lorentz frames, the local interpolation and quadrature must parallel-transport edge and face data to a common cell frame. A spanning tree or another gauge-covariant transport prescription must be fixed. Dependence on that prescription is a discretization error to be measured, not hidden.

The face curvature is reconstructed from \(\log H_f\), with a controlled branch. A Whitney/cubical 2-form reconstruction then supplies \(F_h\) inside the cell. Cell orientation, dual volumes, metric/Hodge data and quadrature must be stated explicitly before numerical field equations are interpreted.

## 6. Independent discrete gradients and Cartan test

For every independent edge coframe component \(E_\alpha\), define
\[
\mathscr E_{E_\alpha}=\frac{\partial S_h}{\partial E_\alpha}.
\]
For every link \(U_\alpha\) and basis generator \(X\in\mathfrak{sl}(2,\mathbb C)\), define the group-direction derivative
\[
\mathscr E_{U_\alpha}[X]=
\left.\frac{d}{dt}
S_h(\ldots,e^{tX}U_\alpha,\ldots)\right|_{t=0}.
\]
The earlier `full_coframe_gradient` and `full_link_gradient` routines in this file are finite-difference prototypes, not analytic gradients. The new module `audits/rgs_q6_cartan_analytic_variation.py` propagates tangents through edge transports, face products, the 80-term logarithm polynomial, transported coframes and the cell action. It exposes analytic directional derivatives and full-gradient evaluators. The new tests compare selected directions against central-difference step sweeps, check link-gradient gauge covariance and contract the infinitesimal vertex gauge orbit (Noether identity). The derivative is exact for the implemented finite polynomial, not a proof of equality with the untruncated principal matrix logarithm. The focused CI suite passes on the cited commit; exhaustive full-Q6 gradient-array verification remains open.

The continuum first-order target equations in vacuum are, schematically,
\[
\varepsilon_{abcd}\,e^b\wedge F^{cd}=0,
\qquad
\varepsilon_{abcd}\,e^c\wedge T^d=0.
\]
With matter, the second equation has a spin-current source; torsion must not be set to zero by assumption. The discrete program must establish the corresponding finite-cell equations from the two independent gradients and then compare the connection equation with a transported-torsion residual. Merely observing that the action changes under two test perturbations is not enough.

The decisive checks are:
1. exact gauge covariance of \(H_f,\log H_f,\mathcal T_f\);
2. exact cubical \(d_h^1d_h^0=0\) and complete interpolation gradients;
3. gauge-covariant action and independent \(E\)- and \(U\)-gradients;
4. discrete Bianchi identity and its relation to face holonomies;
5. discrete Cartan equations derived from the action, not imposed as constraints;
6. recovery of the continuum Cartan equations under a controlled refinement/cut-and-project sequence.

## 7. Epistemic status

| Item | Status |
|---|---|
| Q6 counts: 64 vertices, 192 edges, 240 faces | EXACT |
| Face holonomy and gauge-conjugation law | EXACT algebraic construction; finite audit |
| Near-identity face logarithm and conjugation covariance | NUMERICALLY VERIFIED |
| Transported face coframe-closure defect covariance | NUMERICALLY VERIFIED |
| Cubical \(Q_1\) partition of unity and full gradients | EXACT formula; finite audit |
| Cubical edge basis and \(d_h^1d_h^0=0\) | EXACT formula; finite audit |
| Gauge-covariant link-based Palatini action | Implemented prototype; numerical gauge-invariance audit |
| Analytic directional derivative of implemented 80-term Log polynomial | Implemented; representative-cell CI tests PASS |
| Full gradient arrays over all edge components | Implemented evaluator; exhaustive audit OPEN |
| Link-gradient gauge covariance and vertex Noether contraction | Representative-cell gauge/Noether tests PASS |
| Discrete Cartan equations emerging from those gradients | OPEN |
| Discrete Bianchi identity on all 3-cells | OPEN |
| 6D-to-4D irrational cut-and-project and refinement limit | OPEN |

## 8. Reproduction

\`\`\`bash
python audits/rgs_q6_link_cartan_feec.py
\`\`\`

This audit is a kinematic foundation for the variational construction. It does not claim that the link-based Palatini action or its Cartan equations have already been implemented.
