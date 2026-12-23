"""Independent regression check for the frozen T352 integral section."""
import json
import sys
import unittest
from pathlib import Path

from sympy import Matrix

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts" / "audits"))

from t348_integral_equivariant_section import build_reduced_integral_system


CERTIFICATE = ROOT / "research" / "t353_frozen_integral_section" / "certificate.json"


class T353FrozenIntegralSectionTests(unittest.TestCase):
    def test_frozen_witness_is_an_exact_integral_equivariant_section(self):
        data = json.loads(CERTIFICATE.read_text(encoding="utf-8"))
        self.assertEqual(data["subgroup_generator"], [-1, 1])
        self.assertEqual(data["subgroup_order"], 2)
        self.assertEqual(data["integer_system_shape"], [135, 54])

        C = Matrix(data["kernel_coordinate_matrix_C"])
        R_frozen = Matrix(data["explicit_section_matrix_R"])
        self.assertEqual(C.shape, (6, 9))
        self.assertEqual(R_frozen.shape, (15, 9))
        self.assertTrue(all(value.q == 1 for value in C))
        self.assertTrue(all(value.q == 1 for value in R_frozen))

        M, b, group_order, P, R0, K = build_reduced_integral_system(
            generator_parameters=[(-1, 1)]
        )
        self.assertEqual(group_order, 24)
        self.assertEqual(M.shape, (135, 54))
        self.assertEqual(b.shape, (135, 1))

        R_rebuilt = R0 + K * C
        self.assertEqual(R_rebuilt, R_frozen)
        self.assertEqual(P * R_frozen, Matrix.eye(9))

        # The 135 rows encode all entries of T2(s)R - R S(s) = 0.
        x = Matrix(54, 1, list(C))
        self.assertEqual(M * x, b)

        self.assertTrue(data["identities_reported_by_T352"]["P_times_R_equals_I9"])
        self.assertTrue(data["identities_reported_by_T352"]["intertwining_system_Mx_equals_b"])
        self.assertEqual(data["classification"], "EXACT_CERTIFICATE")


if __name__ == "__main__":
    unittest.main()
