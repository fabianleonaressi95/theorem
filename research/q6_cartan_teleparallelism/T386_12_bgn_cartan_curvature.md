# T386.12 — Metric-compatible Cartan lift of BGN torsion and curvature audit

## Scope and epistemic status

T386.9 derives the fully alternating torsion 3-form
\[
H=e^{012}-e^{345}
\]
from the affine plaquette coframe on the Q6 2-skeleton. T386.12 constructs
a **metric-compatible Cartan connection with this same torsion tensor** on
flat Euclidean \(\mathbb R^6\), then samples its parallel transports on the
oriented edges of Q6.

This is a new Cartan lift of the T386.9 torsion tensor. It is **not**
claimed to be an \(SO(6)\) gauge transform of the original teleparallel
gauge \((\theta_x,\omega=0)\). Establishing such an identification, or
deriving the Levi-Civita connection of the position-dependent metric
encoded by the original edge coframe, remains OPEN.

The finite rational matrix statements below are **EXACT_CERTIFICATE**.
The continuum Cartan identities are **PROVED** for the explicitly defined
constant-coframe model.

## 1. Metric-compatible connection from the 3-form

Take the constant orthonormal coframe
\[
\theta^a=dx^a,\qquad g=\sum_{a=0}^5 dx^a\otimes dx^a.
\]
Define
\[
\omega^a{}_b=\Omega_i{}^a{}_b\,dx^i,\qquad
\Omega_i{}^a{}_b=\frac12 H^a{}_{ib}.
\]
Since \(H\) is totally alternating,
\[
\Omega_i^T=-\Omega_i,
\]
so \(\omega\) is metric-compatible.

The first Cartan structure equation gives
\[
T^a=d\theta^a+\omega^a{}_b\wedge\theta^b
=\frac12H^a{}_{ij}\,dx^i\wedge dx^j.
\]
Thus the torsion of this connection is exactly the same \(H\) derived
from the T386.9 affine plaquettes.

The connection coefficients are constant, hence its curvature is
\[
\boxed{R_{ij}=[\Omega_i,\Omega_j].}
\]

## 2. Rational edge transports

For an oriented positive edge in direction \(k\), define the rational
Cayley transport
\[
\boxed{
U_k=\left(I+\frac12\Omega_k\right)
\left(I-\frac12\Omega_k\right)^{-1}.
}
\]
This is the Cayley discretization of the parallel equation
\(dv+\omega v=0\). It is not the exact matrix exponential, but it is an
exact rational element of \(SO(6)\):
\[
U_k^TU_k=I,\qquad \det U_k=1.
\]

For each coordinate square \((i,j)\), the plaquette holonomy is
\[
\mathcal H_{ij}=U_iU_jU_i^{-1}U_j^{-1}.
\]
Exact calculation gives:
- six curved direction pairs:
  \((0,1),(0,2),(1,2),(3,4),(3,5),(4,5)\);
- nine flat mixed pairs, one direction from each 3-block;
- rank \((\mathcal H_{ij}-I)=2\) for each curved pair;
- \(\operatorname{tr}\mathcal H_{ij}=496518/83521\) for each curved pair.

Each direction pair occurs on 16 squares of Q6. Therefore
\[
\boxed{96\text{ curved squares},\qquad144\text{ flat squares}.}
\]
The support agrees with the 96 nonzero-torsion squares in T386.9.

The curvature is block-separated: the left three directions generate
curvature within the first \(SO(3)\) block, the right three within the
second, and mixed left-right plaquettes are flat.

## 3. The covariant coboundary obstruction

Use the convention that \(U_k\) transports a fibre vector at the terminal
vertex back to the initial vertex. For a vertex section \(\psi\), define
\[
(d^\nabla_0\psi)(x;k)=U_k\psi(x+e_k)-\psi(x).
\]
The face coboundary is the parallel-transported oriented sum around the
square. Direct cancellation gives
\[
\boxed{
(d^\nabla_1d^\nabla_0\psi)(x;i,j)
=(U_iU_j-U_jU_i)\psi(x+e_i+e_j).
}
\]
It vanishes on the 144 mixed flat squares and is rank two on each of the
96 curved squares. Hence
\[
(d^\nabla)^2\ne0.
\]
This is the discrete curvature obstruction, not a failure of the
incidence convention.

