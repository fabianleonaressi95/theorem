# Q6 Whitney edge-star orbit criterion

## Definitions

Fix one oriented original edge of the unit six-cube Q6 and refine each coordinate interval into n equal pieces. Reflection along the edge identifies the edge-interior parameters k/n and (n-k)/n. It is therefore enough to test

\[
1\le k\le \lfloor n/2\rfloor.
\]

Let B be the integer-scaled coarse weighted-divergence matrix, and let A_{n,k} be the integer-scaled fine weighted-divergence row associated with the fine vertex at edge coordinate k/n. Let S_3 be the radius-three coarse graph star used by the audit, with |S_3|=62. Write B_{S_3} for the restriction to those 62 coarse rows.

The local inclusion criterion is the exact rational rank identity

\[
A_{n,k}\in\operatorname{row}_{\mathbb Q}(B_{S_3})
\quad\Longleftrightarrow\quad
\operatorname{rank}_{\mathbb Q}(B_{S_3})
=
\operatorname{rank}_{\mathbb Q}
\begin{pmatrix}B_{S_3}\\ A_{n,k}\end{pmatrix}.
\]

The implementation uses integer-scaled matrices and exact rational rank, not floating-point tolerances. Q6 hyperoctahedral symmetry transports the representative-edge result to every original edge.

## Finite-range theorem (certified)

For every integer n with 2 ≤ n ≤ 8 and every representative reflection orbit 1 ≤ k ≤ floor(n/2),

\[
\boxed{
A_{n,k}\in\operatorname{row}_{\mathbb Q}(B_{S_3})
\quad\Longleftrightarrow\quad
2k=n.
}
\]

Equivalently, among the tested edge-interior strata, exact local inclusion occurs only at the geometric midpoint, which exists only for even n.

The exact ranks are:

| n | k values tested | rank(B_S3) | rank([B_S3; A_n,k]) |
|---:|---|---:|---|
| 2 | 1 | 62 | 62 |
| 3 | 1 | 62 | 63 |
| 4 | 1, 2 | 62 | 63, 62 |
| 5 | 1, 2 | 62 | 63, 63 |
| 6 | 1, 2, 3 | 62 | 63, 63, 62 |
| 7 | 1, 2, 3 | 62 | 63, 63, 63 |
| 8 | 1, 2, 3, 4 | 62 | 63, 63, 63, 62 |

For each n=2,...,8, the face-interior flux rows also vanish exactly in the integer-scaled fine matrix. The number of such rows is respectively 240, 960, 2160, 3840, 6000, 8640, and 11760.

## Dual obstruction certificates (exact)

For every tested non-midpoint orbit (that is, every case with rank excess one), the audit now emits an explicit primitive integer vector

[
z_{n,k}inmathbb Z^{192}subsetmathbb Q^{192}
]

satisfying

[
B_{S_3}z_{n,k}=0,
qquad
A_{n,k}z_{n,k}
e0.
]

This is the dual certificate of non-inclusion: the row-space identity would force every vector in the right kernel of (B_{S_3}) to be annihilated by (A_{n,k}). The emitted sparse vector is normalized by clearing rational denominators and dividing by the gcd of its entries. Both equalities/inequalities are checked exactly with integer arithmetic; the floating-point QR procedure used elsewhere only selects candidate columns and is not involved in this separator certificate.

For midpoint orbits, the separator field is null because the exact row-space inclusion holds. The test suite verifies, for each orbit through n=8, that every non-midpoint separator has length 192, is annihilated by all 62 local rows, and has nonzero pairing with the target fine row.

## A universal sparse separator candidate

Across the exact sweep, the same primitive vector separates every non-midpoint orbit:

[
z_*=-e_0+e_5-e_{10}+e_{112}inmathbb Z^{192}.
]

The indices refer to the fixed global ordering of the 192 coarse edge degrees of freedom used by the Q6 mesh builder. For each tested (n=2,ldots,8) and each non-midpoint representative (1le klelfloor n/2
floor) with (2k\ne n), the audit verifies exactly

[
B_{S_3}z_*=0,qquad A_{n,k}z_*=6(n-2k).
]

Thus the same four-entry vector gives all 12 non-midpoint obstructions in the tested range, with a pairing that is linear in the signed distance from the midpoint. The test suite now asserts the four exact entries and the formula (6(n-2k)), not merely existence of some nullspace vector.

**Epistemic boundary.** The identity above is an exact finite-range observation for (2\le n\le8). Its extension to every integer (n\ge2) is a conjectural uniform-separator lemma until the local row formula is derived symbolically for arbitrary (n,k). In particular, the sweep does not by itself establish continuum convergence.

## General conjecture

The finite-range result suggests the all-refinement statement

\[
\forall n\ge2,\quad
A_{n,k}\in\operatorname{row}_{\mathbb Q}(B_{S_3})
\quad\Longleftrightarrow\quad
2k=n,
\qquad 1\le k\le\lfloor n/2\rfloor.
\]

This is **CONJECTURE**, not yet a theorem for arbitrary n. The current exact computation certifies n≤8 only. A proof for all n would require an n-uniform symbolic description of the edge-star row space or a closed formula for a separating rational functional for every non-midpoint k/n.

## Scope

This is a finite-dimensional, local row-space statement for the specified cubical Whitney mass matrices and radius-three support. It does not establish continuum Maxwell convergence, convergence of Hodge spectra, or a refinement theorem for arbitrary meshes.
