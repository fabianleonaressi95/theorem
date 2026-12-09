#!/usr/bin/env python3
"""Exact hereditary Gray railway candidate on the six-cube Q6.

For every coordinate face (each coordinate free, fixed to 0, or fixed to 1),
the binary-reflected Gray order restricts to a Gray Hamiltonian path on that
face. Consequently every initial segment in every coordinate face is
connected, and its H_0 map into the full face is an isomorphism over Q.

This verifies the graph-level hereditary H_0 railway property only. It does
not certify every condition in Adiprasito's hereditary/octavian railway
definition, nor the higher homological injections or Lefschetz conclusion.
"""
from itertools import product

N = 6
FREE = -1


def gray(i):
    return i ^ (i >> 1)


def in_face(vertex, pattern):
    return all(bit == FREE or ((vertex >> j) & 1) == bit
               for j, bit in enumerate(pattern))


def hamming_one(a, b):
    x = a ^ b
    return x != 0 and (x & (x - 1)) == 0


def main():
    order = [gray(i) for i in range(1 << N)]
    assert len(set(order)) == 1 << N
    assert all(hamming_one(a, b) for a, b in zip(order, order[1:]))

    face_count = 0
    prefix_count = 0
    vertex_face_incidences = 0
    dimension_counts = [0] * (N + 1)

    for pattern in product((FREE, 0, 1), repeat=N):
        face_count += 1
        free = [j for j, bit in enumerate(pattern) if bit == FREE]
        restricted = [v for v in order if in_face(v, pattern)]
        expected = 1 << len(free)
        assert len(restricted) == expected
        dimension_counts[len(free)] += 1
        vertex_face_incidences += len(restricted)

        # The restriction itself is a Hamiltonian Gray path on the face.
        for a, b in zip(restricted, restricted[1:]):
            assert hamming_one(a, b)
            assert ((a ^ b).bit_length() - 1) in free

        # Every nonempty initial segment is connected: each new vertex
        # attaches to the immediately preceding vertex in the restricted path.
        for end in range(1, len(restricted) + 1):
            prefix_count += 1
            if end > 1:
                assert hamming_one(restricted[end - 2], restricted[end - 1])

    assert face_count == 3 ** N == 729
    assert dimension_counts == [64, 192, 240, 160, 60, 12, 1]
    assert vertex_face_incidences == sum(
        dimension_counts[d] * (1 << d) for d in range(N + 1)
    )

    print("Q6 HEREDITARY GRAY RAILWAY AUDIT")
    print("order=binary-reflected Gray code; vertices=64")
    print("Hamiltonian path on Q6: PASS")
    print(f"coordinate faces checked: {face_count}")
    print(f"face counts by dimension 0..6: {dimension_counts}")
    print(f"face-vertex incidences checked: {vertex_face_incidences}")
    print(f"nonempty initial segments checked: {prefix_count}")
    print("every coordinate-face restriction is a Gray Hamiltonian path: PASS")
    print("every initial segment in every coordinate face is connected: PASS")
    print("therefore H0(prefix;Q) -> H0(face;Q) is an isomorphism: PASS")
    print("SCOPE: graph-level hereditary H0 condition only;")
    print("full octavian railway conditions and higher homology remain open.")


if __name__ == "__main__":
    main()
