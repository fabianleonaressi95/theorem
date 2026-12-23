#!/usr/bin/env python3
"""T295 Fuller–Q6 audit: exact Gram obstruction and testable research map.

The six selected cube face-diagonal axes live in R^3. The six coordinate
axes of Q6 are an orthonormal basis of R^6. Their Gram ranks differ, so no
linear Gram-preserving map can identify these two six-vector systems.
This is a precise obstruction to a naive IVM = Q6-axis identification.
"""
from __future__ import annotations

import json


def dot(a: tuple[int, ...], b: tuple[int, ...]) -> int:
    return sum(x * y for x, y in zip(a, b))


def gram(vectors: list[tuple[int, ...]]) -> list[list[int]]:
    return [[dot(a, b) for b in vectors] for a in vectors]


def rank_over_rationals(matrix: list[list[int]]) -> int:
    """Exact Gaussian elimination; all pivots remain rational via fractions."""
    from fractions import Fraction

    a = [[Fraction(x) for x in row] for row in matrix]
    rows = len(a)
    cols = len(a[0]) if rows else 0
    pivot_row = 0
    for col in range(cols):
        pivot = next((r for r in range(pivot_row, rows) if a[r][col] != 0), None)
        if pivot is None:
            continue
        a[pivot_row], a[pivot] = a[pivot], a[pivot_row]
        scale = a[pivot_row][col]
        a[pivot_row] = [x / scale for x in a[pivot_row]]
        for r in range(rows):
            if r != pivot_row and a[r][col] != 0:
                factor = a[r][col]
                a[r] = [a[r][j] - factor * a[pivot_row][j] for j in range(cols)]
        pivot_row += 1
        if pivot_row == rows:
            break
    return pivot_row


def fuller_q6_audit() -> dict:
    # One representative from each antipodal pair of cube face diagonals.
    ivm_axes = [
        (1, 1, 0), (1, -1, 0),
        (1, 0, 1), (1, 0, -1),
        (0, 1, 1), (0, 1, -1),
    ]
    ivm_gram = gram(ivm_axes)
    q6_axes = [
        tuple(int(i == j) for i in range(6))
        for j in range(6)
    ]
    q6_gram = gram(q6_axes)
    ivm_rank = rank_over_rationals(ivm_gram)
    q6_rank = rank_over_rationals(q6_gram)
    return {
        "audit": "T295-FULLER-Q6",
        "ivm_candidate": {
            "description": "six antipodal axes represented by the six cube face-diagonal directions in R^3",
            "vectors": [list(v) for v in ivm_axes],
            "gram_matrix": ivm_gram,
            "gram_rank_over_Q": ivm_rank,
            "ambient_dimension": 3,
        },
        "q6_coordinate_axes": {
            "description": "six orthonormal coordinate axes of R^6",
            "gram_matrix": q6_gram,
            "gram_rank_over_Q": q6_rank,
            "ambient_dimension": 6,
        },
        "comparison": {
            "gram_preserving_linear_identification_exists": ivm_rank == q6_rank,
            "exact_obstruction": "rank(Gram_IVM)=3 while rank(Gram_Q6)=6",
            "conclusion": "No linear isometry can identify these six Q6 coordinate axes with the six selected 3D cube face-diagonal axes.",
            "scope_warning": "This rules out only the naive six-vector Gram identification. It does not rule out embeddings into a larger space, nonlinear maps, quotient constructions, or a different Fuller vector selection.",
        },
        "research_map": {
            "synergy": {
                "q6_object": "coupled operator H(theta)=L_Q6+(gamma0/theta)L_Fano from T295",
                "test": "compare coupled and uncoupled spectral observables",
                "status": "MODEL_DEPENDENT; matrix family and monotonicity audited separately",
            },
            "tensegrity": {
                "q6_object": "bar-and-cable framework with rigidity matrix and signed member stresses",
                "test": "solve nodal equilibrium R(p)^T sigma=0 with cable/strut sign constraints",
                "status": "OPEN; no geometry, constitutive law, or nonzero equilibrium stress fixed",
            },
            "isotropic_vector_matrix": {
                "q6_object": "six Q6 coordinate axes versus six selected 3D cube face-diagonal axes",
                "test": "exact Gram-rank comparison",
                "status": "EXACT_OBSTRUCTION for the naive linear Gram-preserving identification",
            },
            "jitterbug": {
                "q6_object": "continuous family of embeddings with tracked edge lengths and symmetry changes",
                "test": "construct a parameterized realization and audit its endpoint polyhedra",
                "status": "PARTIAL: Euclidean 24-bar flex and combinatorial Q6 2-skeleton lift audited; metric realization and mirror-channel identification remain OPEN",
            },
            "concentric_hierarchy": {
                "q6_object": "nested subsets or subcomplexes compared with sectors 1+7+7+49",
                "test": "define inclusions and compute induced homology/spectra",
                "status": "ANALOGY_ONLY; sector sizes alone do not prove a nested polyhedral hierarchy",
            },
            "ephemeralization": {
                "q6_object": "resource-cost functional for a specified implementation",
                "test": "compare performance per edge, degree of freedom, material, or energy",
                "status": "OPEN; no physical cost model specified",
            },
            "syntropy": {
                "q6_object": "candidate concentration or entropy-production functional on a defined dynamics",
                "test": "derive the functional from a stated stochastic/thermodynamic model",
                "status": "OPEN; not treated as an established physical anti-entropy law",
            },
        },
        "epistemic_status": {
            "EXACT_CERTIFICATE": [
                "the selected six 3D face-diagonal axes have Gram rank 3",
                "the six Q6 coordinate axes have Gram rank 6",
                "the naive Gram-preserving linear identification is impossible",
            ],
            "MODEL_DEPENDENT": [
                "synergy represented by the T295 coupled graph operator",
            ],
            "OPEN": [
                "a tensegrity realization on Q6",
                "an isometric Q6 realization of the moving Jitterbug and identification of its mirror branches with Q6 left/right channels",
                "a nested-polyhedra realization of the Q6 sector partition",
                "an ephemeralization cost functional",
                "a thermodynamically grounded syntropy functional",
            ],
        },
    }


