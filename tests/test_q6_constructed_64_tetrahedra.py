import unittest

from scripts.audit_q6_constructed_64_tetrahedra import construct, report


class TestConstructedQ6Tetrahedra(unittest.TestCase):
    def test_exact_cardinalities_and_unique_projected_vertices(self):
        data = construct()
        self.assertEqual(len(data["states"]), 64)
        self.assertEqual(len(data["tetrahedra"]), 64)
        self.assertEqual(len(set(data["coordinates"].values())), 64)

    def test_all_64_tetrahedra_are_nondegenerate(self):
        data = construct()
        self.assertEqual(len(data["determinants6"]), 64)
        self.assertTrue(all(d != 0 for d in data["determinants6"].values()))
        self.assertEqual(
            sorted(set(abs(d) for d in data["determinants6"].values())),
            [8, 24, 40, 56, 72, 88, 120],
        )

    def test_incidence_obstruction_is_reported_not_hidden(self):
        data = construct()
        self.assertEqual(data["face_pairs"], 0)
        self.assertEqual(data["shared_edges"], 192)
        result = report()
        self.assertEqual(result["geometric_interior_overlap"], "not tested")
        self.assertEqual(result["domain_tiling"], "not tested")


if __name__ == "__main__":
    unittest.main()
