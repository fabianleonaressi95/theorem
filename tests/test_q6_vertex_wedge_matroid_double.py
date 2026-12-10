import importlib.util
from pathlib import Path
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "audits" / "q6_vertex_wedge_matroid_double.py"
SPEC = importlib.util.spec_from_file_location("q6_vertex_wedge_matroid_double", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


class TestT244VertexWedgeMatroidDouble(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.certificate = MODULE.main()

    def test_exact_chain_and_matroid_ranks(self):
        c = self.certificate
        self.assertTrue(c["chain_certificates"]["D1_D0_zero"])
        self.assertTrue(c["chain_certificates"]["D2_D1_zero"])
        self.assertEqual(c["matroid"]["rank"], 129)
        self.assertEqual(c["matroid"]["nullity"], 111)
        self.assertTrue(c["matroid"]["connected"])

    def test_vertex_only_pushout_and_pl_f_vector(self):
        d = self.certificate["double"]
        self.assertEqual(d["intersection_f_vector"], [64, 0, 0])
        self.assertEqual(d["barycentric_f_vector"], [928, 4608, 3840])
        self.assertEqual(d["betti_numbers_b0_b1_b2"], [1, 63, 222])

    def test_doubled_matroid_is_direct_sum(self):
        d = self.certificate["doubled_matroid"]
        self.assertEqual(d["matrix_shape"], [384, 480])
        self.assertEqual(d["ground_set_size"], 480)
        self.assertEqual(d["rank"], 258)
        self.assertEqual(d["nullity"], 222)
        self.assertEqual(d["components"], 2)

    def test_cube_boundaries_are_circuits_and_connect_ground_set(self):
        m = self.certificate["matroid"]
        self.assertEqual(m["3_cube_circuit_witnesses"], 160)
        self.assertEqual(m["proper_five_face_subsets_independent_checks"], 960)
        self.assertEqual(m["circuit_adjacency_components"], [240])


if __name__ == "__main__":
    unittest.main()
