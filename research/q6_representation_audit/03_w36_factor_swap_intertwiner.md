# T316/Q6 — exact factor-swap intertwiner on the 36D block

## Abstract 36D result

Using the four archived generator matrices for the 36-dimensional representation
W36, solve the twisted intertwining equations over GF(2):
\[
\rho_W(g_i)T=T\rho_W(g_{\sigma(i)}),\qquad \sigma=(1\ 3)(2\ 4).
\]
The exact audit finds:
- dim Hom_G(W36,W36^S) = 1;
- the unique nonzero intertwiner has rank 36;
- its square is the identity;
- after transport through the archived rank-36 tensor intertwiner P,
  \[
  TP=PF_6,
  \]
  where F6(u tensor v)=v tensor u;
- rank(F6-I)=15, so the tensor-flip Jordan type over GF(2) is
  J2^15 plus J1^6.

This is an exact matrix calculation over GF(2), with no floating-point arithmetic.

## Embedded-summand reconstruction added

The PR now includes the reconstruction path:
- `scripts/audits/q6_representation_swap_embedded.g` reruns the pinned GAP
  construction, adjoins the literal permutation (x,y)->(y,x), and constructs
  the quotient using the same invariant basis.
- It aborts unless the first four quotient generator matrices agree with the
  original quotient coordinates.
- It exports the 36-by-60 inclusion basis `B36`, the quotient swap `S_Q`,
  the actual restricted matrix `T_actual`, and the four quotient generators.
- It checks in GAP that `B36*S_Q=T_actual*B36`, that the quotient swap is an
  involution, that it exchanges the two GL(3,2) factors, and that
  `T_actual` is the unique abstract twisted intertwiner.
- `scripts/audits/run_q6_representation_swap_embedded.sh` verifies the
  SHA-256 of the external Peter Webb `reps.g`, runs GAP, and then invokes
  `independent_checker/q6_verify_embedded_swap.py` for an independent
  GF(2) replay of the exported matrices.

## Current epistemic status

The reconstruction code is committed, but the externally maintained
`reps.g` file is not available in this execution environment. The GAP
runner has therefore **not yet been executed**, and no embedded JSON export
has been produced. The embedded-block stability claim remains **OPEN** until
the GAP runner and Python replay both pass.

The abstract 36D intertwiner and tensor-flip identity remain
**EXACT_CERTIFICATE relative to the archived generator matrices and P**.
The actual restriction to the embedded 36D subspace is not yet certified.

## Reproducibility

Existing abstract-block tests:
```sh
python -m unittest discover -s research/q6_representation_audit/independent_checker/tests -v
```

Embedded-block audit (requires GAP 4.11.1 and the externally maintained,
SHA-pinned Peter Webb `reps.g`):
```sh
scripts/audits/run_q6_representation_swap_embedded.sh
```
