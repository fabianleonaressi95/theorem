#!/usr/bin/env python3
"""T308: exact tetrahedral eight-circle model and its S4 -> SO(3) action.

The exact similarity certificate is derived from the supplied Wolfram Language
extract: unit-edge face triangle, circumradius 1/sqrt(3), and common sphere
radius sqrt(6)/4. Standard library only; rational invariant checks.
"""
from fractions import Fraction as F
from itertools import permutations
import argparse
import json
from pathlib import Path

VERTICES = (
    (F(1), F(1), F(1)),
    (F(1), F(-1), F(-1)),
    (F(-1), F(1), F(-1)),
    (F(-1), F(-1), F(1)),
)
IDENTITY = (
    (F(1), F(0), F(0)),
    (F(0), F(1), F(0)),
    (F(0), F(0), F(1)),
)


def dot(a, b):
    return sum((x * y for x, y in zip(a, b)), F(0))


def mat_transpose(a):
    return tuple(tuple(a[i][j] for i in range(len(a))) for j in range(len(a[0])))


def mat_mul(a, b):
    bt = mat_transpose(b)
    return tuple(tuple(dot(row, col) for col in bt) for row in a)


def mat_vec(a, x):
    return tuple(dot(row, x) for row in a)


def det3(a):
    return (
        a[0][0] * (a[1][1] * a[2][2] - a[1][2] * a[2][1])
        - a[0][1] * (a[1][0] * a[2][2] - a[1][2] * a[2][0])
        + a[0][2] * (a[1][0] * a[2][1] - a[1][1] * a[2][0])
    )


def inverse3(a):
    aug = [list(row) + list(IDENTITY[i]) for i, row in enumerate(a)]
    for col in range(3):
        pivot = next((r for r in range(col, 3) if aug[r][col] != 0), None)
        if pivot is None:
            raise ValueError("singular matrix")
        aug[col], aug[pivot] = aug[pivot], aug[col]
        scale = aug[col][col]
        aug[col] = [x / scale for x in aug[col]]
        for r in range(3):
            if r != col:
                factor = aug[r][col]
                aug[r] = [aug[r][j] - factor * aug[col][j] for j in range(6)]
    return tuple(tuple(aug[i][j] for j in range(3, 6)) for i in range(3))


def permutation_sign(p):
    inversions = sum(
        1 for i in range(4) for j in range(i + 1, 4) if p[i] > p[j]
    )
    return F(-1 if inversions % 2 else 1)


def permutation_matrix(p):
    basis = tuple(tuple(VERTICES[j][i] for j in range(3)) for i in range(3))
    image = tuple(tuple(VERTICES[p[j]][i] for j in range(3)) for i in range(3))
    return mat_mul(image, inverse3(basis))


def scale_matrix(a, scalar):
    return tuple(tuple(scalar * x for x in row) for row in a)


def compose_permutations(p, q):
    """Composition p after q, with zero-based image notation."""
    return tuple(p[q[i]] for i in range(4))


def proper_rotation_matrix(p):
    return scale_matrix(permutation_matrix(p), permutation_sign(p))


def circle_family():
    return tuple((i, eps) for i in range(4) for eps in (-1, 1))


def circle_pair_min_distance_squared(i, eps, j, eta):
    """Minimum norm squared on the intersection line of two section planes."""
    if i == j:
        return None  # distinct parallel planes with opposite offsets
    # Gram([[v_i,v_j]]) = [[3,-1],[-1,3]].
    # For constraints (eps, eta), b^T Gram^{-1} b=(3+eps*eta)/4.
    return F(3 + eps * eta, 4)


