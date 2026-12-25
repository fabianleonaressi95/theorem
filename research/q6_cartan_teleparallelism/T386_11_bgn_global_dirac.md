# T386.11 — BGN global Dirac deformation and discrete Weitzenböck identity

## Scope and naming

This note consolidates the T386.9 affine-teleparallel coframe and T386.10
exterior-fibre operator under the working name **Borgi–Guadagnuolo–Naressi
(BGN) connection**.

The results below are split into:
- **EXACT_CERTIFICATE:** finite rational/integer identities checked by the
  accompanying audit;
- **PROVED (within the algebraic model):** consequences of the checked
  operator identities;
- **OPEN:** a global Cartan-geometric derivation from a covariant connection.

The construction is not presented as a completed smooth Riemann–Cartan
connection or as a completed classical Bochner–Weitzenböck theorem.

## 1. Deriving the torsion 3-form from the affine coframe

Write
\[
x=(x_0,x_1,x_2\mid x_3,x_4,x_5)\in\{0,1\}^6.
\]
For a positive edge in direction \(k=3a+r\), the T386.9 coframe is
\[
b_{x,k}=e_k+\tau s_a x_{3a+(r-1\bmod3)}
e_{3a+(r+1\bmod3)},\qquad s_0=1,\quad s_1=-1.
\]
For \(i<j\), the plaquette translation is
\[
T_{x;ij}=b_{x,i}+b_{x+e_i,j}
-b_{x+e_j,i}-b_{x,j}.
\]
At \(\tau=1\), exact enumeration of all 240 squares gives a constant
component for each coordinate 2-plane. The nonzero components are
\[
T^2{}_{01}=1,\quad T^1{}_{02}=-1,\quad T^0{}_{12}=1,
\]
\[
T^5{}_{34}=-1,\quad T^4{}_{35}=1,\quad T^3{}_{45}=-1.
\]
All other components vanish. Lowering the output index with the Euclidean
metric gives a fully alternating tensor, not merely an arbitrary
vector-valued 2-form:
\[
\boxed{H=e^{012}-e^{345}.}
\]
Thus the 3-form used in T386.10 is derived from the explicit coframe.
The audit checks this on every base point and all 15 direction pairs.
There are 96 nonzero-torsion squares and 144 zero-torsion squares.

For general \(\tau\), \(H_\tau=\tau H\).

## 2. Local exterior-fibre action

Let
\[
\mathscr S=\Lambda^*(\mathbb R^6)^*,\qquad \dim\mathscr S=64,
\]
and define
\[
K_T=\varepsilon(H)+\varepsilon(H)^*.
\]
The signed exterior lift \(S_\Lambda\) of the block swap satisfies
\[
S_\Lambda^2=I,\qquad S_\Lambda^*=S_\Lambda^{-1},
\qquad S_\Lambda H=-H.
\]
Consequently,
\[
K_T^*=K_T,\qquad
S_\Lambda K_TS_\Lambda^{-1}=-K_T.
\]
For \(P_\pm=(I\pm S_\Lambda)/2\),
\[
P_+K_TP_+=P_-K_TP_-=0.
\]
The two fibre parity spaces have dimensions \(32+32\), and each
off-diagonal block has rank 14.

The exact characteristic polynomial is
\[
\boxed{\chi_{K_T}(\lambda)
=\lambda^{36}(\lambda-1)^{12}(\lambda+1)^{12}
(\lambda^2-2)^2.}
\]
In particular,
\[
\operatorname{rank}K_T=28,\quad
\operatorname{tr}(K_T^2)=32,\quad
\dim\ker K_T=36.
\]
The kernel has parity dimensions \(18+18\).

## 3. The cubical cochain Dirac operator

Let \(Q_6\) be the 2-skeleton of the six-cube. Its cellular cochain spaces
have dimensions
\[
\dim C^0=64,\qquad \dim C^1=192,\qquad \dim C^2=240.
\]
With the standard oriented cubical incidence maps \(d_0,d_1\), the exact
audit checks
\[
d_1d_0=0,\qquad \operatorname{rank}d_0=63,\qquad
\operatorname{rank}d_1=129.
\]
Set
\[
\mathcal C=C^0\oplus C^1\oplus C^2,\qquad d=d_0+d_1,
\qquad D_Q=d+d^*.
\]
Let \(\Gamma_C\) act by \((-1)^p\) on \(C^p\). Then
\[
D_Q^*=D_Q,\qquad D_Q\Gamma_C+\Gamma_CD_Q=0,
\qquad D_Q^2=\Delta_Q.
\]
The cellular Hodge dimensions are \((1,0,111)\), so
\[
\dim\ker D_Q=112.
\]

## 4. Algebraic BGN Dirac deformation

