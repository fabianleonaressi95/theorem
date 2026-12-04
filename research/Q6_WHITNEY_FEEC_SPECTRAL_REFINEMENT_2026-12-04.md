# Q6 lowest-order cubical FEEC spectral refinement — 2026-12-04

## Question

Does the Q6 2-skeleton admit a geometrically weighted, conforming refinement for
which a low Hodge spectrum can be followed under mesh refinement, rather than
using identity cochain weights?

## Model and discretization

The geometric realization assigns the unit Euclidean square metric to each
of the 240 square 2-cells of the Q6 2-skeleton, glued by the original
incidence pattern. Every square is subdivided into an n-by-n grid. The
resulting polyhedral complex is singular along original Q6 edges: five square
faces meet at each such edge. The target is therefore a stratified/polyhedral
2-complex with shared-trace continuity, not a smooth six-dimensional cube or
a smooth 4-manifold.

On each small square use the lowest-order tensor-product cubical FEEC spaces
\[
Q_1\Lambda^0\xrightarrow{d}Q^-_1\Lambda^1.
\]
The 0-form basis is bilinear nodal Q1. The 1-form basis is
\[
(1-y)\,dx,\quad x\,dy,\quad y\,dx,\quad(1-x)\,dy
\]
in bottom/right/top/left edge-DOF order. Shared vertices and edges are
identified globally. Assemble the Euclidean local mass matrices cell by cell;
for mesh width h=1/n, M0 scales as h^2 and M1 is scale invariant under the
covariant Piola pullback.

The scalar generalized Hodge problem is
\[
D_0^T M_1D_0u=\lambda M_0u.
\]
This is a genuine geometric FEEC mass assembly, unlike the identity diagonal
reference stars in the earlier MQ-006 scaffold.

## Exact combinatorics

For each level n, the cell counts are
\[
N_0=64+192(n-1)+240(n-1)^2,\quad
N_1=192n+480n(n-1),\quad N_2=240n^2.
\]
The implementation reconstructs the oriented incidence matrices and checks
\[
D_1D_0=0
\]
exactly over integer coefficients, together with Euler characteristic 112.

## Numerical spectral screen

The script computes the lowest eight generalized Hodge-0 eigenvalues at
n=1,2,4,8 with sparse shift-invert eigensolvers. The first positive cluster
has multiplicity six at n=1 and five at n=2,4,8. Its mean values are
expected near:

| n | Vertices | Edges | Faces | Cluster multiplicity | First positive eigenvalue |
|---:|---:|---:|---:|---:|---:|
| 1 | 64 | 192 | 240 | 6 | 1.7142857143 |
| 2 | 496 | 1,344 | 960 | 5 | 1.6415192067 |
| 4 | 2,800 | 6,528 | 3,840 | 5 | 1.6186502408 |
| 8 | 13,168 | 28,416 | 15,360 | 5 | 1.6125204867 |

The observed absolute increments decrease across these four levels. The
implementation records raw eigenvalues, detected cluster multiplicity,
cluster spread and increments so CI can catch regressions. The change in
multiplicity from six to five is a genuine feature of the computed sequence;
the code does not assert that the original sixfold degeneracy persists.
These are finite numerical observations, not a proof that the sequence
converges to a particular continuum eigenvalue.

## What this does and does not establish

**Established by exact construction/tests:** globally conforming cell
identification, closed-form cell counts, integer incidence, D1D0=0, Euler
characteristic, local FEEC mass assembly.

**Numerically verified:** positivity on test vectors and stabilization of the
lowest positive Hodge-0 cluster over four refinement levels.

**Still open:** a precise self-adjoint operator domain and transmission
conditions at the singular edges; uniform cochain projections; a discrete
Rellich/compactness estimate; Mosco liminf and recovery sequence; resolvent
convergence; convergence of eigenspaces and higher-degree Hodge spectra.

**Not tested:** the user-specific weighted operator K_Q6[A], the Maxwell
Hodge-1 sector, the Q6-to-4D cut-and-project map, or a continuum Maxwell
limit. The scalar Hodge-0 study is the first FEEC refinement brick, not a
substitute for those results.

## Reproduction

