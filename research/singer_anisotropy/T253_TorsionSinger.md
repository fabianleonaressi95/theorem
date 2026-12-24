# T253 — Cartan torsion and Singer anisotropy

**Status:** exact finite Singer certificate plus a torsion-free geometric countermodel; the Q6 torsion mechanism remains OPEN.

## 1. Question

Does anisotropy of a Singer action necessarily arise from Cartan torsion?

No. An order-seven action can preserve a flat torsion-free affine connection while failing to preserve a separately chosen metric. Thus anisotropy alone does not imply torsion.

This does not rule out a torsion contribution in the richer Q6 binocular model. It requires separating:

1. metric anisotropy: the action is not an isometry of the selected quadratic form;
2. connection effects: curvature/holonomy and the choice of connection;
3. torsion effects: the covariant exterior derivative of the coframe.

## 2. Exact Singer certificate over F₂

Use the companion matrix of the irreducible polynomial \(X^3+X+1\):

\[
S=
\begin{pmatrix}
0&0&1\\
1&0&1\\
0&1&0
\end{pmatrix}
\quad\text{over }\mathbb F_2.
\]

It has order seven and permutes the seven nonzero vectors of \(\mathbb F_2^3\), hence the seven points of the Fano plane.

For the third standard basis vector,

\[
e_3=(0,0,1),\qquad Se_3=(1,1,0).
\]

Therefore Hamming weight changes:

\[
\operatorname{wt}(e_3)=1,\qquad
\operatorname{wt}(Se_3)=2.
\]

This witness embeds in one factor of \(Q_6=\mathbb F_2^3\times\mathbb F_2^3\), with the other factor zero. The accompanying Python audit checks \(S^7=I\), the permutation of all seven nonzero vectors, and the weight change by exact arithmetic.

This finite certificate establishes failure to preserve the Hamming weight. It does not by itself define a smooth Cartan connection on the finite set.

## 3. Independent torsion-free geometric countermodel

To make the geometric point without conflating the finite-field representation with a real matrix, use a real two-dimensional representation of the cyclic group \(C_7\):

\[
R=
\begin{pmatrix}
\cos(2\pi/7)&-\sin(2\pi/7)\\
\sin(2\pi/7)&\cos(2\pi/7)
\end{pmatrix},
\qquad R^7=I.
\]

On \(\mathbb R^2\), take the constant metric

\[
h=dx^2+2\,dy^2
\]

and its Levi-Civita connection. Since the metric coefficients are constant, the Christoffel symbols vanish; consequently

\[
T=0,\qquad \mathcal R=0.
\]

The linear map \(R\) preserves the flat affine connection, but is not an isometry of \(h\). For \(e_1=(1,0)\),

\[
h(e_1,e_1)=1,
\]

whereas

\[
h(Re_1,Re_1)
=\cos^2(2\pi/7)+2\sin^2(2\pi/7)
=1+\sin^2(2\pi/7)\ne1.
\]

Thus an order-seven symmetry of a torsion-free flat connection can be anisotropic relative to a chosen metric. This is an independent geometric countermodel, not an identification of the real representation with the \(3\times3\) Fano matrix.

## 4. Corrected research target

For a fixed Q6 connection/coframe, Singer action, and specified metric, measure separately:

\[
\mathcal A_g(z)=g(Sz)-g(z),
\]

\[
\mathcal T_S=\|S^*T-T\|^2,\qquad
\mathcal R_S=\|S^*\mathcal R-\mathcal R\|^2.
\]

The norms require a separately specified inner product. Do not identify \(\mathcal A_g\) with \(\mathcal T_S\) by definition.

The next theorem must be model-specific: under explicit equivariance and metric-compatibility hypotheses, determine whether the torsion-odd component contributes to the left-right antisymmetric channel.

## 5. Left-right exchange test

Let \(J(V_L,V_R)=(V_R,V_L)\), and define

\[
V_+=(V_L+V_R)/2,\qquad V_-=(V_R-V_L)/2.
\]

A candidate torsion mechanism must specify its transformation under orientation reversal and prove how it couples to \(V_-\). In particular, test whether reversing torsion reverses the antisymmetric response while leaving the symmetric response unchanged. This is a falsifiable prediction, not an established theorem.

## 6. Epistemic status

- **EXACT_CERTIFICATE:** order-seven Fano action and explicit Hamming-weight witness.
- **PROVED (geometric countermodel):** a flat torsion-free order-seven action can fail to preserve a chosen constant metric.
- **OPEN:** torsion contribution to Q6 Singer anisotropy.
- **OPEN:** connection of that contribution to binocular disparity and Panum/Vieth–Müller geometry.

