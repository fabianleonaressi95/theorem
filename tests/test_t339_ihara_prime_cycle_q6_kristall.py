import importlib.util
import unittest
from pathlib import Path

SCRIPT = (Path(__file__).resolve().parents[1] / "scripts" / "audits" /
          "t339_ihara_prime_cycle_q6_kristall.py")
SPEC = importlib.util.spec_from_file_location("t339_ihara_audit", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


class TestT339IharaPrimeCycleAudit(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = MODULE.audit()
        cls.q6, cls.kristall = cls.result["graphs"]

    def test_graph_definitions_and_degree_profiles(self):
        self.assertEqual((self.q6["vertices"], self.q6["undirected_edges"]), (64, 192))
        self.assertEqual(self.q6["degree_histogram"], {6: 64})
        self.assertEqual((self.kristall["vertices"],
                          self.kristall["undirected_edges"]), (14, 48))
        self.assertEqual(self.kristall["degree_histogram"], {6: 8, 8: 6})

    def test_q6_bipartite_cycle_parity(self):
        self.assertEqual(
            self.q6["closed_nonbacktracking_traces_N_n"][::2],
            [0, 0, 0, 0, 0, 0],
        )
        self.assertEqual(
            self.q6["primitive_cycle_classes_P_n"][::2],
            [0, 0, 0, 0, 0, 0],
        )

    def test_kristall_triangle_prime_cycles(self):
        self.assertEqual(self.kristall["closed_nonbacktracking_traces_N_n"][2],
                         336)
        self.assertEqual(self.kristall["primitive_cycle_classes_P_n"][2], 112)

    def test_exact_mobius_reconstruction(self):
        for graph in self.result["graphs"]:
            self.assertTrue(graph["mobius_reconstruction_exact"])
            self.assertEqual(
                graph["closed_nonbacktracking_traces_N_n"],
                [sum(d * graph["primitive_cycle_classes_P_n"][d - 1]
                     for d in MODULE.divisors(n))
                 for n in range(1, 13)],
            )

    def test_ihara_zeta_coefficients_are_integral(self):
        for graph in self.result["graphs"]:
            self.assertTrue(graph["all_zeta_coefficients_integral"])
            self.assertEqual(len(graph["ihara_zeta_power_series_coefficients"]),
                             12)

    def test_cycle_primes_are_not_identified_with_rational_primes(self):
        self.assertFalse(self.result["comparison"]["same_prime_cycle_sequence"])
        self.assertEqual(self.result["comparison"]["q6_primitive_length_4"], 480)
        self.assertEqual(self.result["comparison"]["kristall_primitive_length_3"], 112)


if __name__ == "__main__":
    unittest.main()