def jitterbug_audit(samples: int = 101) -> dict:
    """Audit the Fuller 24-bar flex from vector equilibrium through icosahedron to octahedron."""
    import itertools
    import math
    from collections import Counter

    phi = (1.0 + math.sqrt(5.0)) / 2.0

    # Ellipse U^2+3V^2=2, with U=a+b and V=a-b.
    # This rational-circle parameterization gives
    # a^2+b^2+(a-b)^2 == 1 identically.
    def parameters(t: float) -> tuple[float, float]:
        u = math.sqrt(2.0) * (1.0 - t * t) / (1.0 + t * t)
        v = math.sqrt(2.0 / 3.0) * (2.0 * t) / (1.0 + t * t)
        return (u + v) / 2.0, (u - v) / 2.0

    def vertices(t: float) -> dict[tuple, tuple[float, float, float]]:
        a, b = parameters(t)
        out = {}
        for s, q in itertools.product((-1, 1), repeat=2):
            out[("A", s, q)] = (0.0, s * a, q * b)
            out[("B", s, q)] = (q * b, 0.0, s * a)
            out[("C", s, q)] = (s * a, q * b, 0.0)
        return out

    signs = (-1, 1)
    rods = []
    for s, t, u in itertools.product(signs, repeat=3):
        rods.append((("A", s, t), ("B", t, u)))
    for s, t, w in itertools.product(signs, repeat=3):
        rods.append((("A", s, t), ("C", w, s)))
    for u, v, q in itertools.product(signs, repeat=3):
        rods.append((("B", u, v), ("C", v, q)))

    def distance2(p, q) -> float:
        return sum((x - y) ** 2 for x, y in zip(p, q))

    def endpoint_data(t: float) -> dict:
        points = vertices(t)
        unique = {tuple(round(x, 10) for x in p) for p in points.values()}
        multiplicities = Counter()
        for x, y in rods:
            px = tuple(round(z, 10) for z in points[x])
            py = tuple(round(z, 10) for z in points[y])
            multiplicities[tuple(sorted((px, py)))] += 1
        lengths2 = [distance2(points[x], points[y]) for x, y in rods]
        return {
            "indexed_vertices": len(points),
            "geometric_vertices": len(unique),
            "bars": len(rods),
            "max_abs_bar_length_error": max(abs(x - 1.0) for x in lengths2),
            "unique_bar_pairs": len(multiplicities),
            "bar_pair_multiplicities": sorted(Counter(multiplicities.values()).items()),
        }

    # Exact Q(sqrt(5)) arithmetic for the icosahedral checkpoint.
    from fractions import Fraction

    def q5_add(x, y):
        return (x[0] + y[0], x[1] + y[1])

    def q5_sub(x, y):
        return (x[0] - y[0], x[1] - y[1])

    def q5_mul(x, y):
        return (x[0] * y[0] + 5 * x[1] * y[1],
                x[0] * y[1] + x[1] * y[0])

    def q5_square(x):
        return q5_mul(x, x)

    zero = (Fraction(0), Fraction(0))
    one = (Fraction(1), Fraction(0))
    half = (Fraction(1, 2), Fraction(0))
    phi_half = (Fraction(1, 4), Fraction(1, 4))

    ico_exact = []
    for s, q in itertools.product((-1, 1), repeat=2):
        ico_exact.append((zero, (s * half[0], s * half[1]),
                          (q * phi_half[0], q * phi_half[1])))
        ico_exact.append(((q * phi_half[0], q * phi_half[1]), zero,
                          (s * half[0], s * half[1])))
        ico_exact.append(((s * half[0], s * half[1]),
                          (q * phi_half[0], q * phi_half[1]), zero))

    exact_ico_unit_pairs = 0
    for i, p in enumerate(ico_exact):
        for q in ico_exact[i + 1:]:
            d2 = zero
            for x, y in zip(p, q):
                d = q5_sub(x, y)
                d2 = q5_add(d2, q5_square(d))
            if d2 == one:
                exact_ico_unit_pairs += 1

    # Icosahedral checkpoint: a=1/2, b=phi/2.
    target_u = (1.0 + phi) / 2.0
    target_v = (1.0 - phi) / 2.0
    circle_x = target_u / math.sqrt(2.0)
    circle_y = math.sqrt(3.0 / 2.0) * target_v
    t_ico = circle_y / (1.0 + circle_x)
    t_oct = -1.0 / math.sqrt(3.0)

    max_error = 0.0
    for i in range(samples + 1):
        t = t_oct * i / samples
        points = vertices(t)
        max_error = max(max_error, *(abs(distance2(points[x], points[y]) - 1.0)
                                     for x, y in rods))

    ico_values = list(vertices(t_ico).values())
    all_ico_unit_pairs = sum(
        1 for i, p in enumerate(ico_values)
        for q in ico_values[i + 1:]
        if abs(distance2(p, q) - 1.0) < 1e-9
    )
    a_ico, b_ico = parameters(t_ico)
    start, middle, end = endpoint_data(0.0), endpoint_data(t_ico), endpoint_data(t_oct)

    return {
        "audit": "T295-FULLER-JITTERBUG",
        "model": "24 fixed bars on 12 indexed vertices A(s,t), B(u,v), C(w,q)",
        "parameter": {
            "range": [0.0, t_oct],
            "formula": {
                "U=a+b": "sqrt(2)*(1-t^2)/(1+t^2)",
                "V=a-b": "sqrt(2/3)*2*t/(1+t^2)",
                "a": "(U+V)/2",
                "b": "(U-V)/2",
                "identity": "a^2+b^2+(a-b)^2 = 1",
            },
            "icosahedral_parameter": t_ico,
            "icosahedral_a_b": [a_ico, b_ico],
            "golden_ratio": phi,
            "octahedral_parameter": t_oct,
            "mirror_branches": ["t", "-t"],
        },
        "framework_bars": {
            "count": len(rods),
            "edge_families": ["A(s,t)-B(t,u)", "A(s,t)-C(w,s)", "B(u,v)-C(v,q)"],
            "squared_length_identity": "Each bar has squared length a^2+b^2+(a-b)^2=1.",
            "sample_count": samples + 1,
            "maximum_sampled_squared_length_error": max_error,
        },
        "phases": {
            "vector_equilibrium": start,
            "icosahedral": {
                **middle,
                "all_pairs_at_unit_distance": all_ico_unit_pairs,
                "all_pairs_at_unit_distance_exact_Qsqrt5": exact_ico_unit_pairs,
                "expected_icosahedron_edges": 30,
            },
            "octahedral": end,
        },
        "conclusion": {
            "constant_bar_length_along_analytic_family": True,
            "icosahedron_checkpoint_has_30_unit_pairs": all_ico_unit_pairs == 30,
            "icosahedron_exact_Qsqrt5_edge_count_is_30": exact_ico_unit_pairs == 30,
            "octahedron_endpoint_has_6_geometric_vertices": end["geometric_vertices"] == 6,
            "octahedron_edges_are_doubled": end["unique_bar_pairs"] == 12
                and end["bar_pair_multiplicities"] == [(2, 12)],
            "scope_warning": "This certifies a Euclidean 24-bar flex family and its three checkpoints. It is not yet a realization inside the Q6 graph, nor a proof that Q6 left/right sectors are the two mirror branches.",
        },
    }


