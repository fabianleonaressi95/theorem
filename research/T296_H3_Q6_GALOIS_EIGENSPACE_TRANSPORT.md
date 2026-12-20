# T296 — Exact Galois transport of H3–Q6 eigenspaces

## Objective

T285 constructs the two three-dimensional Fourier blocks over
\(K=\mathbb Q(\sqrt5)\). T286 identifies their exact base-field spectra,
and T295 certifies the corresponding eigenvectors. T296 tests whether the
nontrivial automorphism
\[
\sigma:K\to K,\qquad \sigma(\sqrt5)=-\sqrt5
\]
transports the matrices and every certified base-field eigenspace from the
\(3\) sector to the \(3'\) sector.

## Exact certificate

For both C2 signs, the audit checks entrywise that
\[
B_{3'}=\sigma(B_3).
\]
For each eigenpair \((\lambda,V_\lambda)\) recorded by T295, it then checks
that every vector \(v\in V_\lambda\) satisfies
\[
(B_{3'}-\sigma(\lambda)I)\,\sigma(v)=0.
\]
Finally, exact rank comparisons verify that the transported vectors are
independent and span the complete target eigenspace recorded by T295. The
reverse transport is checked as well.

All arithmetic is exact in \(\mathbb Q(\sqrt5)\); no floating-point
approximation is used.

## Interpretation limits

This proves an arithmetic correspondence between the two conjugate
representation blocks and their base-field eigenspaces. It does not by itself
identify the two sectors as the same physical channel, establish a PSU or
AntiTwin selection rule, or transport roots/eigenspaces that only exist over
higher-degree splitting fields.

## Epistemic status

| Claim | Status |
|---|---|
| Entrywise Galois conjugacy of the 3 and 3′ Fourier matrices | EXACT_CERTIFICATE |
| Forward and reverse transport of T295 base-field eigenspaces | EXACT_CERTIFICATE |
| Transport of higher-degree roots/eigenspaces | OPEN |
| Canonical physical identification of conjugate sectors | OPEN |
| PSU–AntiTwin selection rule | OPEN |

## Reproduction

    python -m pip install sympy
    python -m audits.t296_h3_q6_galois_eigenspace_transport
    python -m unittest tests.test_t296_h3_q6_galois_eigenspace_transport -v
