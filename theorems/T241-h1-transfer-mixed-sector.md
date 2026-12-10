# T241 — Symmetry restriction of the Johnson H1 transfer image and Q6 mixed sector

**Status:** EXACT_CERTIFICATE for the finite group-stabilizer and character calculation; no canonical coupling map is claimed.  
**Depends on:** [T201](T201-q6-kernel-mixed-identification.md), [T228](T228-nonorientable-johnson-surface.md), [T229](T229-orientation-double-cover.md), [T239](T239-johnson-surface-transfer-to-genus11-interface.md), [T240](T240-integral-h1-transfer-snf.md).  
**Audit:** `audits/q6_t241_h1_transfer_mixed_sector.py`.  
**Tests:** `tests/test_q6_t241_h1_transfer_mixed_sector.py`.

## Question

T240 identifies the integral transfer image in the genus-11 orientation cover as a primitive rank-11 lattice. T201 identifies a 49-dimensional Q6 mixed sector (V_{11}) and a distinct 49-dimensional kernel sector, with one shared six-dimensional irreducible constituent after a sign twist under the order-4608 cube group (G).

The question here is whether the rank-11 transfer image carries enough of that same symmetry to support a canonical comparison with (V_{11}). Equal dimensions or numerical overlap are not accepted as evidence.

## Exact symmetry audit

The T201 group is
[
G=(B_3	imes B_3)timesmathbb Z_2,qquad |G|=4608.
]
Restrict first to elements preserving the Johnson weight-three vertex set, which gives 144 elements. Among these, the explicit 60-face T228 triangulation is preserved by exactly four elements:
[
Hcong V_4={1,c,	au,c	au},
]
where (c) is global bitwise complement and (	au) simultaneously exchanges coordinate positions ((2 3)(4 6)) in one-based indexing (equivalently, ((1 2)(3 5)) in zero-based indexing). Thus the chosen triangulation does **not** carry the full T201 group action.

## Characters on the common stabilizer

Order the elements as (1,c,	au,c	au). For the simplicial surface, the audit computes traces on oriented chain groups (C_0,C_1,C_2) and uses
[
chi_{H_1}(g)=1-operatorname{tr}(C_0(g))
+operatorname{tr}(C_1(g))-operatorname{tr}(C_2(g)),
]
using (H_0congmathbb Q) and (H_2=0). The exact trace triples are
[
(20,90,60), (0,0,0), (4,-2,-4), (0,-4,0),
]
so
[
chi_{H_1}=(11,1,-1,-3).
]

For (V_{11}=U_{m low}otimes U_{m high}), with each (U) the seven-dimensional sum-zero subspace of the eight states, the exact character is
[
chi_{V_{11}}=(49,1,9,1).
]
The corresponding (V_4)-irreducible multiplicities, in the order (++,+-,-+,--), are
[
H_1: (2,4,3,2),qquad V_{11}: (15,10,14,10).
]
Consequently
[
dimoperatorname{Hom}_{V_4}(H_1,V_{11})=132.
]

## Interpretation and limits

The transfer image from T240 is the rank-11 free part of the base (H_1), and T240 certifies that it is primitive in the rank-22 cover lattice. The transfer is natural under lifted simplicial automorphisms, so the character calculation describes the corresponding image representation on this common stabilizer.

The 132-dimensional intertwiner space is **not** evidence for a distinguished physical or mathematical coupling: it shows that the surviving (V_4) symmetry is too small to select one. In particular, this calculation does not identify the rank-11 image with the 49-dimensional mixed sector, and it does not transport T201's unique six-dimensional (G)-constituent to the T228 surface. The face triangulation breaks the larger symmetry needed for that conclusion.

A next step would require either a (G)-invariant refinement/alternative face system compatible with the Johnson surface, or additional geometric data selecting a specific intertwiner. Neither is assumed here.

## Scope

- **EXACT_CERTIFICATE:** stabilizer order 4 inside the 144-element Johnson-vertex-preserving subgroup of (G); exact chain traces; exact (V_4)-characters and multiplicities; exact intertwiner-space dimension 132.
- **Inherited EXACT_CERTIFICATE:** T240's primitive rank-11 integral transfer image.
- **OPEN:** a symmetry-preserving refinement that restores enough of (G), a canonical map to (V_{11}), and any metric, Cartan/coframe, Lorentzian, or physical PSU–Anti-Twin realization.
