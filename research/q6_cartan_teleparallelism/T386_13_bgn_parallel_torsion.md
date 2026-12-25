# T386.13 — Parallel BGN torsion and curvature-corrected covariant Dirac

## 1. Main result

For the metric-compatible Cartan lift of T386.12, the torsion 3-form
\[
H=e^{012}-e^{345}
\]
is parallel. The connection generators lie in
\[
\mathfrak{so}(3)_L\oplus\mathfrak{so}(3)_R,
\]
and each of the two volume forms is invariant under its corresponding
\(SO(3)\) block.

Let
\[
K_T=\varepsilon(H)+\varepsilon(H)^*
\]
on \(\mathscr S=\Lambda^*(\mathbb R^6)^*\). The exact audit verifies
\[
[\rho(\Omega_k),K_T]=0,\qquad
[\Lambda^*U_k,K_T]=0,\quad k=0,\ldots,5.
\]
Thus \(K_T\) is parallel for both the infinitesimal Cartan connection and
its rational Cayley edge transports.

The exact local data remain
\[
K_T^*=K_T,\quad \operatorname{rank}K_T=28,\quad
\operatorname{tr}(K_T^2)=32.
\]
The block exchange is odd:
\[
S_\Lambda K_TS_\Lambda^{-1}=-K_T.
\]

## 2. Global covariant cochains

At each Q6 cell attach the coefficient fibre \(\mathscr S\), and use the
induced exterior transports \(\mathcal U_k=\Lambda^*U_k\) on positive
edges. Define the covariant cellular coboundary by parallel-transported
oriented incidence sums. Its face composition is the curvature defect
computed in T386.12, so this is not a cochain complex:
\[
(d^\nabla)^2\ne0
\]
on 96 plaquettes. The induced exterior curvature defect has rank 32 on
each curved direction pair and vanishes on the nine mixed pairs.

Let
\[
D_\nabla=d^\nabla+(d^\nabla)^*
\]
on the full cellular grading \(C^0\oplus C^1\oplus C^2\), and let
\(\Gamma_C|_{C^p}=(-1)^pI\). Since \(D_\nabla\) changes cellular degree
by one,
\[
D_\nabla\Gamma_C+\Gamma_CD_\nabla=0.
\]
Since every edge transport commutes with \(K_T\), the global torsion
endomorphism is parallel and commutes with \(D_\nabla\).

## 3. Curvature-corrected BGN Dirac deformation

Define
\[
\boxed{
\mathscr D_{\nabla,\mu}
=D_\nabla+\mu\,\Gamma_C\otimes K_T.
}
\]
The mixed terms cancel:
\[
D_\nabla(\Gamma_CK_T)+(\Gamma_CK_T)D_\nabla=0.
\]
Therefore
\[
\boxed{
\mathscr D_{\nabla,\mu}^{\,2}
=D_\nabla^2+\mu^2K_T^2.
}
\]
Now separate the square of the covariant Dirac:
\[
D_\nabla^2
=\underbrace{d^\nabla(d^\nabla)^*
+(d^\nabla)^*d^\nabla}_{\Delta_\nabla}
+\underbrace{(d^\nabla)^2+((d^\nabla)^*)^2}_{\mathcal R_{\rm curv}}.
\]
Consequently,
\[
\boxed{
\mathscr D_{\nabla,\mu}^{\,2}
=\Delta_\nabla+\mathcal R_{\rm curv}+\mu^2K_T^2.
}
\]
Here \(\mathcal R_{\rm curv}\) is not discarded: it is nonzero on the
96 curved plaquettes and couples cellular degrees zero and two in the
truncated 2-skeleton. The torsion potential and curvature correction are
different operators; their local ranks are 28 and 32, respectively.

This is an exact curvature-corrected **discrete Weitzenböck-type identity**
for the specified covariant operator. It is not yet a theorem identifying
the operator with the classical smooth Riemann-Cartan Dirac operator.

## 4. Exchange symmetry

The exchange of the two coordinate blocks satisfies
\[
S_\Lambda K_TS_\Lambda^{-1}=-K_T,
\qquad
S_\Lambda\mathcal U_kS_\Lambda^{-1}
=\mathcal U_{k+3}^{-1}.
\]
Thus the torsion deformation parameter changes sign under exchange,
while the connection transports transform by inverse transport in the
opposite block.

## 5. Exact audit

Run:
\[
\texttt{python scripts/audits/q6_bgn_parallel_torsion.py}
\]
The SymPy audit checks:
- derivation of the alternating \(H\) from all T386.9 plaquettes;
- skew-adjoint connection generators;
- exact commutation of \(K_T\) with all infinitesimal generators and
  all six induced exterior edge transports;
- rank and trace of \(K_T\);
- 96 curved and 144 flat squares, with exterior curvature rank 32;
- exchange-oddness of \(K_T\) and exchange covariance of the transports.

The vanishing mixed term in the deformed Dirac square follows from the
verified parallelism and the cellular grading anticommutation.

## 6. Scope and open problems

- **EXACT_CERTIFICATE:** \(K_T\) is parallel for the finite Cartan lift;
  all stated ranks, commutators and exchange identities.
- **PROVED within the discrete operator model:** the displayed
  curvature-corrected square identity.
- **OPEN:** full global matrix spectrum and kernel of
  \(\mathscr D_{\nabla,\mu}\).
- **OPEN:** identification of this metric Cartan lift with the original
  T386.9 teleparallel gauge.
- **OPEN:** comparison with the original B7 rank-one sheaf and its
  Hodge Laplacians.
- **OPEN:** smooth-limit comparison with the classical
  Bochner-Weitzenböck formula and the binocular interpretation.

The kernel dimensions \(4032\) and \(3996\) from T386.11 belong to its
flat algebraic tensor-product deformation; they must not be transferred
to this curved covariant operator without a new spectral computation.
