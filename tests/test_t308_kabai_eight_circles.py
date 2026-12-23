import unittest
from fractions import Fraction as F
from itertools import permutations

from scripts.audit_t308_kabai_eight_circles import (
    VERTICES, audit, circle_family, dot, permutation_matrix,
    permutation_sign, mat_transpose, mat_mul, det3, IDENTITY,
    mat_vec, scale_matrix, compose_permutations, proper_rotation_matrix,
)


class T308KabaiEightCirclesTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = audit()

    def test_regular_tetrahedron_exact_metric(self):
        self.assertEqual([dot(v, v) for v in VERTICES], [F(3)] * 4)
        for i in range(4):
            for j in range(4):
                self.assertEqual(dot(VERTICES[i], VERTICES[j]),
                                 F(3) if i == j else F(-1))

    def test_eight_circle_sections_and_radii(self):
        self.assertEqual(len(circle_family()), 8)
        self.assertEqual(self.result["circle_radius_squared"], "8/3")
        self.assertEqual(
            self.result["unit_sphere_normalized_circle_radius_squared"], "8/9"
        )

    def test_kabai_circle_intersection_graph_is_k2222(self):
        self.assertEqual(self.result['circle_intersection_graph'], 'K_{2,2,2,2}')
        self.assertEqual(self.result['intersecting_circle_pairs'], 24)
        self.assertEqual(self.result['disjoint_circle_pairs'], 4)
        self.assertEqual(self.result['intersection_points_per_intersecting_pair'], 2)

    def test_three_circle_incidence_at_each_tetra_vertex(self):
        circles = circle_family()
        for j, vertex in enumerate(VERTICES):
            hits = [(i, eps) for i, eps in circles
                    if dot(VERTICES[i], vertex) == eps]
            self.assertEqual(len(hits), 3)
            self.assertTrue(all(i != j and eps == -1 for i, eps in hits))

    def test_three_antipodal_circle_incidence(self):
        circles = circle_family()
        for j, vertex in enumerate(VERTICES):
            antipode = tuple(-x for x in vertex)
            hits = [(i, eps) for i, eps in circles
                    if dot(VERTICES[i], antipode) == eps]
            self.assertEqual(len(hits), 3)
            self.assertTrue(all(i != j and eps == 1 for i, eps in hits))

    def test_all_24_permutations_give_orthogonal_Q_and_proper_rho(self):
        for p in permutations(range(4)):
            sign = permutation_sign(p)
            q = permutation_matrix(p)
            self.assertEqual(mat_mul(mat_transpose(q), q), IDENTITY)
            self.assertEqual(det3(q), sign)
            rho = scale_matrix(q, sign)
            self.assertEqual(mat_mul(mat_transpose(rho), rho), IDENTITY)
            self.assertEqual(det3(rho), F(1))
            for i in range(4):
                self.assertEqual(mat_vec(rho, VERTICES[i]),
                                 tuple(sign * x for x in VERTICES[p[i]]))

    def test_t306_style_s4_action_preserves_eight_circle_family(self):
        for p in permutations(range(4)):
            sign = permutation_sign(p)
            rho = scale_matrix(permutation_matrix(p), sign)
            for i in range(4):
                image_normal = mat_vec(rho, VERTICES[i])
                self.assertIn(image_normal, (VERTICES[p[i]],
                                             tuple(-x for x in VERTICES[p[i]])))
        self.assertEqual(self.result["s4_permutations_checked"], 24)
        self.assertTrue(self.result["proper_rotation_s4_circle_invariance"])

    def test_s4_representation_law_and_all_circle_planes(self):
        perms = tuple(permutations(range(4)))
        rho = {p: proper_rotation_matrix(p) for p in perms}
        circles = set(circle_family())
        checks = 0
        for p in perms:
            sign = permutation_sign(p)
            for q in perms:
                composed = compose_permutations(p, q)
                self.assertEqual(mat_mul(rho[p], rho[q]), rho[composed])
                checks += 1
            for i in range(4):
                for eps in (-1, 1):
                    self.assertIn((p[i], int(sign * eps)), circles)
        self.assertEqual(checks, 576)
        self.assertEqual(self.result["s4_representation_product_checks"], 576)

    def test_kabai_wolfram_extract_similarity_invariants(self):
        self.assertEqual(self.result['source_face_triangle_edge_length_squared'], '1')
        self.assertEqual(self.result['source_circumsphere_radius_squared'], '3/8')
        self.assertEqual(self.result['source_face_circle_radius_squared'], '1/3')
        self.assertEqual(self.result['source_face_plane_distance_squared'], '1/24')
        self.assertEqual(self.result['source_to_T308_similarity_factor_squared'], 8)
        self.assertEqual(self.result['source_to_T308_similarity_factor'], '2*sqrt(2)')
        self.assertEqual(self.result['source_scaled_sphere_radius_squared'], 3)
        self.assertEqual(self.result['source_scaled_face_circle_radius_squared'], '8/3')
        self.assertEqual(self.result['source_scaled_face_plane_distance_squared'], '1/3')
        self.assertEqual(self.result['source_circle_to_sphere_radius_squared_ratio'], '8/9')

    def test_no_claim_of_full_notebook_identity_or_continuous_motion(self):
        self.assertEqual(
            self.result["model_status"],
            "EXACT_SIMILARITY_TO_SUPPLIED_KABAI_CODE_EXTRACT_FULL_NOTEBOOK_PENDING",
        )
        self.assertEqual(self.result["epistemic"]["PROVED"], [])
        self.assertIn(
            "independently_retrieve_complete_original_Wolfram_notebook_source",
            self.result["epistemic"]["OPEN"],
        )
        self.assertIn(
            "continuous_extended_Jitterbug_kinematic_realization",
            self.result["epistemic"]["OPEN"],
        )


if __name__ == "__main__":
    unittest.main()