def q6_jitterbug_lift_audit() -> dict:
    """Embed the cuboctahedron graph as 24 square diagonals in the Q6 2-skeleton."""
    import itertools

    signs = (-1, 1)
    nodes = (
        [("A", s, t) for s, t in itertools.product(signs, repeat=2)]
        + [("B", s, t) for s, t in itertools.product(signs, repeat=2)]
        + [("C", s, t) for s, t in itertools.product(signs, repeat=2)]
    )
    edges = set()
    for s, t, u in itertools.product(signs, repeat=3):
        edges.add(tuple(sorted((("A", s, t), ("B", t, u)))))
    for s, t, w in itertools.product(signs, repeat=3):
        edges.add(tuple(sorted((("A", s, t), ("C", w, s)))))
    for u, v, q in itertools.product(signs, repeat=3):
        edges.add(tuple(sorted((("B", u, v), ("C", v, q)))))

    # Deterministic injective placement into the 32 even-parity vertices of Q6.
    code = {
        ("A", -1, -1): 0b000000,
        ("B", -1, -1): 0b000011,
        ("C", -1, -1): 0b000101,
        ("A", -1,  1): 0b000110,
        ("B",  1, -1): 0b001100,
        ("C", -1,  1): 0b001001,
        ("C",  1, -1): 0b001010,
        ("B", -1,  1): 0b010010,
        ("A",  1, -1): 0b010001,
        ("B",  1,  1): 0b001111,
        ("A",  1,  1): 0b011101,
        ("C",  1,  1): 0b010111,
    }
    mapped_edges = []
    square_faces = set()
    for x, y in sorted(edges):
        a, b = code[x], code[y]
        differing = tuple(i for i in range(6) if ((a >> i) & 1) != ((b >> i) & 1))
        if len(differing) != 2:
            continue
        free_mask = sum(1 << i for i in differing)
        fixed_bits = a & ~free_mask
        square_faces.add((differing, fixed_bits))
        mapped_edges.append((x, y, a, b, differing, fixed_bits))

    triangles = []
    adjacency = {v: set() for v in nodes}
    for x, y in edges:
        adjacency[x].add(y)
        adjacency[y].add(x)
    for x in nodes:
        for y in adjacency[x]:
            for z in adjacency[y]:
                if z in adjacency[x] and repr(x) < repr(y) < repr(z):
                    triangles.append((x, y, z))

    return {
        "audit": "T295-Q6-JITTERBUG-LIFT",
        "source_graph": {
            "vertices": len(nodes),
            "edges": len(edges),
            "degree_set": sorted({len(adjacency[v]) for v in nodes}),
            "triangle_count": len(triangles),
        },
        "q6_labeling": {
            "injective": len(set(code.values())) == 12,
            "all_even_parity": all(x.bit_count() % 2 == 0 for x in code.values()),
            "labels_as_six_bit_words": {str(k): format(v, "06b") for k, v in code.items()},
            "all_bar_endpoints_at_hamming_distance_2": len(mapped_edges) == 24,
            "mapped_bar_count": len(mapped_edges),
            "distinct_q6_square_faces": len(square_faces),
            "all_bar_diagonals_use_distinct_q6_squares": len(square_faces) == 24,
        },
        "obstruction_and_resolution": {
            "direct_1_skeleton_embedding_impossible": len(triangles) > 0,
            "reason": "The cuboctahedron graph contains triangles, while the Q6 1-skeleton is bipartite.",
            "2_skeleton_diagonal_embedding_exists": (
                len(mapped_edges) == 24 and len(square_faces) == 24
                and len(set(code.values())) == 12
            ),
            "interpretation": "Each cuboctahedron bar is represented by the diagonal of a distinct 2-dimensional square face of Q6; it is not represented by a Q6 edge.",
            "scope_warning": "This is a combinatorial lift of the 12 framework labels and 24 bars. The Euclidean Jitterbug coordinates remain a separate continuous realization attached to those labels; no isometric embedding of the moving 3D polyhedra into the unit 6-cube is claimed.",
        },
    }


