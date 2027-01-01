#!/usr/bin/env python3
"""Exact F_2 audit of the Pascal derived-triple / Fano-line S3 bridge."""
from itertools import permutations


def xor_basis_images(images, vector):
    out = 0
    for i, image in enumerate(images):
        if vector & (1 << i):
            out ^= image
    return out


def s3_matrices():
    # Basis e1=1, e2=2, e3=4; the selected Fano line is {1,2,3}.
    # A permutation of {1,2,3} acts on e1,e2 and fixes e3.
    result = {}
    for perm in permutations((1, 2, 3)):
        images = (perm[0], perm[1], 4)
        assert xor_basis_images(images, 3) == perm[2]
        result[perm] = images
    return result


def compose_perm(a, b):
    # a after b; permutations use the labels 1,2,3.
    return tuple(a[b[i] - 1] for i in range(3))


def compose_linear(a, b):
    return tuple(xor_basis_images(a, col) for col in b)


def sign(p):
    inv = sum(p[i] > p[j] for i in range(len(p)) for j in range(i + 1, len(p)))
    return -1 if inv % 2 else 1


def audit():
    mats = s3_matrices()
    assert len(mats) == 6 and len(set(mats.values())) == 6
    line = {1, 2, 3}
    for perm, mat in mats.items():
        assert {xor_basis_images(mat, p) for p in line} == line
        assert xor_basis_images(mat, 4) == 4

    hom_checks = 0
    for a, ma in mats.items():
        for b, mb in mats.items():
            c = compose_perm(a, b)
            assert compose_linear(ma, mb) == mats[c]
            hom_checks += 1

    # The Pascal-derived ordered triple and selected Fano-line labels
    # transform by the same permutation: phi is equivariant by construction.
    phi = {0: 1, 1: 2, 2: 3}
    equivariance_checks = 0
    for perm, mat in mats.items():
        for i in range(3):
            source_after = perm[i] - 1
            target_after = xor_basis_images(mat, phi[i])
            assert target_after == phi[source_after]
            equivariance_checks += 1

    # Embed S3 in S4 by fixing label 4. This is an abstract comparison
    # with T306, not a canonical identification of the two S4 stabilizers.
    s4 = {p: tuple(x - 1 for x in p) + (3,) for p in mats}
    assert len(set(s4.values())) == 6
    sign_checks = 0
    for p, q in s4.items():
        assert sign(tuple(x - 1 for x in p)) == sign(q)
        sign_checks += 1

    s4_hom_checks = 0
    for a, ma in s4.items():
        for b, mb in s4.items():
            c = compose_perm(a, b)
            assert tuple(ma[mb[i]] for i in range(4)) == s4[c]
            s4_hom_checks += 1

    return {
        "status": "PASS",
        "F2_linear_maps": len(mats),
        "selected_Fano_line": sorted(line),
        "fixed_complement_point": 4,
        "S3_composition_checks": hom_checks,
        "Pascal_triple_equivariance_checks": equivariance_checks,
        "S3_to_S4_embedding_size": len(set(s4.values())),
        "orientation_sign_restriction_checks": sign_checks,
        "S4_embedding_composition_checks": s4_hom_checks,
        "arithmetic": "exact integer/bit operations",
        "canonical_Pascal_to_Fano_frame_claimed": False,
        "T306_S4_identification_claimed": False,
    }


if __name__ == "__main__":
    import json
    print(json.dumps(audit(), indent=2, sort_keys=True))
