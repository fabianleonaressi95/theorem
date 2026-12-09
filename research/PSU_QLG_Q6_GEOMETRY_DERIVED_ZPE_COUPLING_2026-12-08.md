# PSU–QLG–Q6: geometry-derived ZPE coupling
**Date:** 2026-12-08  
**Status:** exact gauge-covariant construction conditional on supplied SU(2) data; physical derivation of the interface law remains open.

## 1. Objective

Replace the scalar phenomenological face spring \(\kappa I\) in the two-face
oscillator model with a positive semidefinite matrix computed from (i) the
relative spin connection around Q6 edges and (ii) the mismatch of the two
induced edge lengths.

The code accepts 64 vertex embeddings, 192 oriented Q6 edges, SU(2) edge
transports on both faces, and a sitewise relative spin-frame identification.
The supplied edge list must be the canonical Q6 one in a production run; the
unit tests use a synthetic 192-edge graph only to test the matrix machinery.

## 2. Gauge-covariant relative loop

For an oriented edge \(e=(i,j)\), let \(U^{\pm}_{ij}\) transport spinors
from \(j\) to \(i\) on each face. Let \(S_i\in SU(2)\) identify the
minus-face spin frame with the plus-face spin frame at vertex \(i\).
Define the closed relative loop based at plus vertex \(i\):
\[
W_{ij}=U^+_{i\leftarrow j}\,S_j\,
       U^-_{j\leftarrow i}\,S_i^{-1}
=U^+_{ij}S_j(U^-_{ij})^\dagger S_i^\dagger.
\]
Under independent local gauge transformations
\[
U^s_{ij}\mapsto g_i^s U^s_{ij}(g_j^s)^\dagger,
\qquad
S_i\mapsto g_i^+S_i(g_i^-)^\dagger,
\]
the loop transforms by conjugation:
\[
W_{ij}\mapsto g_i^+W_{ij}(g_i^+)^\dagger.
\]
Consequently \(\operatorname{Tr}W_{ij}\) and its SU(2) conjugacy angle
\[
\theta_{ij}=2\arccos\left(\frac12\operatorname{Tr}W_{ij}\right)
\in[0,2\pi]
\]
are gauge invariant. The signed trace retains the central SU(2) distinction
between \(+I\) and \(-I\), rather than quotienting it away.

**Representation boundary:** \(S_i\) is the residual orientation-preserving
spin-frame identification in a common time-gauge SU(2) description. It is
not the orientation-reversing Pin element from the face-normal flip. The
geometric normal reversal must be handled separately using the Pin/relative
frame construction. The present code does not yet compose a general
Spin(1,3) connection with the Pin transition.

## 3. Geometric edge strain

For embeddings \(X_\pm:V\to\mathbb R^3\), define
\[
\ell^\pm_{ij}=|X_\pm(i)-X_\pm(j)|,
\qquad
\epsilon_{ij}=\frac{\ell^+_{ij}-\ell^-_{ij}}
{(\ell^+_{ij}+\ell^-_{ij})/2}.
\]
This is a dimensionless measure of mismatch of the two induced edge metrics
in the declared common vertex identification. It is not a full comparison
of Lorentzian induced metrics or extrinsic curvature.

## 4. Positive coupling operator

Choose a positive scale \(\lambda_{\rm ZPE}\), with units of frequency
squared in mass-normalized oscillator coordinates, and set
\[
w_{ij}=\lambda_{\rm ZPE}(\theta_{ij}^2+\epsilon_{ij}^2).
\]
Let \(B\in\mathbb R^{192\times64}\) be the oriented incidence matrix of
the supplied Q6 edge list. Then
\[
\boxed{C_{\rm geom}=B^T\operatorname{diag}(w)B\succeq0.}
\]
Positivity is exact because
\[
x^TC_{\rm geom}x=\sum_{(ij)}w_{ij}(x_i-x_j)^2\geq0.
\]
This construction is a graph-Laplacian stiffness. It annihilates the constant
mode on each connected component; it is not a full-rank local spring. If the
two face embeddings and relative connection coincide, \(C_{\rm geom}=0\).