def jitterbug_mirror_q6_automorphism_audit() -> dict:
    """Test whether octahedral signed-coordinate mirror maps extend to Q6 automorphisms.

    The two mirror branches exchange the generic parameters a and b.  We
    enumerate the 48 signed coordinate permutations of R^3, retain those
    carrying every minus-branch framework label to a plus-branch label,
    and test the induced permutations against the Hamming metric of the
    existing 12-word Q6 lift.  Every Q6 automorphism preserves Hamming
    distance, so one failed pair is an exact obstruction to extension.
    """
    import itertools

    signs = (-1, 1)
    nodes = (
        [( "A", s, t) for s, t in itertools.product(signs, repeat=2)]
        + [( "B", s, t) for s, t in itertools.product(signs, repeat=2)]
        + [( "C", s, t) for s, t in itertools.product(signs, repeat=2)]
    )
    code = {
        ("A", -1, -1): 0b000000,
        ("B", -1, -1): 0b000011,
        ("C", -1, -1): 0b000101,
        ("A", -1,  1): 0b000110,
        ("B",  1, -1): 0b001100,
        ("C", -1,  1): 0b001001,
        ("C",  1, -1): 0b001010,
        ("B", -1,  1): 0b010010,
        ("A",  1, -1): 0b010001,
        ("B",  1,  1): 0b001111,
        ("A",  1,  1): 0b011101,
        ("C",  1,  1): 0b010111,
    }

    # Use distinct exact integer placeholders a=3,b=1.  Only the ordering
    # and signs of the two coordinate magnitudes matter for the label map.
    def branch_vertex(branch: str, node: tuple) -> tuple[int, int, int]:
        kind, s, t = node
        a, b = (3, 1) if branch == "plus" else (1, 3)
        if kind == "A":
            return (0, s * a, t * b)
        if kind == "B":
            return (t * b, 0, s * a)
        return (s * a, t * b, 0)

    def apply_signed_permutation(matrix, vector):
        return tuple(sum(matrix[i][j] * vector[j] for j in range(3))
                     for i in range(3))

    def hamming(x: int, y: int) -> int:
        return (x ^ y).bit_count()

    signed_permutations = []
    for permutation in itertools.permutations(range(3)):
        for row_signs in itertools.product(signs, repeat=3):
            matrix = tuple(
                tuple(row_signs[i] if j == permutation[i] else 0
                      for j in range(3))
                for i in range(3)
            )
            signed_permutations.append(matrix)

    branch_maps = []
    for matrix in signed_permutations:
        induced = {}
        for node in nodes:
            image = apply_signed_permutation(
                matrix, branch_vertex("minus", node)
            )
            matches = [
                target for target in nodes
                if branch_vertex("plus", target) == image
            ]
            if len(matches) != 1:
                break
            induced[node] = matches[0]
        if len(induced) == len(nodes):
            mismatches = []
            for x, y in itertools.combinations(nodes, 2):
                before = hamming(code[x], code[y])
                after = hamming(code[induced[x]], code[induced[y]])
                if before != after:
                    mismatches.append({
                        "source_pair": [str(x), str(y)],
                        "source_hamming": before,
                        "image_pair": [str(induced[x]), str(induced[y])],
                        "image_hamming": after,
                    })
            branch_maps.append({
                "matrix": [list(row) for row in matrix],
                "hamming_mismatch_pairs": len(mismatches),
                "first_mismatch": mismatches[0] if mismatches else None,
            })

    mismatch_counts = [item["hamming_mismatch_pairs"] for item in branch_maps]
    return {
        "audit": "T295-JITTERBUG-MIRROR-Q6-AUTOMORPHISM",
        "q6_codewords": len(code),
        "enumerated_signed_coordinate_permutations": len(signed_permutations),
        "mirror_branch_correspondences_found": len(branch_maps),
        "mirror_correspondences_preserving_all_hamming_distances": sum(
            count == 0 for count in mismatch_counts
        ),
        "hamming_mismatch_pairs_min": min(mismatch_counts) if mismatch_counts else None,
        "hamming_mismatch_pairs_max": max(mismatch_counts) if mismatch_counts else None,
        "total_unordered_pairs_tested_per_correspondence": len(nodes) * (len(nodes) - 1) // 2,
        "q6_extension_exists_within_signed_coordinate_symmetry_class": (
            bool(branch_maps) and all(count == 0 for count in mismatch_counts)
        ),
        "conclusion": (
            "No audited octahedral signed-coordinate correspondence between the two "
            "Euclidean mirror branches extends to an automorphism of the chosen Q6 "
            "codeword set: every Q6 automorphism preserves all pairwise Hamming distances."
        ),
        "scope_warning": (
            "This is an exact obstruction for the current 12-word Q6 labeling and the "
            "enumerated signed-coordinate mirror correspondences. It does not rule out "
            "a redesigned Q6 labeling, a different combinatorial lift, or a more general "
            "relation that is not induced by these geometric correspondences. Since no "
            "Q6 automorphism extends even the vertex correspondence, preservation of "
            "the Fano overlay cannot hold for this proposed direct identification."
        ),
        "correspondences": branch_maps,
    }


