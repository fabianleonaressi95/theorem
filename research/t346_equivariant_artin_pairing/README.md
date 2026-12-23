# T346 — Rebuild of the Artinian pairing for the D12-equivariant l.s.o.p.

## Purpose

T345 replaces the earlier coordinate l.s.o.p. by an integral l.s.o.p.
whose row space is preserved by the full simplicial automorphism group
of the 4-by-3 toroidal triangulation. Consequently, the T341/T343 pairing
and its Smith/overlattice data cannot be transported by assertion.
T346 rebuilds the quotient and multiplication pairing from the new
parameter ideal.

## Exact construction

The audit takes the coefficient matrix directly from the T345 construction
and forms the relation matrices in degrees 1, 2 and 3:
- (R_1=(\theta_1,\theta_2,\theta_3));
- (R_2=(x_v\theta_r)_{v,r});
- (R_3=(m\theta_r)_{m\in D_2,r}).

It computes the rational quotient maps by exact RREF, reconstructs the
integral quotient lattices as images of the original monomial lattices,
and forms the multiplication pairing
(A^1\times A^2\to A^3). The top-degree normalization is explicitly
tracked against the primitive integral generator of the degree-three
quotient lattice.

The simplicial automorphism group is enumerated again. For each of its
24 elements, the induced actions on (A^1,A^2,A^3) are computed in the
quotient bases. The audit checks the exact equivariance identity
(T_1^t B T_2=\chi_3(g)B), where (\chi_3(g)) is the action on the
one-dimensional top degree.

## Epistemic boundary

- **EXACT_CERTIFICATE:** rational quotient dimensions, rank of the new
  multiplication pairing, and all 24 equivariance identities, if the
  audit and CI pass.
- **INTEGRAL:** Smith invariants and image index are reported only if the
  pairing matrix in the reconstructed integral quotient lattices is
  actually integral. A common denominator is reported otherwise; no
  integral perfect-pairing claim is made.
- **NOT TRANSFERRED:** no T341/T343 invariant is imported from the old
  parameter ideal.
- **OPEN:** any geometric or canonical choice of an integral overlattice,
  and any interpretation beyond the computed Artinian quotient.

No Lean changes. No merge.
