# T386.23 — Explicit square decomposition of the global BGN Dirac operator

**Status:** `SPARSE_MATRIX_IDENTITY_WITH_EXACT_LOCAL_FIBRE_CERTIFICATE`.

## Objective

Make the square of the global covariant Dirac operator explicit while keeping distinct (i) the cellular composition defect and (ii) the infinitesimal Cartan curvature obtained from group-valued plaquette holonomy.

## Algebraic decomposition

Write the global degree-raising maps as
\[
d_0^\nabla:C^0\to C^1,\qquad d_1^\nabla:C^1\to C^2,
\]
and set \(C=d_1^\nabla d_0^\nabla\). For
\[
D_\nabla=
\begin{pmatrix}
0&(d_0^\nabla)^*&0\\
d_0^\nabla&0&(d_1^\nabla)^*\\
0&d_1^\nabla&0
\end{pmatrix},
\]
direct multiplication gives
\[
D_\nabla^2=
\underbrace{\operatorname{diag}\!\left(
(d_0^\nabla)^*d_0^\nabla,
d_0^\nabla(d_0^\nabla)^*+(d_1^\nabla)^*d_1^\nabla,
d_1^\nabla(d_1^\nabla)^*
\right)}_{\Delta_{\nabla,\mathrm{diag}}}
+
\underbrace{\begin{pmatrix}
0&0&C^*\\
0&0&0\\
C&0&0
\end{pmatrix}}_{\mathcal R_{\mathrm{inc}}}.
\]
No condition \(C=0\) is imposed. In this model \(C\ne0\); it is supported on the same-block plaquettes and is the cellular incidence-composition defect.

Let \(G_T=\operatorname{diag}(K_T,-K_T,K_T)\), with the cellwise repetitions from T386.14. The previously audited anticommutator identity is
\[
D_\nabla G_T+G_TD_\nabla=0.
\]
Consequently, for real \(\mu\),
\[
\boxed{(D_\nabla+\mu G_T)^2
=\Delta_{\nabla,\mathrm{diag}}+\mathcal R_{\mathrm{inc}}+\mu^2G_T^2.}
\]
This is an exact algebraic expansion conditional only on the stated matrix anticommutator; the audit checks it globally for \(\mu=1/2,1\).

## Local torsion-square spectrum

For \(H=e^{012}-e^{345}\) and \(K_T=\varepsilon(H)+\varepsilon(H)^*\), the exact 64-dimensional fibre calculation gives
\[
\operatorname{spec}(K_T^2)=
\{0^{(36)},1^{(24)},2^{(4)}\},
\quad \operatorname{rank}(K_T^2)=28,
\quad \operatorname{tr}(K_T^2)=32.
\]
Equivalently, \(K_T^2(K_T^2-I)(K_T^2-2I)=0\). Since the degree signs in \(G_T\) disappear on squaring, \(G_T^2\) is the cellwise repetition of \(K_T^2\) in degrees 0, 1 and 2.

## Crucial distinction

\(\mathcal R_{\mathrm{inc}}\) is not asserted to be the geometric curvature endomorphism in a smooth Bochner–Weitzenböck formula. T386.22 separately identifies the quadratic Taylor coefficient of the group-valued plaquette holonomy with the infinitesimal Lie-algebra curvature and its exterior lift. The finite incidence defect is not equal or proportional to that infinitesimal lift on active pairs. Thus the safe formula at this stage is the explicit finite-matrix decomposition above, not an unproved continuum identity \(\mathscr D^2=\nabla^*\nabla+\mathcal R_{\mathrm{curv}}+\mu^2K_T^2\).

## Reproducibility

Run:
```bash
python -m pip install sympy scipy numpy
python scripts/audits/q6_bgn_dirac_square_decomposition.py
```

The script verifies the local polynomial identity and multiplicities exactly over SymPy, then checks the 31,744-dimensional sparse global identities. Floating sparse matrix checks are reported as numerical matrix checks, not as exact rational certificates.

## Open

- Derive a geometric identification (if any) between \(\mathcal R_{\mathrm{inc}}\) and a curvature action on the cellular complex.
- Derive a genuine discrete Bochner–Weitzenböck identity with separately identified connection Laplacian and curvature endomorphism.
- Establish exact global spectrum/kernel data and any smooth-limit theorem.
