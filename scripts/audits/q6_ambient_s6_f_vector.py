#!/usr/bin/env python3
"""Exact f/h-vector and codimension-one incidence audit for the Q6 ambient S6.

The construction is the suspension of the recursively face-centred
triangulation of the boundary of the 6-cube.  It intentionally reconstructs
facets from the combinatorial definition rather than trusting a stored
f-vector.  The audit certifies exact face counts, the h-vector, Euler
characteristic, and two-facet incidence for every codimension-one face.
"""
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import combinations
from math import comb
import json

N = 6
EXPECTED_F = (538, 9288, 54832, 153600, 222720, 161280, 46080)
EXPECTED_H = (1, 531, 6081, 16427, 16427, 6081, 531, 1)


def cube_faces_by_dimension():
    result = defaultdict(list)
    for fixed_mask in range(1 << N):
        dim = N - fixed_mask.bit_count()
        if dim <= 5:
            for bits in range(1 << N):
                if not bits & ~fixed_mask:
                    result[dim].append((fixed_mask, bits))
    return result


FACES = cube_faces_by_dimension()
CENTRE_ID = {}
next_vertex = 64
for dim in range(2, 6):
    for face in FACES[dim]:
        CENTRE_ID[face] = next_vertex
        next_vertex += 1
assert next_vertex == 536


def face_vertices(face):
    fixed_mask, fixed_bits = face
    return tuple(v for v in range(1 << N)
                 if (v & fixed_mask) == fixed_bits)


def codimension_one_faces(face):
    fixed_mask, fixed_bits = face
    free = [i for i in range(N) if not ((fixed_mask >> i) & 1)]
    for coordinate in free:
        for value in (0, 1):
            yield (
                fixed_mask | (1 << coordinate),
                fixed_bits | (value << coordinate),
            )


@lru_cache(maxsize=None)
def top_simplices(face):
    fixed_mask, _ = face
    dim = N - fixed_mask.bit_count()
    if dim == 0:
        return (face_vertices(face),)
    if dim == 1:
        return (tuple(sorted(face_vertices(face))),)
    centre = CENTRE_ID[face]
    result = set()
    for facet in codimension_one_faces(face):
        for simplex in top_simplices(facet):
            result.add(tuple(sorted((centre,) + tuple(simplex))))
    return tuple(sorted(result))


def ambient_s6_facets():
    boundary_facets = []
    for face in FACES[5]:
        boundary_facets.extend(top_simplices(face))
    assert len(boundary_facets) == 23040
    north, south = 536, 537
    facets = tuple(
        tuple(sorted((apex,) + simplex))
        for apex in (north, south)
        for simplex in boundary_facets
    )
    assert len(facets) == 46080
    assert all(len(facet) == 7 for facet in facets)
    assert len(set(facets)) == len(facets)
    return facets


def h_vector(f_vector):
    # f_vector has f_0,...,f_6; prepend f_{-1}=1.
    f = (1,) + tuple(f_vector)
    return tuple(
        sum((-1) ** (i - j) * comb(7 - j, 7 - i) * f[j]
            for j in range(i + 1))
        for i in range(8)
    )


def audit():
    facets = ambient_s6_facets()
    all_faces = [set() for _ in range(7)]
    for facet in facets:
        for size in range(1, 8):
            all_faces[size - 1].update(combinations(facet, size))
    f = tuple(len(face_set) for face_set in all_faces)
    h = h_vector(f)

    codim1_incidence = Counter()
    for facet in facets:
        for omit in range(7):
            codim1_incidence[facet[:omit] + facet[omit + 1:]] += 1

    incidence_histogram = dict(sorted(Counter(
        codim1_incidence.values()).items()))
    euler = sum((-1) ** dim * f[dim] for dim in range(7))

    assert f == EXPECTED_F, (f, EXPECTED_F)
    assert h == EXPECTED_H, (h, EXPECTED_H)
    assert len(codim1_incidence) == 161280
    assert incidence_histogram == {2: 161280}
    assert euler == 2
    assert h == tuple(reversed(h))

    return {
        "status": "EXACT_CERTIFICATE",
        "ambient": "suspension of recursively face-centred boundary of the 6-cube",
        "dimension": 6,
        "vertices": 538,
        "top_simplices": len(facets),
        "f_vector": list(f),
        "h_vector": list(h),
        "codimension_one_faces": len(codim1_incidence),
        "codimension_one_incidence_histogram": {
            str(k): v for k, v in incidence_histogram.items()
        },
        "euler_characteristic": euler,
        "dehn_sommerville_symmetry": list(h) == list(reversed(h)),
        "scope": (
            "Exact enumeration of the specified triangulation. The recursive "
            "coning construction identifies the boundary triangulation with "
            "S5 and its suspension with S6. This is not an l.s.o.p., Artinian "
            "quotient, socle, or Lefschetz-map computation."
        ),
    }


if __name__ == "__main__":
    print(json.dumps(audit(), indent=2))
    print("Q6 AMBIENT S6 F/H-VECTOR AUDIT: PASS")
