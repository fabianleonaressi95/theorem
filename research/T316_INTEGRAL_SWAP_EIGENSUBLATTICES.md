# T316 — Integral eigensublattices of factor exchange

Let H denote either relative homology group H_3(X,K) or H_5(X,K), with
the ordered integral basis (z_A,z_B) established by the preceding T316
audits. The factor exchange acts by

```
S = [[0,1],[1,0]].
```

## Integral eigenclasses

The two integral eigenvectors are

```
z_+ = z_A + z_B,       S(z_+) = +z_+,
z_- = z_A - z_B,       S(z_-) = -z_-.
```

The audit constructs these as actual relative cellular chains and checks
their relative boundaries vanish and their exact chain-level swap
equations hold, with integer coefficients, in both degrees 3 and 5.

Thus the invariant and anti-invariant integral eigensublattices are

```
H^+ = Z(z_A+z_B),      H^- = Z(z_A-z_B).
```

## The integral index-two subtlety

The two eigenvectors form the columns of the matrix

```
P = [[1,1],[1,-1]],       det(P) = -2.
```

Consequently H^+ + H^- is a sublattice of index 2 in H, not all of H.
The rational projectors

```
P_+ = (I+S)/2,            P_- = (I-S)/2
```

are therefore not integral operators on H. Over Q the eigenspaces give
a direct sum decomposition; over Z one must retain the index-two
gluing. It would be incorrect to claim H = H^+ direct-sum H^- as
integral lattices.

Modulo 2, the vectors z_+ and z_- coincide. The reduction of S-I has
rank one over F_2, and the fixed space has dimension one. This is the
mod-2 shadow of the same index-two phenomenon.

## Epistemic status and scope

The chain representatives, relative-cycle checks, eigenvalue equations,
integer change-of-basis determinant, and mod-2 matrix ranks are
EXACT_COMBINATORIAL. The calculation concerns the induced factor swap
on H_3 and H_5 of the specified relative pair
(X,K)=(∂I^6, ∂I^3_L × ∂I^3_R). It is not a global Q6 chain equivalence
and does not establish continuous mechanical kinematics.
