# T210 — Exact Rational Certification of the Relative Throat Class

Script: `scripts/audit_q6_t210_exact_cert.py`
Data: `audits/Q6_T210_EXACT.json`

## Item 1 — EXACT certificate (upgrades T206-W)

Integer relative coboundary `D = delta_1^rel` (165x96,
entries 0,+-1) and augmented matrix `[D | alpha_W]`.
sympy exact rational rref:

```
rank_Q(D)              = 74
rank_Q([D | alpha_W])  = 75
last pivot column      = alpha_W  ->  alpha_W NOT in im D / Q
```

This is an exact mathematical certificate, independent of
floating-point tolerance: the relative throat class is
nontrivial over Q, hence over R.  Independently checkable
by recomputing ranks of the integer matrices.

Partial answers to follow-up items:

- Item 3 (Lefschetz): full cubical complex of I^6 is a
  6-ball -> contractible -> absolute Lefschetz vacuous.
  Skeleton K2: b=(1,0,111).  Candidate L must live on a
  relative/extended complex; cubic intersection J (T204)
  vanished on ker d3.  OPEN.
- Item 4 (V6 uniqueness): singular gap sv6/sv7 ~ 5e-15 —
  the six-dimensional channel is an EXACTLY isolated
  subspace of T@V11, consistent with a symmetry-determined
  isotypic component.  Full determination requires the G0
  character table.  OPEN but strongly indicated.
