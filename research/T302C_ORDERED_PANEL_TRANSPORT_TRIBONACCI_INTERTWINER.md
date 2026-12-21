# T302c — Ordered Jitterbug panel transport and the Tribonacci intertwiner test

## Executive result

This audit computes the ordered frame increments of all eight Jitterbug panels along the sampled Gray pseudo-arclength path, composes the six Vesica-labelled contact frames, tests the antipodal panel exchange, and checks whether the elementary (C_3\times C_2\cong C_6) transition representation admits a nonzero constant linear intertwiner with the 3D Tribonacci companion matrix.

The outcome is deliberately restrictive:

1. Each panel has an (SO(3)) increment (T_\epsilon[k]=R_\epsilon[k]^T R_\epsilon[k+1]). The path is open, so the product is endpoint transport (R_\epsilon(0)^TR_\epsilon(1)), **not holonomy**.
2. The six relative contact frames (U_i=R_i^TR_{i+1}) around the closed six-label cycle telescope:
   [
   U_0U_1\cdots U_5=R_0^TR_1R_1^TR_2\cdots R_5^TR_0=I.
   ]
   Thus this bare six-edge frame cycle cannot produce a nontrivial (\pi/8) rotation.
3. The six-state product transition (M=P_3\otimes S_2) has order six, with (M^3=I_3\otimes S_2) and (M^6=I_6).
4. There is no nonzero constant linear intertwiner (X\in\mathrm{Mat}_{3\times6}) satisfying (A_TX=XM), where (A_T) is the Tribonacci companion matrix. Indeed
   [
   (A_TX=XM)\implies(A_T^6-I)X=X(M^6-I)=0,
   \qquad \det(A_T^6-I)=28\ne0,
   ]
   so (X=0).

## The antipodal count correction

A six-cycle has **three** antipodal pairs: ((0,3),(1,4),(2,5)). Each pair has two elements. Therefore (3/2) is not “three Vesica phases divided by the number of antipodal pairs”; that denominator was miscounted in the earlier conversational interpretation. The (3\times2) construction remains meaningful as a product of a three-state phase cycle and a two-state swap, but it does not by itself establish a geometric ratio (3/2) or an octagonal holonomy.

## What this does and does not establish

- (C_3\times C_2\cong C_6) finite transition algebra: **EXACT**.
- Tribonacci companion polynomial (x^3-x^2-x-1): **EXACT**.
- Absence of a nonzero constant linear intertwiner for these two specific representations: **EXACT**, certified by determinant 28.
- Eight-panel incremental (SO(3)) transport and endpoint matrices: **NUMERIC**, on the sampled open Gray path.
- Six-contact relative-frame cycle product: **EXACT telescoping identity**, with numerical residual in implementation.
- (\pi/8) as a Q6/Jitterbug holonomy: **NOT OBTAINED**.
- A nonlinear, cocycle, induced, or enlarged representation coupling to Tribonacci: **OPEN**.
- Physical actuator/time identification of the reported (22.5^\circ): **OPEN**.

## Reproduction

```bash
python -m unittest tests.test_t302c_ordered_transport_tribonacci -v
python scripts/audit_t302c_ordered_transport_tribonacci.py --ds 0.03
```
