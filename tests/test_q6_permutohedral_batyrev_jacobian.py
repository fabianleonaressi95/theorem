import importlib.util
from pathlib import Path
import unittest

# Regression coverage for the exact Giesler face-resolution dimensions.

MODULE_PATH = Path(__file__).resolve().parents[1] / "scripts" / "q6_permutohedral_batyrev_jacobian.py"
SPEC = importlib.util.spec_from_file_location("q6_permutohedral_batyrev_jacobian", MODULE_PATH)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


class TestQ6PermutohedralBatyrevJacobian(unittest.TestCase):
    def test_exact_lattice_counts_and_fan(self):
        data = MODULE.certificate()
        self.assertEqual(data["lattice_point_count"], 2932)
        self.assertEqual(data["interior_lattice_point_count"], 560)
        self.assertEqual(data["facet_count"], 62)

    def test_unimodular_affine_span_witness(self):
        data = MODULE.certificate()
        self.assertEqual(data["difference_determinant"], 1)

    def test_degree_one_jacobian_dimensions(self):
        data = MODULE.certificate()
        self.assertEqual(data["jacobian_degree_one"]["ambient_dimension"], 2932)
        self.assertEqual(data["jacobian_degree_one"]["number_of_independent_generators"], 6)
        self.assertEqual(data["jacobian_degree_one"]["quotient_dimension"], 2926)
        self.assertEqual(data["interior_module_degree_one_dimension"], 560)

    def test_exact_second_interior_jacobian_layer(self):
        certificate = MODULE.certificate()
        data = certificate["interior_module_degree_two"]
        self.assertEqual(data["twice_polytope_lattice_point_count"], 62683)
        self.assertEqual(data["twice_polytope_interior_lattice_point_count"], 27281)
        self.assertEqual(len(data["twice_polytope_facet_relative_interior_counts"]), 62)
        self.assertEqual(data["sum_twice_polytope_facet_relative_interior_counts"], 18722)
        self.assertEqual(set(data["twice_polytope_facet_relative_interior_counts"].values()), {49, 79, 1281})
        self.assertEqual(certificate["interior_module_face_resolution"]["interior_module_degree_two_dimension"], 23289)

    def test_full_jacobian_degree_two_complete_intersection_count(self):
        data = MODULE.certificate()
        self.assertEqual(data["full_jacobian_degree_two_ambient"]["lattice_point_count"], 62683)
        self.assertEqual(data["full_jacobian_degree_two_dimension"], 45106)

    def test_exact_degree_three_interior_module_face_resolution(self):
        data = MODULE.certificate()
        self.assertEqual(data["interior_module_degree_three_ambient"]["lattice_point_count"], 415144)
        self.assertEqual(data["interior_module_degree_three_ambient"]["interior_lattice_point_count"], 238292)
        self.assertEqual(data["interior_module_degree_three_dimension"], 67984)
        self.assertEqual(data["interior_module_degree_three_relation_rank"], 170308)
        resolution = data["interior_module_face_resolution"]
        self.assertEqual(resolution["sum_facet_relative_interior_counts"], 632)
        self.assertEqual(resolution["sum_facet_D_degree_two_dimensions"], 15562)
        self.assertEqual(resolution["codimension_two_face_count"], 540)
        self.assertEqual(resolution["sum_codimension_two_face_relative_interior_counts"], 540)

    def test_all_facet_generators_are_supported(self):
        data = MODULE.certificate()
        self.assertEqual(len(data["facet_checks"]), 62)
        self.assertTrue(all(row["nonnegative"] for row in data["facet_checks"]))
        self.assertTrue(all(row["zero_count"] > 0 for row in data["facet_checks"]))


if __name__ == "__main__":
    unittest.main()
