import unittest

from scripts.audits.t340_ramanujan_riemann_q6_kristall import (
    q6_walsh_audit, kristall_graph_audit, audit
)


class T340RamanujanRiemannQ6KristallTests(unittest.TestCase):
    def test_q6_walsh_multiplicities_and_symmetry(self):
        result = q6_walsh_audit()
        self.assertEqual(result["vertices"], 64)
        self.assertEqual(result["edges"], 192)
        self.assertEqual(
            [x["multiplicity"] for x in result["walsh_eigenvalue_multiplicities"]],
            [1, 6, 15, 20, 15, 6, 1],
        )
        self.assertTrue(result["spectrum_symmetric_about_zero"])
        self.assertEqual(result["pointwise_walsh_eigenvector_checks"], 4096)

    def test_bipartition_conjugation_checked_on_every_edge(self):
        self.assertEqual(
            q6_walsh_audit()["bipartition_conjugation_edge_checks"], 384
        )

    def test_full_kristall_graph_definition(self):
        result = kristall_graph_audit()
        self.assertEqual((result["vertices"], result["edges"]), (14, 48))
        self.assertEqual(result["degree_histogram"], {6: 8, 8: 6})
        self.assertFalse(result["bipartite"])

    def test_scope_boundary_is_explicit(self):
        result = audit()
        self.assertIn("Neither fact constructs", result["boundary"])


if __name__ == "__main__":
    unittest.main()
