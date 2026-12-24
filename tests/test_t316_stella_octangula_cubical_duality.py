import importlib.util
from pathlib import Path
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "audits" / "t316_stella_octangula_cubical_duality.py"
SPEC = importlib.util.spec_from_file_location("t316_stella_octangula_cubical_duality", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


class StellaOctangulaCubicalDualityTests(unittest.TestCase):
    def test_exact_local_geometry_and_incidence(self):
        result = MODULE.audit()
        self.assertEqual(result["status"], "PASS_EXACT_STELLA_OCTANGULA_CUBICAL_DUALITY")
        self.assertEqual(result["cube"]["edges"], 12)
        self.assertEqual(result["cube"]["square_faces"], 6)
        self.assertEqual(result["tetrahedra"]["each_volume"], "8/3")
        self.assertEqual(result["central_octahedron"]["volume"], "4/3")
        self.assertEqual(result["central_octahedron"]["vertices"], 6)
        self.assertEqual(result["central_octahedron"]["edges"], 12)
        self.assertEqual(result["central_octahedron"]["triangular_faces"], 8)
        self.assertEqual(result["cube_edges_between_tetrahedra"], 12)
        self.assertEqual(result["opposite_body_diagonals_between_tetrahedra"], 4)
        self.assertEqual(result["union_volume_ratio"], "1/2")


if __name__ == "__main__":
    unittest.main()
