# T386.19 — Exchange covariance between opposite torsion backgrounds

## Question

T386.18 established the signed exterior-fibre relation under block exchange,
but the fixed-background Dirac commutator is nonzero. The appropriate covariance
law may exchange the background itself:

\[
J D(+\tau)J^{-1}=D(-\tau).
\]

## Construction

The audit rebuilds the local exterior transports from the T386.14 coframe twice.
The negative background reverses only the position-dependent coframe perturbation,
leaving the coordinate edge basis term unchanged. It then tests the local transport
law
\[
S W_k(+\tau)S^{-1}=W_{\sigma(k)}(-\tau)
\]
and assembles both global cellular Dirac operators using the same cell ordering,
orientation conventions, and degree-grouped exterior basis as T386.18.

## Classification

- NUMERIC_SPARSE: local transport covariance and global two-background Dirac covariance.
- OPEN: exact symbolic proof of the global covariance law, exact kernel, full spectrum,
  and any smooth-limit interpretation.
- Not claimed: fixed-background symmetry \(J D(+\tau)J^{-1}=D(+\tau)\).

Run:
python scripts/audits/q6_bgn_global_dirac_exchange_covariance.py