## 7. Existing results kept separate

The VPF Singer cohomology work (PR #1924) and Singer Lean/CI work (PR #1930) concern algebraic/cohomological actions and their verification. They do not establish that the action is an isometry of the 64-state cubical Hodge metric, nor that its anisotropy is torsional.


## 8. Explicit Cartan toy model: torsion-odd transport

To make the left-right prediction non-vacuous, consider an oriented Euclidean plane with coframe
\[
\theta^1=dx,\qquad \theta^2=dy,
\]
and an \(SO(2)\) connection
\[
\omega^1{}_2=\tau\,dx,\qquad
\omega^2{}_1=-\tau\,dx,
\]
where \(\tau\in\mathbb R\) is constant. Use the convention
\[
T^a=d\theta^a+\omega^a{}_b\wedge\theta^b,\qquad
\Omega^a{}_b=d\omega^a{}_b+\omega^a{}_c\wedge\omega^c{}_b.
\]
A direct calculation gives
\[
T^1=\tau\,dx\wedge dy,\qquad T^2=0,\qquad \Omega^a{}_b=0.
\]
Thus this is a **flat but torsionful** Cartan connection. In particular, torsion and curvature are independent diagnostics here.

Transport a frame along the oriented baseline \(\gamma(s)=(s,0)\), \(0\leq s\leq L\). The connection integral is \(\int_\gamma\omega^1{}_2=\tau L\); with the parallel-frame convention \(du+\omega u=0\), the signed rotation angle is \(\alpha_{L\to R}=+\tau L\). Reversing the baseline gives
\[
\alpha_{R\to L}=-\tau L=-\alpha_{L\to R}.
\]
If the two directed transports are used as a deliberately minimal left/right response pair, then
\[
V_L=+\tau L,\qquad V_R=-\tau L,
\]
and hence
\[
V_+=0,\qquad V_-=-\tau L.
\]
Under \(\tau\mapsto-\tau\), the torsion and \(V_-\) change sign, while \(V_+\) remains zero. This realizes the proposed parity test in an explicit model.

**Scope warning:** this is a Cartan-geometric toy model, not yet a derivation of human binocular vision, Panum's fusional area, or Vieth–Müller geometry. The assignment of the two directed transports to the two eye channels is a modeling choice. To apply it to Q6, one must construct a discrete/continuous solder form and connection on the relevant binocular state bundle, specify the eye-exchange involution, and derive the response map rather than stipulate it.

The companion audit checks the exact coefficient identities and the reversal parity using rational arithmetic; it does not claim a Lean proof or a Q6 realization.


## 9. Discrete bridge to the Q6 square complex

The continuous toy model suggests the correct discrete object is not a scalar weight on vertices, but an affine frame transport on oriented edges. On each oriented edge \(i\to j\), assign
\[
A_{ij}=(G_{ij},t_{ij})\in SE(2),
\]
where \(G_{ij}\in SO(2)\) transports frames and \(t_{ij}\in\mathbb R^2\) is the solder/translation part. Use the semidirect-product law
\[
(G,t)(H,u)=(GH,\,t+Gu),\qquad
(G,t)^{-1}=(G^{-1},-G^{-1}t).
\]
For an oriented square \(f=(0,1,2,3,0)\) in the Q6 2-skeleton, define its affine loop transport by
\[
A_f=A_{01}A_{12}A_{23}A_{30}=(H_f,T_f).
\]
Here \(H_f\) is the rotational holonomy (curvature channel), while \(T_f\) is the translational holonomy (a discrete torsion candidate). This is the finite affine/Cartan analogue of separating curvature from torsion. Its precise relation to the continuum torsion 2-form requires a compatible solder form and a refinement/limit theorem; it is not automatic from the graph alone.

An exact one-square control takes all \(G_{ij}=I\) and translations
\[
t_{01}=(1,0),\quad t_{12}=(0,1),\quad
t_{23}=(-1,0),\quad t_{30}=(0,0).
\]
Then
\[
H_f=I,\qquad T_f=(0,1)\ne0.
\]
Reversing the square gives \(A_f^{-1}=(I,(0,-1))\): the curvature channel is unchanged and the oriented translational/torsion candidate changes sign. This is the discrete parity control that can be implemented face-by-face on the 240 squares of Q6.

**Q6 construction still OPEN:** choose a single edge assignment on all 192 oriented cubical edges (with \(A_{ji}=A_{ij}^{-1}\)); compute \((H_f,T_f)\) on all 240 squares; define the Singer pullback and the left-right exchange on the same bundle; then test whether the torsion-odd component couples to the binocular antisymmetric channel. The one-square certificate is only a local control, not a global Q6 solution.
