# Issue #1588 — Q6 complement-parity projection criterion

**Status:** EXACT_CERTIFICATE for the three known T246 channels; OPEN for Kristall and for the full four-channel spectrum.

## Conjecture tested

The geometric-spectral compatibility conjecture is written schematically as
\[
PA=A_WP,
\]
where \(P\) is a projection onto a reduction space \(W\). For the complement-parity splitting of T256, take
\[
C|s\rangle=|63-s\rangle,\qquad
P=\frac{I+C}{2},\qquad Q=I-P=\frac{I-C}{2}.
\]
On this symmetric model, full parity reduction is equivalent to preservation of the \(C=\pm1\) splitting, i.e. to commutation with \(C\). The one-sided intertwining \(PA=A_WP\) requires the \(Q\to P\) block \(PAQ\) to vanish; for the symmetric channels certified here this is the same parity-preservation condition.

## Exact computation

The audit computes, over \(\mathbb Q\), the \(C\)-even and \(C\)-odd parts
\[
M_{\rm even}=\frac{M+CMC}{2},\qquad
M_{\rm odd}=\frac{M-CMC}{2}.
\]
For the known channels:

- complement \(C\): purely even, \([C,C]=0\);
- Fibonacci potential \(D_F\): even part \(10I\), odd part \(D_F-10I\), so \(D_F\) does **not** commute with \(C\);
- Fano Laplacian \(L_F\): has both even and odd parts, so \(L_F\) does **not** commute with \(C\).

The two odd parts \(D_F-10I\) and \(L_F^{\rm odd}\) are linearly independent over \(\mathbb Q\). Therefore the known part of
\[
A=\alpha D_F+\beta L_F+\gamma L_K+\delta C
\]
has vanishing parity-odd part only when \(\alpha=\beta=0\), unless the still-missing Kristall odd part \(\gamma L_K^{\rm odd}\) supplies an exact cancellation.

## Consequence for the conjecture

The generic four-channel operator does **not** reduce by complement parity: nonzero Fibonacci or Fano coupling mixes the two 32-dimensional parity sectors. This is a counterexample to the unrestricted version of \(PA=A_WP\), not a proof that no other projection \(P\) can work.

A parity-preserving known-sector control is \(10I+\delta C\): it is diagonal in the state basis and commutes with \(C\), but it contains neither the Fibonacci potential nor the Fano graph Laplacian.

## Missing input

Kristall remains \(\texttt{OPEN\_INPUT\_REQUIRED}\). No Q6 cube-control graph is substituted for it. Until a provenance-identified \(64\times64\) Kristall adjacency is supplied, the full operator, its spectrum, and any \(PA=A_WP\) reduction for the complete four-channel system remain OPEN.

## Reproduction

```bash
PYTHONPATH=. python3 -m unittest tests.test_devin1588_q6_parity_projection -v
PYTHONPATH=. python3 scripts/audit_devin1588_q6_parity_projection.py --output reports/DEVIN1588_Q6_PARITY_PROJECTION.json
```