On \(\mathcal C\otimes\mathscr S\), define
\[
\boxed{D_\mu=D_Q\otimes I+\mu\,\Gamma_C\otimes K_T.}
\]
Both summands are self-adjoint. The cross terms cancel because
\(\{D_Q,\Gamma_C\}=0\). Therefore
\[
\boxed{D_\mu^2=\Delta_Q\otimes I+
\mu^2 I\otimes K_T^2.}
\]
This is an exact discrete Weitzenböck-type identity for the stated
tensor-product operator. It is not yet the classical geometric
Bochner–Weitzenböck formula of a globally specified Riemann–Cartan
connection: the torsion action is still inserted as a fibre endomorphism
in the deformation, even though its 3-form has now been derived from the
affine coframe.

For \(\mu\ne0\), positivity of both terms gives
\[
\ker D_\mu=\ker D_Q\otimes\ker K_T,
\]
hence
\[
\boxed{\dim\ker D_\mu=112\cdot36=4032.}
\]
In degree two,
\[
\boxed{\dim\ker(D_\mu|_{H^2})=111\cdot36=3996.}
\]
These are dimensions of the deformed Dirac kernel, not new Betti numbers:
the underlying cochain complex and its cohomology are unchanged.

## 5. Exchange parity on the harmonic sector

The cubical block exchange has cellular traces
\[
(\operatorname{tr}S_{C^0},\operatorname{tr}S_{C^1},
\operatorname{tr}S_{C^2})=(8,0,-12).
\]
Its Lefschetz number is \(-4\). Since \(H^0\) has trace \(+1\) and
\(H^1=0\), its trace on \(H^2\) is \(-5\). With
\(\dim H^2=111\), this gives
\[
\dim H^2_+=53,\qquad \dim H^2_-=58.
\]
The local torsion kernel has parity dimensions \(18+18\). For the
diagonal total exchange \(S_Q\otimes S_\Lambda\), the degree-two kernel
therefore has
\[
\dim(\ker D_\mu|_{H^2})_+
=53\cdot18+58\cdot18=1998,
\]
\[
\dim(\ker D_\mu|_{H^2})_-
=53\cdot18+58\cdot18=1998.
\]
Moreover, the exchange sends the deformation parameter to its negative:
\[
(S_Q\otimes S_\Lambda)D_\mu(S_Q\otimes S_\Lambda)^{-1}
=D_{-\mu}.
\]

## 6. Exact audit and reproducibility

Run:
\[
\texttt{python scripts/audits/q6\_bgn\_global\_dirac.py}
\]
The script uses SymPy for exact integer/rational matrix calculations. It
constructs the cellular incidence matrices, signed block-exchange maps,
affine plaquette torsion, exterior multiplication operator, and verifies:
- all 240 plaquette torsions and the derived alternating 3-form;
- \(d_1d_0=0\), incidence ranks, and exchange equivariance;
- the exact characteristic polynomial, rank and parity blocks of \(K_T\);
- the cochain-grading anticommutation for \(D_Q\);
- the Lefschetz traces and the \(53+58\) harmonic parity split;
- the resulting kernel dimensions \(4032\), \(3996\), and \(1998+1998\).

The tensor-product square identity is a structural consequence of the
verified anticommutation and self-adjointness, so no dense
\(31744\times31744\) matrix is formed.

## 7. Relationship to the earlier T386 chain

- **T386.5:** numerical BGTD calibration on the regular heptagonal
  bipyramid; its curved covariant operators do not form a cochain complex.
- **T386.6:** exact Hodge/Lefschetz audit for the original rank-one B7
  sheaf and the Q6 \(53+58\) split.
- **T386.7:** exact, nonlocal, exchange-equivariant chain map from B7 to Q6.
- **T386.8:** abstract exchange-parity selection rules.
- **T386.9:** exact affine-teleparallel Q6 coframe and plaquette torsion.
- **T386.10:** local exterior-fibre action of the derived torsion 3-form.
- **T386.11:** global tensor-product Dirac deformation and exact
  Weitzenböck-type square.

These are compatible layers, not a single already-proved geometric
identification. In particular, T386.7 remains nonlocal and does not
intertwine Hodge Laplacians; the B7 sheaf cohomology remains \((1,0,1)\).

## 8. Open geometric programme

The following steps remain open:
1. define a global coefficient bundle with edge parallel transports induced
   by the affine Cartan data, not merely the identity rotational
   representation;
2. define the corresponding covariant exterior derivative and its adjoint;
3. derive the torsion endomorphism from that connection and compute all
   derivative-of-torsion and curvature terms in the square;
4. compare the resulting geometric correction with \(K_T^2\) and identify
   any additional terms;
5. construct a local geometric map relating the B7 sheaf model to the Q6
   coefficient system;
6. only afterwards connect the exchange channels to binocular disparity
   and Panum's fusion limit.

**Epistemic status:** **EXACT_CERTIFICATE** for the finite coframe,
exterior-algebra, cubical-incidence, parity and tensor-product Dirac
identities; **PROVED within the algebraic model** for the displayed
Weitzenböck-type square and kernel dimensions; **OPEN** for the global
Cartan-covariant Dirac derivation and the binocular interpretation.
