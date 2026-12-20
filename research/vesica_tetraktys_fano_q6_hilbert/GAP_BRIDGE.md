# Fano–Pauli–GAP bridge for Q6

## Main identification

Let (V=\mathbb F_2^3). Its seven nonzero vectors are the points of
(PG(2,2)), and its lines are ({a,b,a+b}).

On (mathcal H_3=(\mathbb C^2)^{\otimes3}), define
(P_x=Z^{x_1}\otimes Z^{x_2}\otimes Z^{x_3}). For
(A\in GL(3,2)), let (U_A|z\rangle=|Az\rangle). Then

[
U_A P_x U_A^{-1}=P_{A^{-T}x}.
]

Thus (GL(3,2)) acts on the seven nonidentity Fano-labelled Pauli-Z
operators by the contragredient action, preserving the seven Fano lines.
For two independent factors, the 64 diagonal Pauli characters on
(mathcal H_6=\mathbb C^{64}) are labelled by
(V\oplus V). Their (GL(3,2)\times GL(3,2)) permutation action has
orbits (1+7+7+49).

The permutation matrices of this action, reduced modulo 2, are precisely
the type of permutation module (R64=\mathbb F_2[X]) studied in
Q6-REP-001. This is the representation-theoretic bridge between the
Hilbert operator model and the GAP module audit.

## Why the 36-dimensional tensor block appears

Let (M_7) be the permutation module on the seven nonzero vectors of
(V), and let (A_6=\ker(\varepsilon)) be its augmentation submodule,
where (arepsilon) sums the seven coordinates. Over (\mathbb F_2),
the constant vector has augmentation (7=1), so

[
M_7=\mathbf1\oplus A_6.
]

The 49-point mixed orbit is the product action, hence its permutation
module is (M_{7,L}\otimes M_{7,R}). Therefore

[
(\mathbf1\oplus A_{6,L})\otimes
(\mathbf1\oplus A_{6,R})
=
\mathbf1\oplus A_{6,L}\oplus A_{6,R}
\oplus(A_{6,L}\otimes A_{6,R}),
]

with dimensions (1+6+6+36=49).

Combining the four orbits gives

[
R64\cong\mathbf1^{\oplus4}
\oplus A_{6,L}^{\oplus2}
\oplus A_{6,R}^{\oplus2}
\oplus(A_{6,L}\otimes A_{6,R}),
]

and therefore the quotient by orbit constants has profile
(6+6+6+6+36=60). This explains the previously observed GAP
decomposition and the 36-dimensional tensor block structurally.

The prior GAP audit further reports that the four 6-dimensional blocks
have composition factors of dimension 3 (eight in total), while the
36-dimensional tensor block has four absolutely irreducible
9-dimensional composition factors. The exact archived 36-by-36
intertwiner is documented in
`research/q6_representation_audit/01_permutation_module_quotient.md`.

## Reproduction

Run:

```bash
python3 scripts/audits/q6_fano_pauli_gap_bridge.py
```

The script independently enumerates (GL(3,2)), verifies its order 168,
checks Fano-line preservation, checks the Pauli conjugation identity,
and verifies the Q6 orbit and tensor-dimension profiles. It does not
rerun MeatAxe or re-derive the archived 36-by-36 intertwiner.

## Epistemic boundary

- **EXACT:** Fano incidence, Pauli conjugation law, group order, Q6 orbit
  sizes, tensor-module dimension identity.
- **RECORDED GAP COMPUTATION:** composition factors and the full-rank
  36-dimensional tensor intertwiner, as documented by the prior user-run
  GAP 4.11.1 session.
- **OPEN:** a fully self-contained, pinned GAP/MeatAxe replay bundle and
  an explicit Hom comparison identifying each of the four 9-dimensional
  factors with the four tensor products of natural/dual 3-dimensional
  factors.
- **NOT CLAIMED:** a derivation of the Fano geometry from the classical
  Euclidean Tetraktys lattice, or a physical derivation from Vesica.
