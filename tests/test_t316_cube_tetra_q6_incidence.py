import importlib.util
from pathlib import Path
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "audits" / "t316_cube_tetra_q6_incidence.py"
SPEC = importlib.util.spec_from_file_location("t316_cube_tetra_q6_incidence", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


class T316CubeTetraQ6IncidenceTests(unittest.TestCase):
    def test_exact_audit(self):
        result = MODULE.audit()
        self.assertEqual(result["status"], "PASS_EXACT_TETRAHEDRAL_PARITY_INCIDENCE")
        self.assertEqual(result["GL3_2_order"], 168)
        self.assertEqual(result["covector_stabilizer_order"], 24)
        self.assertEqual(result["mixed_orbit_sizes_under_S4xS4"], [9, 12, 12, 16])
        self.assertEqual(result["incidence_matrix_even_odd"], [[9, 12], [12, 16]])
        self.assertEqual(result["left_tetrahedron_degrees"], [21, 28])
        self.assertEqual(result["right_tetrahedron_degrees"], [21, 28])
        self.assertEqual(result["tetrahedron_to_cube_volume_ratio"], "1/3")


if __name__ == "__main__":
    unittest.main()