## 5. ZPE and entanglement with matrix coupling

For 64 modes per face, let \(D=\operatorname{diag}(\omega_A^2)\) and
\[
K_{\rm geom}=\begin{pmatrix}
D+C_{\rm geom}&-C_{\rm geom}\\
-C_{\rm geom}&D+C_{\rm geom}
\end{pmatrix}.
\]
The finite-mode vacuum energy is
\[
E_0^{\rm geom}=\frac{\hbar}{2}
\operatorname{Tr}\sqrt{K_{\rm geom}},
\qquad
\Delta E_0=E_0^{\rm geom}-\hbar\sum_A\omega_A.
\]
The Gaussian ground-state covariance is
\[
Q=\frac{\hbar}{2}K_{\rm geom}^{-1/2},\qquad
P=\frac{\hbar}{2}K_{\rm geom}^{1/2}.
\]
Restricting to one face and computing its symplectic eigenvalues yields the
Gaussian face entropy. The implementation exposes both the energy and
entropy, with no truncation of the 1+7+7+49 basis.

## 6. What this establishes — and what it does not

**Established mathematically:** for supplied valid SU(2) links, site
identifications and embeddings, the relative loop traces are invariant
under independent local SU(2) gauge transformations; the resulting
\(C_{\rm geom}\) is symmetric positive semidefinite; it can be inserted
into the finite 128-mode ZPE and Gaussian entropy calculation.

**Not yet established:** derivation of \(\lambda_{\rm ZPE}\) from the PSU
action; derivation of SU(2) links from a solved QLG field equation; a
gauge-covariant Spin(1,3)-Pin interface; continuum/refinement convergence;
the relation of this graph stiffness to a physical vacuum stress tensor;
renormalization or gravitational backreaction; an ER=EPR theorem.

In particular, the ZPE shift and entropy are both computed from the same
effective matrix. Their correlation is a property of this Gaussian model,
not independent evidence for ER=EPR.

## 7. Next physical gates

1. Feed the canonical Q6 edge ordering and the connection-derived links from
   the QLG sampling/Dirac pipeline, after an explicit common time gauge.
2. Derive or calibrate \(\lambda_{\rm ZPE}\) from the PSU action or a
   controlled effective-field-theory matching condition; do not fit it to
   the desired Planck energy.
3. Replace edge-length strain by the full induced Lorentzian metric and
   include extrinsic-curvature/normal-bundle data without double-counting
   gauge.
4. Compose the Spin transport with the independently derived Pin face
   transition, then prove invariance under the full allowed frame-gauge group.
5. Study spectral and entropy convergence under Q6 refinement and only then
   formulate a renormalized vacuum stress tensor/backreaction problem.


## 8. Connection to the existing QLG Dirac-link pipeline

An end-to-end adapter, `q6_geometry_coupling_from_lorentz_connection`,
now obtains the canonical 192-edge ordering from
`build_q6_cochain_complex()`, calls
`derive_q6_spin_links_from_lorentz_connection()` from
`q6_two_sheet_dirac.py`, and passes those two face link arrays into the
relative-loop construction. Thus the intended data path is now explicit:
[
\omega^{\pm}_{ab\mu}(x_{ij}^{mid})
\longrightarrow A^{\pm i}_{\mu}
\longrightarrow U^{\pm}_{i\leftarrow j}
\longrightarrow W_{ij}
\longrightarrow C_{geom}
\longrightarrow K_{geom}
\longrightarrow (E_{ZPE},S_{ent}).
]
The connection sampler must preserve exactly the canonical edge ordering
and midpoint convention. The adapter still inherits the assumptions of the
time-gauge Ashtekar–Barbero reduction and midpoint quadrature; it does not
solve the QLG connection equation or supply the independent Einstein–Cartan
or Weitzenböck connection automatically.
