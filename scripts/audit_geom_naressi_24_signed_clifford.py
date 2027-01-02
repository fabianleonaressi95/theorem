"""Exact signed-Clifford lift of the six-cube on its 64 monomial basis.

Run: python scripts/audit_geom_naressi_24_signed_clifford.py
No third-party dependencies.
"""

N = 6
DIM = 1 << N


def left_gamma(i: int, mask: int) -> tuple[int, int]:
    """Return (sign, basis_mask) for e_i * e_mask in ordered Cl(6,0)."""
    if not 0 <= i < N:
        raise ValueError("generator index out of range")
    sign = -1 if (mask & ((1 << i) - 1)).bit_count() % 2 else 1
    return sign, mask ^ (1 << i)


def compose(i: int, j: int, mask: int) -> tuple[int, int]:
    """Apply L_i L_j to a basis vector: L_i(L_j(e_mask))."""
    sj, mj = left_gamma(j, mask)
    si, mi = left_gamma(i, mj)
    return si * sj, mi


def audit():
    # Q6 combinatorics: vertices, undirected edges, square faces, 3-cubes.
    vertices = DIM
    edges = N * (1 << (N - 1))
    squares = (N * (N - 1) // 2) * (1 << (N - 2))
    cubes = (N * (N - 1) * (N - 2) // 6) * (1 << (N - 3))
    assert (vertices, edges, squares, cubes) == (64, 192, 240, 160)

    # Every signed generator is a bijective signed permutation of 64 basis vectors.
    for i in range(N):
        images = [left_gamma(i, m)[1] for m in range(DIM)]
        assert len(set(images)) == DIM
        for m in range(DIM):
            # L_i^2 = +I for Euclidean generators.
            s1, m1 = left_gamma(i, m)
            s2, m2 = left_gamma(i, m1)
            assert (s1 * s2, m2) == (1, m)

    # Exact anticommutators: L_i L_j + L_j L_i = 2 delta_ij I.
    checks = 0
    for i in range(N):
        for j in range(N):
            for m in range(DIM):
                sij, mij = compose(i, j, m)
                sji, mji = compose(j, i, m)
                if i == j:
                    assert mij == mji == m
                    assert sij + sji == 2
                else:
                    assert mij == mji
                    assert sij + sji == 0
                checks += 1

    # Unsigned coordinate toggles commute, showing why the Clifford signs matter.
    for i in range(N):
        for j in range(N):
            for m in range(DIM):
                assert ((m ^ (1 << i)) ^ (1 << j)
                        == (m ^ (1 << j)) ^ (1 << i))

    return {
        "q6_f_vector": (vertices, edges, squares, cubes),
        "clifford_basis_dimension": DIM,
        "generator_bijections": N,
        "ordered_anticommutator_checks": checks,
        "status": "EXACT_CERTIFICATE",
    }


if __name__ == "__main__":
    print(audit())