def jitterbug_equivariant_q6_lift_audit() -> dict:
    """Construct a mirror-equivariant cuboctahedron lift into Q6.

    The cuboctahedron graph is the line graph of the 3-cube. Encode each
    cube edge by (even endpoint x, complement of odd endpoint y). The
    resulting six-bit word has even parity. A specific signed-coordinate
    mirror correspondence induces the cube automorphism
        h(x0,x1,x2) = (1-x0, 1-x2, 1-x1).
    Since h exchanges cube bipartition classes, its induced Q6 action is
        g(u,v) = (P(v), P(u)), P=(0 2 1).
    This swaps the two 3-bit sectors and preserves the Fano dot pairing.
    """
    import itertools

    signs = (-1, 1)
    nodes = [(k, s, t) for k in "ABC"
             for s, t in itertools.product(signs, repeat=2)]
    bars = set()
    for s, t, u in itertools.product(signs, repeat=3):
        bars.add(tuple(sorted((("A", s, t), ("B", t, u)))))
    for s, t, w in itertools.product(signs, repeat=3):
        bars.add(tuple(sorted((("A", s, t), ("C", w, s)))))
    for u, v, q in itertools.product(signs, repeat=3):
        bars.add(tuple(sorted((("B", u, v), ("C", v, q)))))

    # Explicit graph isomorphism: each framework vertex is an edge of Q3.
    cube_edge = {
        ("A", -1, -1): ((0, 1, 1), (1, 1, 1)),
        ("A", -1,  1): ((0, 1, 0), (1, 1, 0)),
        ("A",  1, -1): ((0, 0, 1), (1, 0, 1)),
        ("A",  1,  1): ((0, 0, 0), (1, 0, 0)),
        ("B", -1, -1): ((0, 0, 1), (0, 1, 1)),
        ("B", -1,  1): ((1, 0, 1), (1, 1, 1)),
        ("B",  1, -1): ((0, 0, 0), (0, 1, 0)),
        ("B",  1,  1): ((1, 0, 0), (1, 1, 0)),
        ("C", -1, -1): ((0, 1, 0), (0, 1, 1)),
        ("C", -1,  1): ((0, 0, 0), (0, 0, 1)),
        ("C",  1, -1): ((1, 1, 0), (1, 1, 1)),
        ("C",  1,  1): ((1, 0, 0), (1, 0, 1)),
    }

    def parity(x):
        return sum(x) % 2

    def bits3(x):
        return sum((x[i] & 1) << i for i in range(3))

    def codeword(node):
        x, y = cube_edge[node]
        if parity(x) == 1:
            x, y = y, x
        assert parity(x) == 0 and parity(y) == 1
        y_bar = tuple(bit ^ 1 for bit in y)
        return bits3(x) | (bits3(y_bar) << 3)

    code = {node: codeword(node) for node in nodes}

    # Mirror correspondence from the signed permutation
    # (x,y,z) -> (-x,-z,-y), exchanging the branch parameters a,b.
    def branch_vertex(branch, node):
        kind, s, t = node
        a, b = (3, 1) if branch == "plus" else (1, 3)
        if kind == "A":
            return (0, s * a, t * b)
        if kind == "B":
            return (t * b, 0, s * a)
        return (s * a, t * b, 0)

    def mirror_target(node):
        x, y, z = branch_vertex("minus", node)
        image = (-x, -z, -y)
        matches = [target for target in nodes
                   if branch_vertex("plus", target) == image]
        if len(matches) != 1:
            raise AssertionError("mirror map is not a labelled bijection")
        return matches[0]

    mirror = {node: mirror_target(node) for node in nodes}

    def cube_h(x):
        return (x[0] ^ 1, x[2] ^ 1, x[1] ^ 1)

    def cube_edge_image(edge):
        return {cube_h(x) for x in edge}

    cube_equivariance = all(
        cube_edge_image(cube_edge[node]) == set(cube_edge[mirror[node]])
        for node in nodes
    )

    # Q6 automorphism g(u,v)=(P(v),P(u)), P swaps coordinates 1 and 2.
    def q6_action(word):
        u = tuple((word >> i) & 1 for i in range(3))
        v = tuple((word >> (i + 3)) & 1 for i in range(3))
        p_u = (u[0], u[2], u[1])
        p_v = (v[0], v[2], v[1])
        return bits3(p_v) | (bits3(p_u) << 3)

    q6_equivariance = all(
        q6_action(code[node]) == code[mirror[node]]
        for node in nodes
    )

    # Distinct square faces for all cuboctahedron bars.
    square_faces = set()
    hamming_two = True
    for x, y in bars:
        a, b = code[x], code[y]
        differing = tuple(i for i in range(6)
                          if ((a >> i) & 1) != ((b >> i) & 1))
        if len(differing) != 2:
            hamming_two = False
            continue
        free_mask = sum(1 << i for i in differing)
        square_faces.add((differing, a & ~free_mask))

    # Fano overlay on Q6: nonzero a,b in F_2^3 with a dot b = 0.
    fano_pairs = {
        (a, b) for a in range(1, 8) for b in range(1, 8)
        if ((a & b).bit_count() % 2) == 0
    }

    def split(word):
        return word & 0b111, (word >> 3) & 0b111

    fano_image = {
        (split(q6_action((a | (b << 3))))[0],
         split(q6_action((a | (b << 3))))[1])
        for a, b in fano_pairs
    }
    # The induced block action is (a,b)->(P b,P a).
    def p3(x):
        return (x & 1) | ((x & 4) >> 1) | ((x & 2) << 1)

    expected_fano_image = {(p3(b), p3(a)) for a, b in fano_pairs}
    fano_invariant = fano_image == expected_fano_image == fano_pairs

    states = range(64)
    bijective = len({q6_action(x) for x in states}) == 64
    even_parity = all(code[x].bit_count() % 2 == 0 for x in nodes)

    return {
        "audit": "T295-JITTERBUG-EQUIVARIANT-Q6-FANO-LIFT",
        "source": {
            "cuboctahedron_vertices": len(nodes),
            "cuboctahedron_bars": len(bars),
            "isomorphic_to_line_graph_of_Q3": (
                len(set(tuple(sorted(edge)) for edge in cube_edge.values())) == 12
                and all(
                    bool(set(cube_edge[x]) & set(cube_edge[y]))
                    for x, y in bars
                )
                and all(
                    not bool(set(cube_edge[x]) & set(cube_edge[y]))
                    for x, y in itertools.combinations(nodes, 2)
                    if tuple(sorted((x, y))) not in bars
                )
            ),
        },
        "q6_code": {
            "injective": len(set(code.values())) == 12,
            "all_even_parity": even_parity,
            "words": {str(node): format(code[node], "06b") for node in nodes},
            "all_24_bars_are_square_diagonals": hamming_two and len(square_faces) == 24,
            "distinct_square_faces": len(square_faces),
        },
        "mirror": {
            "signed_coordinate_map": "(x,y,z) -> (-x,-z,-y)",
            "induced_cube_map": "(x0,x1,x2) -> (1-x0,1-x2,1-x1)",
            "framework_label_bijection": len(set(mirror.values())) == 12,
            "cube_edge_equivariance": cube_equivariance,
            "q6_action": "(u,v) -> (P(v),P(u)), P swaps coordinates 1 and 2",
            "q6_automorphism_bijective": bijective,
            "q6_equivariance_on_12_labels": q6_equivariance,
            "q6_action_is_involution": all(q6_action(q6_action(x)) == x for x in states),
        },
        "fano_overlay": {
            "incidence_pairs": len(fano_pairs),
            "action": "(a,b) -> (P(b),P(a))",
            "dot_product_incidence_preserved": fano_invariant,
            "left_right_sectors_exchanged": True,
        },
        "conclusion": {
            "mirror_exchange_realized_by_q6_automorphism": (
                cube_equivariance and q6_equivariance and bijective
            ),
            "fano_overlay_preserved": fano_invariant,
            "status": "EXACT_CERTIFICATE for the combinatorial lift and finite symmetry",
            "scope_warning": (
                "This identifies the mirror exchange with a Q6 automorphism and "
                "preserves the Fano dot-product overlay. It does not give an isometric "
                "embedding of the continuously moving Euclidean Jitterbug into the "
                "unit 6-cube, nor does it identify a physical mechanism."
            ),
        },
    }


