import importlib.util
from pathlib import Path
import unittest

MODULE_PATH = (Path(__file__).resolve().parents[1] / "scripts"
               / "q6_batyrev_ahk_degree_one_surjection.py")
SPEC = importlib.util.spec_from_file_location(
    "q6_batyrev_ahk_degree_one_surjection", MODULE_PATH)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


class TestDegreeOneBatyrevAHKSurjection(unittest.TestCase):
    def test_exact_degree_one_surjection_certificate(self):
        data = MODULE.certificate()
        self.assertEqual(data["source_lattice_points"], 2932)
        self.assertEqual(data["source_degree_one_quotient_dimension"], 2926)
        self.assertEqual(data["target_ray_count"], 62)
        self.assertEqual(data["target_degree_one_dimension"], 57)
        self.assertEqual(len(data["selected_source_points"]), 57)
        self.assertEqual(len(data["pivot_source_points"]), 6)
        self.assertTrue(data["jacobian_compatibility_all_exact"])
        self.assertEqual(data["jacobian_compatibility_checks"], 57)

    def test_pivot_matrix_is_unimodular(self):
        data = MODULE.certificate()
        q = data["pivot_affine_matrix"]
        qinv = [[MODULE.Fraction(v) for v in row]
                for row in data["pivot_affine_matrix_inverse"]]
        for i in range(6):
            for j in range(6):
                value = sum(MODULE.Fraction(q[i][k]) * qinv[k][j]
                            for k in range(6))
                self.assertEqual(value, MODULE.Fraction(int(i == j)))

    def test_chosen_linear_map_fails_multiplicativity_exactly(self):
        data = MODULE.certificate()
        witness = data["multiplicativity"]["source_degree_two_binomial_witness"]
        left = witness["selected_left"]
        right = witness["selected_right"]
        pivot = witness["pivot_left"]
        zero = witness["zero_image_right"]
        self.assertEqual([a + b for a, b in zip(left, right)],
                         [a + b for a, b in zip(pivot, zero)])
        self.assertFalse(data["multiplicativity"]["extends_to_algebra_homomorphism"])
        self.assertTrue(data["multiplicativity"]["target_rays_form_chain"])

    def test_target_basis_eliminates_five_singleton_rays(self):
        data = MODULE.certificate()
        self.assertEqual(len(data["target_basis"]), 57)
        self.assertFalse(any(len(s) == 1 and s[0] <= 5
                             for s in data["target_basis"]))


if __name__ == "__main__":
    unittest.main()
