# T386.17 — Global exchange lift and kernel diagnostics

## Goal

Lift the coordinate block exchange (0,1,2) <-> (3,4,5) to the global
cochain space C0(Q6;Lambda*R6) + C1(Q6;Lambda*R6) + C2(Q6;Lambda*R6),
of dimension 31,744.

The lift combines the induced permutation of vertices, positively oriented
edges, oriented square faces (including the orientation sign), and the signed
exterior-algebra representation on the 64-dimensional fibre.

## Structural checks

The audit constructs the sparse global matrix J and checks J^2=I and
J^T J=I. It also checks the exchange-odd torsion relation J G_T J^T=-G_T.

## Fixed-background symmetry is not assumed

The affine teleparallel construction is exchange-odd: block exchange maps
the +tau background to the -tau background. Thus J need not commute with
the fixed +tau covariant Dirac operator D.

The audit measures ||J D J^T-D||_max. If nonzero, J-even and J-odd
subspaces are not invariant sectors of the fixed-background operator, so a
parity decomposition of its kernel would be invalid. A paired-background
(+tau) direct-sum (-tau) operator is then required for a true parity split.

## Kernel diagnostics

For D (mu=0) and D+G_T (mu=1), compute up to eight smallest-magnitude
Ritz values and residuals. These are numerical diagnostics only. No Ritz
window certifies the exact kernel dimension or multiplicity.

## Epistemic status

- EXACT_CERTIFICATE: involution and orthogonality of J, and exchange-odd
  conjugation of G_T, if the sparse matrix checks pass.
- NUMERIC: commutator norm and low-energy Ritz values/residuals.
- OPEN: exact global kernel, its multiplicity, paired-background parity,
  complete spectrum, and smooth global Bochner-Weitzenbock identity.

Run: python scripts/audits/q6_bgn_global_dirac_exchange_kernel.py