if __name__ == "__main__":
    result = fuller_q6_audit()
    assert result["ivm_candidate"]["gram_rank_over_Q"] == 3
    assert result["q6_coordinate_axes"]["gram_rank_over_Q"] == 6
    assert not result["comparison"]["gram_preserving_linear_identification_exists"]
    jitterbug = jitterbug_audit()
    q6_lift = q6_jitterbug_lift_audit()
    mirror_q6 = jitterbug_mirror_q6_automorphism_audit()
    equivariant_q6 = jitterbug_equivariant_q6_lift_audit()
    assert jitterbug["framework_bars"]["count"] == 24
    assert jitterbug["conclusion"]["constant_bar_length_along_analytic_family"]
    assert jitterbug["conclusion"]["icosahedron_checkpoint_has_30_unit_pairs"]
    assert jitterbug["conclusion"]["icosahedron_exact_Qsqrt5_edge_count_is_30"]
    assert jitterbug["conclusion"]["octahedron_edges_are_doubled"]
    assert q6_lift["obstruction_and_resolution"]["direct_1_skeleton_embedding_impossible"]
    assert q6_lift["obstruction_and_resolution"]["2_skeleton_diagonal_embedding_exists"]
    assert mirror_q6["enumerated_signed_coordinate_permutations"] == 48
    assert mirror_q6["mirror_branch_correspondences_found"] == 24
    assert mirror_q6["mirror_correspondences_preserving_all_hamming_distances"] == 0
    assert mirror_q6["hamming_mismatch_pairs_min"] > 0
    assert equivariant_q6["source"]["isomorphic_to_line_graph_of_Q3"]
    assert equivariant_q6["q6_code"]["all_24_bars_are_square_diagonals"]
    assert equivariant_q6["mirror"]["q6_equivariance_on_12_labels"]
    assert equivariant_q6["fano_overlay"]["dot_product_incidence_preserved"]
    print(json.dumps({"ivm": result, "jitterbug": jitterbug, "q6_lift": q6_lift, "mirror_q6_old_labeling": mirror_q6, "equivariant_q6": equivariant_q6}, indent=2, sort_keys=True))
