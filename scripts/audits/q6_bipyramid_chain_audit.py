#!/usr/bin/env python3
"""Exact integer audit for the D7 action on the heptagonal bipyramid.

No third-party packages are required. This file is a reproducible audit script;
its presence in the PR is not evidence that it has already been executed.
"""
from itertools import permutations

VERTICES = ("N", "S") + tuple(f"v{i}" for i in range(7))
ORDER = {v: i for i, v in enumerate(VERTICES)}


def parity_to_sorted(items):
    """Return sign of the permutation sorting distinct items by ORDER."""
    idx = [ORDER[x] for x in items]
    inversions = sum(idx[i] > idx[j]
                     for i in range(len(idx))
                     for j in range(i + 1, len(idx)))
    return -1 if inversions % 2 else 1


def canonical(items):
    return tuple(sorted(items, key=ORDER.__getitem__))


def boundary(simplex):
    """Boundary as {canonical face: integer coefficient}."""
    out = {}
    for j, vertex in enumerate(simplex):
        face = simplex[:j] + simplex[j + 1:]
        coeff = (-1) ** j * parity_to_sorted(face)
        key = canonical(face)
        out[key] = out.get(key, 0) + coeff
    return {k: v for k, v in out.items() if v}


def compose_boundary(simplex):
    out = {}
    for face, coeff in boundary(simplex).items():
        for subface, c in boundary(face).items():
            out[subface] = out.get(subface, 0) + coeff * c
    return {k: v for k, v in out.items() if v}


def rotate(v):
    if v in ("N", "S"):
        return v
    return f"v{(int(v[1:]) + 1) % 7}"


def reflect(v):
    if v in ("N", "S"):
        return v
    return f"v{(-int(v[1:])) % 7}"


def act(simplex, vertex_action):
    image = tuple(vertex_action(v) for v in simplex)
    return parity_to_sorted(image), canonical(image)


def facets():
    result = []
    for i in range(7):
        result.append(("N", f"v{i}", f"v{(i + 1) % 7}"))
        result.append(("S", f"v{(i + 1) % 7}", f"v{i}"))
    return tuple(result)


def check_chain_equivariance(simplex, vertex_action):
    lhs = {}
    for face, coeff in boundary(simplex).items():
        sign, image = act(face, vertex_action)
        lhs[image] = lhs.get(image, 0) + coeff * sign

    sign, image = act(simplex, vertex_action)
    rhs = {face: sign * coeff for face, coeff in boundary(image).items()}
    return {k: v for k, v in lhs.items() if v} == {
        k: v for k, v in rhs.items() if v
    }


def main():
    F = facets()
    assert len(VERTICES) == 9
    edges = {canonical(face) for tri in F for face in (
        tri[:2], tri[1:], (tri[0], tri[2]))}
    assert len(edges) == 21
    assert len(F) == 14

    for tri in F:
        assert compose_boundary(tri) == {}

    for tri in F:
        assert check_chain_equivariance(tri, rotate)
        assert check_chain_equivariance(tri, reflect)

    # The generators satisfy r^7=s^2=1 and srs=r^{-1} on vertices.
    for v in VERTICES:
        x = v
        for _ in range(7):
            x = rotate(x)
        assert x == v
        assert reflect(reflect(v)) == v
        assert reflect(rotate(reflect(v))) == (
            "N" if v == "N" else "S" if v == "S"
            else f"v{(int(v[1:]) - 1) % 7}"
        )

    print("Bipyramid: V=9, E=21, F=14")
    print("Boundary squared: OK (integer coefficients)")
    print("D7 chain equivariance: OK for r and s on C2 generators")
    print("D7 presentation: OK on vertices")


if __name__ == "__main__":
    main()
