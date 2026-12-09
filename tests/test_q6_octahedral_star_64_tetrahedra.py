import unittest

from scripts.audit_q6_octahedral_star_64_tetrahedra import (
    BITS3,
    construct,
    q3_edges,
    report,
)


class TestQ6OctahedralStarConstruction(unittest.TestCase):
    def test_exact_64_tetrahedra_in_eight_stars(self):
        data = construct()
        self.assertEqual(len(data["tetrahedra"]), 64)
        self.assertEqual(len(BITS3), 8)
        self.assertEqual(
            {sum(label.startswith(s) for label in data["tetrahedra"]) for s in BITS3},
            {8},
        )

    def test_each_star_has_q3_face_dual(self):
        data = construct()
        for s in BITS3:
            local = {
                label: vertices for label, vertices in data["tetrahedra"].items()
                if label.startswith(s)
            }
            shared = set()
            for a, va in local.items():
                for b, vb in local.items():
                    if a < b and len(set(va) & set(vb)) == 3:
                        shared.add(tuple(sorted((a[3:], b[3:]))))
            self.assertEqual(shared, q3_edges())

    def test_exact_face_incidence_and_volumes(self):
        data = construct()
        counts = list(data["face_incidence"].values())
        self.assertEqual(counts.count(2), 96)
        self.assertEqual(counts.count(1), 64)
        self.assertEqual(max(counts), 2)
        self.assertEqual(set(data["signed_determinants"].values()), {1, -1})
        self.assertTrue(all(v != 0 for v in data["signed_determinants"].values()))

    def test_report_marks_cross_star_links_as_not_face_adjacency(self):
        result = report()
        self.assertEqual(result["tetrahedra"], 64)
        self.assertEqual(result["octahedral_stars"], 8)
        self.assertEqual(result["total_interior_shared_faces"], 96)
        self.assertEqual(result["total_boundary_triangles"], 64)
        self.assertIn("not shared faces", result["global_complex"])


if __name__ == "__main__":
    unittest.main()