For the covariant Dirac \(D_\nabla=d^\nabla+(d^\nabla)^*\), the square
therefore contains, in addition to the degree-preserving covariant Hodge
Laplacian, the curvature terms
\[
D_\nabla^2=
\underbrace{d^\nabla(d^\nabla)^*+
(d^\nabla)^*d^\nabla}_{\text{degree-preserving part}}
+
\underbrace{(d^\nabla)^2+
((d^\nabla)^*)^2}_{\text{curvature obstruction}}.
\]
On the truncated \(C^0\oplus C^1\oplus C^2\) complex, the latter couples
degrees zero and two.

## 4. Induced exterior-fibre transport

Lift each \(U_k\) to the exterior coefficient fibre
\[
\mathscr S=\Lambda^*(\mathbb R^6)^*,\qquad \dim\mathscr S=64,
\]
using the induced exterior representation \(\Lambda^*U_k\). The induced
plaquette curvature defect has:
- rank 32 on each of the six curved direction pairs;
- rank zero on the nine mixed pairs.

By comparison, the local torsion operator from T386.10,
\[
K_T=\varepsilon(H)+\varepsilon(H)^*,
\]
has rank 28 and \(\operatorname{tr}(K_T^2)=32\). Thus the induced
curvature action is not identical to \(K_T\): their ranks are different.
The geometric Dirac square must retain both effects and derive their
interaction rather than identifying them by fiat.

## 5. Exchange symmetry

Let \(P\) exchange the two 3-dimensional coordinate blocks. Exact
identities are
\[
P\Omega_kP^{-1}=-\Omega_{k+3},
\qquad
PU_kP^{-1}=U_{k+3}^{-1},
\]
with indices modulo six. The same relation holds in the exterior lift:
\[
\Lambda(P)\Lambda(U_k)\Lambda(P)^{-1}
=\Lambda(U_{k+3}^{-1}).
\]
This is the transport-level exchange rule for the BGN Cartan lift.

## 6. Reproducibility

Run:
\[
\texttt{python scripts/audits/q6_bgn_cartan_curvature.py}
\]
The script uses SymPy exact rational arithmetic and checks:
- derivation and total alternation of \(H\) from all 240 T386.9 plaquettes;
- metric compatibility and Cartan's first structure equation;
- \(SO(6)\) membership of all six Cayley transports;
- all 15 direction-pair holonomies and the 96/144 square split;
- the exact covariant \(d_1^\nabla d_0^\nabla\) obstruction;
- induced exterior curvature ranks 32 versus torsion-operator rank 28;
- block-exchange identities on vector and exterior fibres.

## 7. Consequences for the BGN programme

T386.11's algebraic tensor-product Dirac identity remains valid for the
algebraic deformation defined there. It must not be re-labelled as the
square of the present Cartan-covariant Dirac: the latter has nonzero
curvature obstruction on 96 plaquettes.

The next exact task is to assemble the global exterior-valued covariant
incidence matrices and compute the full \(D_\nabla^2\), separating:
1. the covariant Hodge Laplacian;
2. the curvature-induced degree-zero/degree-two blocks;
3. the torsion endomorphism \(K_T\);
4. possible discrete derivatives of torsion.

Only after that comparison can a genuine BGN Bochner–Weitzenböck formula
be stated. The connection to the original B7 sheaf and to binocular
Panum/Vieth–Müller variables remains OPEN.

**Status:** **EXACT_CERTIFICATE** for the finite Cayley transport and
curvature audit; **PROVED** for the constant-coframe metric-compatible
Cartan model; **OPEN** for its gauge identification with T386.9 and for
the full geometric BGN Dirac/Weitzenböck theorem.