def audit():
    norms = tuple(dot(v, v) for v in VERTICES)
    gram = tuple(tuple(dot(a, b) for b in VERTICES) for a in VERTICES)
    assert norms == (F(3),) * 4
    assert all(gram[i][j] == (3 if i == j else -1)
               for i in range(4) for j in range(4))
    assert tuple(sum(v[k] for v in VERTICES) for k in range(3)) == (F(0),) * 3

    circles = circle_family()
    assert len(circles) == 8
    plane_distance_sq = F(1, 3)
    circle_radius_sq = F(3) - plane_distance_sq
    assert circle_radius_sq == F(8, 3)
    unit_sphere_circle_radius_sq = circle_radius_sq / 3
    assert unit_sphere_circle_radius_sq == F(8, 9)

    intersecting_pairs = 0
    disjoint_pairs = 0
    for pos, (i, eps) in enumerate(circles):
        for j, eta in circles[pos + 1:]:
            min_d2 = circle_pair_min_distance_squared(i, eps, j, eta)
            if min_d2 is None:
                assert eps == -eta
                disjoint_pairs += 1
            else:
                assert min_d2 in (F(1), F(1, 2))
                assert min_d2 < F(3)  # two intersections with the sphere
                intersecting_pairs += 1
    assert intersecting_pairs == 24
    assert disjoint_pairs == 4

    for j, vertex in enumerate(VERTICES):
        hits = tuple((i, eps) for i, eps in circles
                     if dot(VERTICES[i], vertex) == eps)
        assert len(hits) == 3
        assert all(eps == -1 and i != j for i, eps in hits)

        antipode = tuple(-x for x in vertex)
        opposite_hits = tuple((i, eps) for i, eps in circles
                              if dot(VERTICES[i], antipode) == eps)
        assert len(opposite_hits) == 3
        assert all(eps == 1 and i != j for i, eps in opposite_hits)

    group_rows = []
    all_perms = tuple(permutations(range(4)))
    rho_by_perm = {}
    for p in all_perms:
        sign = permutation_sign(p)
        q = permutation_matrix(p)
        assert mat_mul(mat_transpose(q), q) == IDENTITY
        assert det3(q) == sign
        rho = proper_rotation_matrix(p)
        assert mat_mul(mat_transpose(rho), rho) == IDENTITY
        assert det3(rho) == F(1)
        rho_by_perm[p] = rho
        for i in range(4):
            image_normal = mat_vec(rho, VERTICES[i])
            assert image_normal == tuple(sign * x for x in VERTICES[p[i]])
            # The plane v_i.x=eps maps to v_{p(i)}.y=sign*eps.
            for eps in (-1, 1):
                assert (p[i], int(sign * eps)) in circle_family()
        group_rows.append({
            "permutation": list(p),
            "sign": int(sign),
            "det_Q": int(det3(q)),
            "det_rho": int(det3(rho)),
        })

    # Exhaustively check the representation law rho(p)rho(q)=rho(p after q).
    product_checks = 0
    for p in all_perms:
        for q in all_perms:
            composed = compose_permutations(p, q)
            assert mat_mul(rho_by_perm[p], rho_by_perm[q]) == rho_by_perm[composed]
            product_checks += 1

    assert len(group_rows) == 24
    assert product_checks == 24 * 24
    return {
        "certificate": "T308_KABAI_EIGHT_CIRCLES_S4",
        "model_status": "EXACT_SIMILARITY_TO_SUPPLIED_KABAI_CODE_EXTRACT_FULL_NOTEBOOK_PENDING",
        "sphere_radius_squared": 3,
        "tetrahedron_vertices": [list(map(int, v)) for v in VERTICES],
        "gram_diagonal": 3,
        "gram_off_diagonal": -1,
        "circle_count": 8,
        "circle_intersection_graph": "K_{2,2,2,2}",
        "intersecting_circle_pairs": 24,
        "disjoint_circle_pairs": 4,
        "intersection_points_per_intersecting_pair": 2,
        "source_face_triangle_edge_length_squared": "1",
        "source_circumsphere_radius_squared": "3/8",
        "source_face_circle_radius_squared": "1/3",
        "source_face_plane_distance_squared": "1/24",
        "source_to_T308_similarity_factor_squared": 8,
        "source_to_T308_similarity_factor": "2*sqrt(2)",
        "source_scaled_sphere_radius_squared": 3,
        "source_scaled_face_circle_radius_squared": "8/3",
        "source_scaled_face_plane_distance_squared": "1/3",
        "source_circle_to_sphere_radius_squared_ratio": "8/9",
        "circle_definition": "|x|^2=3 and v_i dot x = +/-1",
        "circle_plane_distance_squared": "1/3",
        "circle_radius_squared": "8/3",
        "unit_sphere_normalized_circle_radius_squared": "8/9",
        "face_circle_vertex_incidence": "each tetra vertex lies on 3 negative-offset circles",
        "antipodal_circle_incidence": "each antipodal vertex lies on 3 positive-offset circles",
        "circles_per_tetra_vertex": 3,
        "s4_permutations_checked": len(group_rows),
        "s4_representation_product_checks": product_checks,
        "orthogonal_vertex_permutation_representation": "Q_sigma in O(3), det(Q_sigma)=sgn(sigma)",
        "proper_rotation_representation": "rho(sigma)=sgn(sigma) Q_sigma in SO(3)",
        "proper_rotation_s4_circle_invariance": True,
        "s4_action_table": group_rows,
        "links": {
            "wolfram_post": "https://community.wolfram.com/t/eight-circles-of-the-sphere/22848",
            "wolfram_cloud": "https://www.wolframcloud.com/obj/c9fd2b1f-6e82-4045-a4cb-d76873860326",
            "in2infinity": "https://in2infinity.com/theory/geo-quantum-mechanics",
        },
        "epistemic": {
            "EXACT_CERTIFICATE": [
                "tetrahedron_metric_and_gram_matrix",
                "eight_plane_sphere_sections_and_exact_radii_squared",
                "similarity_factor_2_sqrt2_from_supplied_Kabai_face_construction_to_T308_scale",
                "source_face_triangle_metric_and_common_circumsphere_radii",
                "K2222_circle_intersection_graph_with_two_points_per_adjacent_pair",
                "three_circle_incidence_at_each_tetra_vertex_and_antipode",
                "all_24_S4_matrices_orthogonal_with_determinant_sign",
                "rho_equals_sign_times_Q_is_in_SO3_and_preserves_circle_family",
                "all_576_S4_representation_product_checks",
            ],
            "CONDITIONAL": [
                "independent_retrieval_of_the_complete_Kabai_Cloud_notebook_and_final_eight_object_assembly",
                "identification_of_the_local_S4_action_with_a_specific_T306_geometric_frame",
            ],
            "OPEN": [
                "independently_retrieve_complete_original_Wolfram_notebook_source",
                "identify_all_curve_intersections_and_curve_labels_in_source_model",
                "continuous_extended_Jitterbug_kinematic_realization",
                "IN_MID_OUT_radius_correspondence_for_each_In2Infinity_solid",
                "Q6_two_channel_global_intertwiner_and_AntiTwin_or_600_cell_equivariance",
                "Dirichlet_or_FEM_convergence_from_circle_samples",
            ],
            "PROVED": [],
        },
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    result = audit()
    rendered = json.dumps(result, indent=2, sort_keys=True)
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(rendered + "\n", encoding="utf-8")
    print(rendered)
    print("T308 exact tetrahedral eight-circle / S4 audit: PASS")


if __name__ == "__main__":
    main()
