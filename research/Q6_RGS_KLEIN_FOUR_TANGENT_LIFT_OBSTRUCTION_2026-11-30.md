# Q6–RGS Klein-four action: geometric tangent-lift obstruction

**Date:** 2026-11-30  
**PR:** #645  
**Classification:** finite geometric reconstruction + numerical certificate  
**Verdict:** the Anti-Twin generator lifts to the 188D RGS tangent; the full Q6 Klein-four action does not lift as a spatially induced action on the recovered RGS seed.

## 1. Why the distinction matters

The preceding continuum result defines on the Q6 square 2-skeleton the free action
[
H={1,	au,a,	au a}simeqmathbb Z_2^2,
]
where (	au) flips the last three bits and (a) flips all six. With integer labels (0,ldots,63), these are XOR masks
[
	au: imapsto imathbin{mathrm{xor}}7,qquad
a: imapsto imathbin{mathrm{xor}}63,qquad
	au a: imapsto imathbin{mathrm{xor}}56.
]
Every such bit translation is an automorphism of the abstract Q6 graph.

The RGS 64-point seed, however, is an additional embedding (X:{0,1}^6	omathbb R^3). A bit translation lifts to the physical 188D tangent only if it is induced by an orthogonal spatial map (Tin O(3)) satisfying
[
X_{ioplus m}=T X_iquad	ext{for all }i.
]
This is a stronger condition than being a Q6 graph automorphism.

## 2. Exact seed fact: XOR 7, not XOR 63, is RGS central inversion

The hash-checked RGS seed reconstruction fixes the 64 coordinates and their ordering. Its exact-label O_h audit records:
[
X_{ioplus7}=-X_i,
]
whereas
[
X_{ioplus63}
e -X_i.
]
A direct search through all 48 signed coordinate permutations gives:
- XOR 7: exactly one spatial lift, (T=-I_3);
- XOR 63: no signed-coordinate-permutation lift;
- XOR 56: no signed-coordinate-permutation lift.

The stronger orthogonal-Procrustes test also rejects XOR 63 and XOR 56: their best (O(3)) fits have nonzero residuals. Thus the failure is not merely a restriction to signed permutations.

The distinction is not a bit-ordering convention: the seed's coordinate inversion is independently reconstructed from the hash-checked (64	imes3) coordinate array, while the graph antipode is the all-six-bit XOR 63.

## 3. The Anti-Twin C2 action lifts to the 188D tangent

Let (Cinmathbb R^{4	imes192}) encode the three translation constraints and the radial constraint:
[
C_{1,3i}=1,quad C_{2,3i+1}=1,quad C_{3,3i+2}=1,quad
C_4=X_{mathrm{flat}}^T.
]
Let (Qinmathbb R^{192	imes188}) be an orthonormal basis of (ker C), reconstructed from the hash-checked seed. For the XOR-7 permutation matrix (Pi_7), define
[
S_7=-Pi_7otimes I_3,qquad
R_7=Q^T S_7 Q.
]
The ambient map is exactly the central inversion of all vertex displacements together with the XOR-7 site permutation. It preserves the constraint tangent:
[
S_7Q=QR_7,qquad R_7^TR_7=I,qquad R_7^2=I.
]

For the existing geometric feature construction, let (V_i) be the normalized local cross-product mode using the documented generic axis, (A_{m raw}=Q^TV), and (A) its polar orthonormal factor. The independently checked equivariance is
[
R_7 A=APi_7.
]
This is the desired basis-aware intertwiner for the Anti-Twin (C_2) subgroup on the geometrically reconstructed tangent carrier.

It does not identify the archived (K_0,P_G,Z_A,Z_S) coordinate basis with this reconstructed (Q) basis.

## 4. Why the full Klein-four lift is obstructed

If the full (H) action lifted geometrically, both XOR 63 and XOR 56 would have to be induced by orthogonal maps of the same embedded point cloud. The Procrustes residuals are nonzero, so no such spatial maps exist. Therefore there is no induced full-(H) action on the RGS tangent arising from the recovered (64	imes3) embedding.

One can manufacture abstract orthogonal extensions on a chosen subspace and its complement, but those are not spatially induced tangent actions and are not accepted as the missing geometric intertwiner. This is why the result is an obstruction, not a failed numerical optimization to be hidden by choosing a complement action.

## 5. Relation to the archived 188D operators

The source-trace documents that (P_G) is the numerical kernel projector of archived (K_0), while the exact producer and 188D basis identifier of (K_0) remain unresolved. The original arrays verify the rank-6 (Z_A,Z_S) carrier and its half-scale algebra, but do not by themselves identify their coordinate basis with the geometrically reconstructed tangent frame.

Accordingly this audit does **not** report commutators of (R_7) with archived (K_0,P_G,Z_A,Z_S) as geometric facts. The older conditional commutator diagnostics remain conditional until the shared-basis certificate is recovered.

## 6. Reproduction and epistemic ledger

```bash
python -m unittest tests.test_q6_rgs_klein_four_tangent_lift -v
python audits/q6_rgs_klein_four_tangent_lift.py
```

| Statement | Status |
|---|---|
| Q6 action masks are 7, 63, 56 | EXACT FINITE COMBINATORICS |
| RGS seed coordinate inversion is XOR 7 | EXACT HASH-CHECKED SEED IDENTITY |
| XOR 7 has spatial lift (T=-I_3) | EXACT FINITE GEOMETRIC IDENTITY |
| XOR 7 lifts to the reconstructed 188D tangent | NUMERICALLY VERIFIED |
| (R_7A=APi_7) | NUMERICALLY VERIFIED |
| XOR 63 and XOR 56 have no (O(3)) lift | NUMERICALLY VERIFIED PROCRUSTES OBSTRUCTION |
| Full Q6 Klein-four geometric lift to RGS 188D | OBSTRUCTED FOR THIS EMBEDDING |
| Archived (K_0,P_G,Z_A,Z_S) share this tangent basis | OPEN |
| Abstract non-geometric representation of full (H) on 188D | NOT CLAIMED |

The positive continuum selector theorem on the abstract Q6 square 2-skeleton remains valid. This result specifies the boundary of its transfer to the RGS geometric embedding.
