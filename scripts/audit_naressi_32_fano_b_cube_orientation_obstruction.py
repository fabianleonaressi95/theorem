#!/usr/bin/env python3
"""Exact finite-group audit for GEOM-NARESSI-32."""

from itertools import permutations

S3 = list(permutations(range(3)))


def sign(p):
    inversions = sum(p[i] > p[j] for i in range(3) for j in range(i + 1, 3))
    return -1 if inversions % 2 else 1


# Fano/coframe orientation line sees the A-axis permutation.
# B-cube determinant line sees the independent B-axis permutation.
pairs = [(a, b) for a in S3 for b in S3]
assert len(pairs) == 36

for a, b in pairs:
    chi_fano = sign(a)
    chi_bcube = sign(b)
    if chi_fano != chi_bcube:
        assert chi_fano == -chi_bcube

identity = (0, 1, 2)
transposition = (1, 0, 2)
assert sign(transposition) == -1
assert sign(identity) == 1
assert sign(transposition) != sign(identity)  # (transposition_A, id_B)
assert sign(identity) != sign(transposition)  # (id_A, transposition_B)

diagonal = [(p, p) for p in S3]
assert len(diagonal) == 6
for a, b in diagonal:
    assert sign(a) == sign(b)

# For one-dimensional real representations, Hom_G(L1,L2) has
# dimension 1 iff the characters agree everywhere, and 0 otherwise.
hom_dimension_product = int(all(sign(a) == sign(b) for a, b in pairs))
hom_dimension_diagonal = int(all(sign(a) == sign(b) for a, b in diagonal))
assert hom_dimension_product == 0
assert hom_dimension_diagonal == 1

print("PASS: enumerated all 36 elements of S3_A x S3_B.")
print("PASS: independent A- and B-transpositions give incompatible determinant characters.")
print("PASS: Hom_{S3_A x S3_B}(orientation_F, det(B)) has dimension 0.")
print("PASS: the two characters agree on all six diagonal S3 elements.")
print("PASS: Hom_{S3_diag}(orientation_F, det(B)) has dimension 1.")
print("STATUS: EXACT_CERTIFICATE for the stated product-group representation.")
print("OPEN: geometric origin of the diagonal marking and residual orientation.")
