# Q6–BGN quotient symmetry: exact C3 action and reflection obstruction

**Status:** exact rational audit. The original S3-equivariant curved-edge-connection claim is withdrawn.

## Quotient

Let
\[
\pi:\mathbb Q^{64}\to\mathbb Q^7,\qquad
O=(\pi,\pi K,\pi K^2,\pi K^3,\pi K^4),\qquad
W=\mathbb Q^{64}/\ker O,
\]
where \(\dim W=21\), and
\[
H=e^{012}-e^{345},\qquad K=\varepsilon(H)+\varepsilon(H)^*.
\]

The diagonal coordinate 3-cycle \(R=(012)\) descends to \(W\). Its exact intertwining identity is
\[
O T_R=M_R O.
\]
Thus the quotient has a certified \(C_3\)-symmetry.

## Reflection obstruction

The proposed odd generator \(S=(01)\) does **not** satisfy the corresponding quotient intertwining identity. The audit computes
\[
D_S=O T_S-M_S O
\]
and certifies that its rational rank is positive. Consequently \(\ker O\) is not invariant under this proposed reflection action, so \(S\) does not induce a map on \(W\).

This invalidates the proposed construction that assigned \(R,S\) to two cube directions and inferred a nontrivial quotient plaquette holonomy. An ambient-state commutator is not a quotient holonomy unless each transport descends to the quotient.

## Proof boundary

| Claim | Status |
|---|---|
| \(\dim W=21\) | **EXACT** |
| The even 3-cycle \(R\) descends to \(W\) | **PROVED by exact intertwining** |
| The odd reflection \(S\) descends to \(W\) | **FALSE for this proposed action** |
| The quotient has the claimed diagonal \(S_3\)-action | **NOT PROVED; obstructed** |
| The proposed non-flat S3 edge connection exists on \(W\) | **WITHDRAWN** |
| A different curved connection on \(W\) can be constructed | **OPEN** |

The valid result is the C3 quotient symmetry together with an exact obstruction to extending it by the chosen reflection. No Kerr, optics, PSU, or experimental identification is claimed.

## Reproducibility

\x60\x60\x60bash
python scripts/audits/q6_bgn_s3_curved_edge_connection.py
python -m unittest tests.test_q6_bgn_s3_curved_edge_connection
\x60\x60\x60

All computations are exact over the integers/rationals.
