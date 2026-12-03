# Q6 cubical 3+1 pairing and induced link covector

## Purpose

The Cartan-side object is a bivector-valued primal 3-cochain
\[
C=D_A(E\wedge_h E)\in C^3(Q_6;\Lambda^2\mathbb R^{1,3}).
\]
A left-trivialized link variation is a primal 1-cochain with values in
\(\mathfrak{sl}(2,\mathbb C)\). Their degrees are complementary in a
4-cell. This document declares an explicit finite-dimensional pairing
rather than identifying the two cochains pointwise.

## Pairing convention

For each oriented coordinate 4-cell with sorted free directions
\((i_1,i_2,i_3,i_4)\), average over its 24 permutations. For a permutation
\((a,b,c,d)\), pair the 3-face based at the lower corner and spanned by
\((a,b,c)\) with the positive \(d\)-edge based at the opposite
3-corner. Transport the edge generator back to the 4-cell base along the
ordered path \((a,b,c)\), include the permutation sign, and multiply by
\(1/24\).

The Lorentz contraction is
\[
B^{ab}\Omega_{ab}
=\sum_{a,b}\eta_a B^{ab}\Omega^a{}_b,
\qquad \eta=(-1,1,1,1),
\]
where \(\Omega^a{}_b\) is the vector representation of the
\(\mathfrak{sl}(2,\mathbb C)\) variation. The resulting bilinear functional
is
\[
\mathcal P_4(C,\delta A)
=\sum_{\sigma^4}\frac1{24}
\sum_{\pi\in S_4}\operatorname{sgn}(\pi)
\left\langle C_{\sigma^3_\pi},
\operatorname{Ad}_{P_\pi}(\delta A_{e_\pi})\right\rangle_{\rm Lor}.
\]
Its finite-dimensional transpose gives an edge covector in a declared
six-generator basis.

## Boundary bookkeeping

The function `four_cell_boundary_faces` returns the eight oriented
3-faces of a coordinate 4-cell with alternating cubical signs.
`boundary_3_chain` sums these incidences over a selected 4-chain and
cancels internal faces. This supplies explicit boundary incidence data
for a future Stokes/integration-by-parts identity.

## Established

- A specified, executable cubical 3+1 pairing.
- A Lorentz-invariant bivector/Lie-algebra contraction.
- An induced edge covector obtained by exact finite-dimensional
  transposition in a declared basis.
- Explicit oriented 4-cell boundary incidence.

## Not established

This is a chosen symmetrized cubical cup-type convention. It has not been
proved to be the unique Whitney wedge pairing or to satisfy a covariant
graded Leibniz rule. Curvature/transport effects mean an ordinary cochain
Stokes formula cannot simply be assumed.

No equality is asserted between this induced edge covector and the
analytic gradient of the existing one-point, truncated-log Palatini
functional. Establishing that equality requires varying an action built
from this same pairing, including link-transport variations, and deriving
the explicit boundary contribution. This module supplies the pairing and
boundary incidence but does not claim that final integration-by-parts
theorem.

## Reproducibility

Run:
`python -m unittest tests.test_rgs_q6_cubical_cartan_4d_pairing -v`

Tests cover boundary incidence, linearity, transpose reconstruction, and
Lorentz invariance of the bivector/Lie-algebra pairing.
