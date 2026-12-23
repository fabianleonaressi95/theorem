# T321 — explicit cubical 2-cycle coordinates for the T316/T318 module

**Status:** implementation added; the T321 workflow must pass before this is labelled `EXACT_CERTIFICATE`.

## Objective

T320 constructed an invertible rational intertwiner (T\in GL(111,\mathbb Q)) between the concrete cubical (H_2(Q_6^{(2)};\mathbb Q)) representation and the restriction to (S_4) of the abstract T316/T318 (GL(3,2))-module.

T321 composes that map with the actual inclusion of the cubical cycle space into the 240-dimensional oriented-square chain group. It produces a matrix
\[
Y=E T\in\mathbb Q^{240\times111},
\]
whose columns are explicit rational 2-cycles written in the original cubical square coordinates.

## Exact checks

- (C_2\) has 240 oriented square generators and (\partial_2\) is (192\times240), of rank 129.
- (E\) is the (240\times111) matrix whose columns are the exact T319 nullspace basis vectors. Its 111 free-square rows form the identity matrix.
- (\partial_2 E=0) exactly.
- (T\) has rank 111, so the same 111 free-square rows of (Y=ET) equal (T). Hence (Y) has rank 111.
- For every (g\in S_4), the signed square action (P_g) satisfies (P_gE=EH(g)), and T320 verifies (H(g)T=TD(g)). Therefore
\[
\boxed{\partial_2Y=0,\qquad P_gY=YD(g)\quad(g\in S_4).}
\]

The workflow writes the full (240\times111) rational matrix as an exact-fraction JSON artifact and records its SHA-256 digest.

## Scope

This is the explicit embedding of the abstract T316/T318 module into the actual cubical 2-cycle coordinates, **after restriction to the common (S_4)**. It does not assert a (GL(3,2)) action on the cubical complex. It also does not solve the continuous HEUREKA 20-body/24-hinge kinematics.

## Reproduction

```bash
python scripts/audits/t321_q6_h2_abstract_module_cubical_cycles.py
```
