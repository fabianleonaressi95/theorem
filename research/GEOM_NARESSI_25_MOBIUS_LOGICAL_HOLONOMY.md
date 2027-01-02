# GEOM-NARESSI-25 — Möbiuson defect holonomy on the Q6 logical doublet

**Parent:** GEOM-NARESSI-24 / PR #2030  
**Status:** exact representation-theoretic classification; physical/logical coupling OPEN.  
**No merge; no modification of PRs #2012, #2013, or #2014.**

## 1. Input certificates kept separate

The Q6 defect certificate in PR #2014 specifies a cubical 2-complex with 64 vertices, 192 edges and 240 square faces; it removes the five non-flat squares incident to a chosen defect edge and exhibits a six-edge cycle with Wilson sign -1. It also reports that the defect complement has H1(F2) = F2 and that the associated Z2 double cover is connected.

The SU(3) logical-fibre certificate in PR #2013 specifies, on the selected slice x4=0, an SU(2)23 defining doublet with logical operators
`X_M=-2T_{23,x}`, `Z_M=-2T_{23,z}`.
The x4=1 rank-two fibre is instead a pair of singlets. Full SU(3) mixes the x4 fibres, so it is not a gate confined to a fixed logical fibre.

These two certificates do **not** by themselves provide a common transport representation or an intertwiner. In particular, a Wilson sign on the Q6 defect complement is not automatically a 2x2 logical gate.

## 2. Exact classification of possible logical lifts

Let `L ≅ C²` be the x4=0 logical doublet. A Z2 defect loop gives a group element `g` with `g²=1`. Any complex-linear representation on L therefore has a matrix `U` satisfying
[
U^2=I_2.
]
Over characteristic zero, the polynomial `t²-1` has distinct roots, so U is diagonalizable and its conjugacy class is one of
[
+I_2,qquad -I_2,qquad operatorname{diag}(1,-1).
]
(The last class includes any conjugate reflection with one +1 and one -1 eigenvalue.) This is an exhaustive classification; it does not select one of the three.

If the Q6 defect line acts as a **scalar real sign** on the entire logical doublet, the induced lift is forced to be
[
U_{m line}=-I_2
]
for the nontrivial Wilson loop. In that conditional tensor-product model,
[
U_{m line}X_MU_{m line}^{-1}=X_M,qquad
U_{m line}Z_MU_{m line}^{-1}=Z_M.
]
Thus the Wilson -1 is a global phase on the doublet, not a logical Pauli flip and not a nontrivial Bloch-sphere rotation.

There is a stronger conditional uniqueness statement. If the defect holonomy commutes with the full irreducible SU(2)23 action on L, Schur's lemma gives U=λI. Combining U²=I gives λ=±1. If, in addition, the line-bundle character is the nontrivial one and the coupling is the scalar tensor-product coupling, λ=-1. This is the only route here that selects -I without choosing a basis inside L.

If the defect holonomy is only required to preserve L, but is **not** required to commute with SU(2)23, the third conjugacy class remains possible. For the representative U=Z, one has
[
ZX_MZ^{-1}=-X_M,qquad ZZ_MZ^{-1}=Z_M.
]
Consequently the same Z2 Wilson sign can correspond to inequivalent logical actions unless an equivariance/coupling condition is supplied.

## 3. What the current certificates prove — and do not prove

- **EXACT_CERTIFICATE (PR #2014 input):** nontrivial Z2 Wilson sign on the specified six-edge cycle in the defect complement; connected double cover; defect-complement H1(F2)=F2, as reported by that certificate.
- **PROVED:** every complex 2D representation of this Z2 generator is one of the three conjugacy classes above.
- **PROVED, conditional:** if the defect line acts by its scalar character on L, its nontrivial holonomy is -I2 and fixes both logical Pauli observables by conjugation.
- **PROVED, conditional:** if the logical doublet representation is irreducible and the defect holonomy commutes with SU(2)23, Schur's lemma restricts it to ±I2.
- **OPEN:** whether the actual Q6 defect transport preserves the x4=0 logical subspace; whether it acts as a scalar line character or as a non-scalar involution; whether it commutes with SU(2)23; and whether a director/Pin/Spin intertwiner identifies this loop with the nematic Möbiuson.
- **Not claimed:** a protected logical gate, a physical Majorana zero mode, a canonical Pin lift, or a Möbiuson energy/stability result.

## 4. Minimal missing datum

To select the actual logical holonomy, construct an explicit transport operator `T_Q(ell)` on the same Q6 state space used by the SU(2)23 doublet and the code projector P. Then verify, in this order:
1. `T_Q(ell)^2=I` and `[T_Q(ell),P]=0` (code/fibre preservation);
2. the restriction `U=T_Q(ell)|_L` is actually defined;
3. either `[U, rho_23(g)]=0` for all `g∈SU(2)23`, or explicitly compute the non-scalar U;
4. `UX_MU^{-1}` and `UZ_MU^{-1}`;
5. an explicit intertwiner from the Q6 transport to the director double cover / Pin or Spin module.

The PR #2014 Wilson loop supplies only the Z2 character. The PR #2013 logical fibre supplies only the SU(2)23 doublet. The common operator in steps 1–3 is the missing bridge. Until it is constructed, the actual logical holonomy remains **OPEN**.

## 5. Reproducible exact check

`scripts/audit_geom_naressi_25_mobius_logical_holonomy.py` and its regression test verify the exhaustive involution classification representatives and the Pauli conjugation identities using exact integer matrices. This is an algebraic consistency certificate for the classification, not a substitute for the missing Q6-to-logical intertwiner.