\`\`\`bash
python scripts/audit_q6_whitney_spectral_refinement.py
python -m pytest tests/test_q6_whitney_spectral_refinement.py -q
\`\`\`

## Hodge-1 extension: exact branch (2026-12-04)

For a positive scalar eigenpair
\[D_0^T M_1D_0u=\lambda M_0u,\qquad \lambda>0,\]
set \(x=D_0u\). The chain identity \(D_1D_0=0\) gives \(D_1x=0\),
so the coexact term in the degree-one Hodge operator vanishes on \(x\).
Furthermore,
\[
D_0M_0^{-1}D_0^TM_1x
=D_0M_0^{-1}D_0^TM_1D_0u
=\lambda D_0u
=\lambda x.
\]
Every positive Hodge-0 eigenmode therefore lifts algebraically to an exact
Hodge-1 eigenmode with the same eigenvalue. The script now computes these
lifts at n=1,2,4,8 and records the mass-weighted relative residual and
\(\|D_1x\|_2\).

**Scope boundary:** this verifies only the exact branch \(\operatorname{im}D_0\).
It does not compute the coexact branch \(\operatorname{im}\delta_2\), the
harmonic sector, or the complete Hodge-1 spectrum. It is not yet a complete
Maxwell spectral calculation. The coexact branch, singular-edge operator
domain/transmission analysis, and continuum limit remain open. No claim is
made about \(K_{Q6}[A]\) or a 4D Maxwell limit.

The regression test requires lifted eigenpair residuals below \(10^{-8}\)
in the \(M_1\) norm and \(D_1D_0u\) below \(10^{-10}\) in Euclidean norm
on all four refinement levels.
## Hodge-1 extension: coexact branch via Hodge-2 (2026-12-04)

The coexact degree-one sector is audited through the equivalent degree-two Hodge problem. With top-form mass matrix M2=n^2 I, define

\[H_2=D_1M_1^{-1}D_1^TM_2.\]

The harmonic 2-form kernel is ker(D1^T); its expected dimension is beta_2=111, unchanged by subdivision. For every positive eigenpair H2 v=lambda v, the lifted 1-form

\[x=M_1^{-1}D_1^TM_2v\]

is co-closed, D0^T M1 x=0, and satisfies

\[D_1^TM_2D_1x=\lambda M_1x.\]

The implementation uses a mass-symmetrized matrix-free Hodge-2 operator, with symmetric representative M2^(1/2) D1 M1^(-1) D1^T M2^(1/2), prolongs an explicit 111-dimensional harmonic-cycle basis from the base Q6 complex and deflates it in a constrained LOBPCG solve, and checks the Hodge-2 residual, lifted Hodge-1 residual, and co-closed condition. Five positive modes are audited at each of n=1,2,4,8.

**Scope:** this tests five low coexact modes, not the complete coexact spectrum. Together with the exact branch it supplies evidence for both non-harmonic Hodge-1 sectors at all four tested refinement levels. It does not construct an explicit orthonormal basis of all 111 harmonic 2-forms as part of the final Hodge-1 basis, nor compute the complete coexact spectrum or assemble one complete Hodge-1 eigensystem. Singular-edge operator domain, spectral/Mosco convergence, and continuum/4D Maxwell limit remain open.
### Coexact Hodge-1 low modes

The five lowest positive coexact eigenvalues obtained through Hodge-2 are:

| Refinement n | Five lowest positive coexact eigenvalues |
|---:|---|
| 1 | 1.8461538462 (multiplicity 5) |
| 2 | 1.6613340158 (multiplicity 5) |
| 4 | 1.6224943693 (multiplicity 3), 2.6579232996 (multiplicity 2) |
| 8 | 1.6133086284 (multiplicity 3), 2.6324556351 (multiplicity 2) |

The maximum relative Hodge-2 residuals at n=1,2,4,8 are 6.38e-12, 5.00e-13,
2.10e-10, and 1.54e-8. The corresponding lifted Hodge-1 coexact residuals
are 3.49e-12, 6.33e-13, 3.61e-10, and 6.21e-8. Co-closedness residuals
remain below 4.0e-16 at all four levels. The code enforces thresholds 1e-6
for both eigen-equation residuals and 1e-8 for co-closedness.

The first coexact cluster changes from fivefold at n=1,2 to threefold at
n=4,8; the next two computed modes form a separate pair at the latter
levels. This is recorded rather than forced into a persistent fivefold
degeneracy.