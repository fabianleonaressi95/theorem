# GEOM-NARESSI-06T — Stabilizer representation on the Fano defect homology

**Parent:** PR #2028. **Depends on:** GEOM-NARESSI-06R obstruction and GEOM-NARESSI-06S Fano-equivariant defect family.

## Result

For the fixed Fano line (L={1,2,3}subsetmathbb F_2^3), the 06S incidence complex has
[
dim_{mathbb F_2}H_1(K_L;mathbb F_2)=3.
]
The line stabilizer
[
P_L=operatorname{Stab}_{GL(3,2)}(L),qquad |P_L|=24,
]
acts on this homology. The exact bit-packed chain audit computes the image of the induced representation:
[
oxed{operatorname{im}ho_Lsimeq S_3subset GL(3,2),quad |operatorname{im}ho_L|=6.}
]
The right-channel (GL(3,2)) action is included in the computation and acts trivially on this (H_1) representation.

## Distinguished Wilson class

Let (ell_L) be the Fano triangle in the right-channel fibre (y=0). Its homology coordinate in the audit's canonical quotient basis is
[
[ell_L]=(1,1,1).
]
The image (S_3) acts by permuting the three coordinates, so this class is fixed:
[
ho_L(g)[ell_L]=[ell_L]qquad(gin P_L).
]
Its defect evaluation is one, hence its Wilson character is
[
W(ell_L)=(-1)^{langleeta_L,ell_Langle}=-1.
]
Thus the nontrivial Wilson class is not merely one representative chosen after symmetry breaking: it is fixed by the full stabilizer of the selected Fano line.

## Module decomposition

Since (1+1+1=1) in (mathbb F_2), the all-ones line is a direct summand:
[
H_1(K_L;mathbb F_2)
=langle(1,1,1)angleoplus
{(x_1,x_2,x_3):x_1+x_2+x_3=0}.
]
The second summand has dimension two. The induced (S_3)-action on it is faithful and identifies
[
S_3simeq GL(2,2).
]
So the representation consists of a fixed one-dimensional Wilson sector plus the natural irreducible two-dimensional (mathbb F_2)-module.

The stabilizer action has kernel of order (24/6=4) on the left-channel line stabilizer. Including the independent right-channel group, the product action has kernel order (4cdot168=672).

## Exact certificate and scope

The audit reconstructs the 64 vertices, 448 edges and 1448 retained 2-cells; builds a spanning-tree basis of the 385-dimensional graph cycle space; quotients by the rank-382 2-boundary space; and computes the induced maps for all (24cdot168=4032) pairs ((g_L,g_R)), with (g_L(L)=L).

- **EXACT_CERTIFICATE:** (dim H_1=3); image of the stabilizer action is the six coordinate permutations; the distinguished Wilson class has coordinates (111) and is fixed.
- **PROVED:** the module splits as a trivial line plus the two-dimensional even-weight module; the latter carries the faithful natural (S_3simeq GL(2,2)) action.
- **OPEN:** a canonical identification of the two-dimensional summand with the PR #2013 Majorana logical doublet, including its bilinear/quadratic form and Spinᶜ lift.
- **OPEN:** an equivariant chain map or local-system morphism connecting the Fano-incidence complex to the cubical Q6 defect complex. Equality of homology representations is not asserted.
- **OPEN:** whether the full channel-exchange-extended family admits a single invariant punctured 2-complex.

## Reproduction

Run:
`python scripts/audit_geom_naressi_06t_fano_h1_representation.py`
