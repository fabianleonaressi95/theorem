import json
import unittest
from pathlib import Path

from scripts.audits.q6_global_split_port_handlebody_double import (
    sha256_integer_sequence,
    sha256_simplices,
)


class TestQ6FrozenInputManifest(unittest.TestCase):
    def test_simplex_hash_is_independent_of_input_order(self):
        a = [(0, 1, 2, 3), (4, 5, 6, 7)]
        b = [(7, 6, 5, 4), (3, 2, 1, 0)]
        self.assertEqual(sha256_simplices(a), sha256_simplices(b))

    def test_simplex_hash_changes_when_complex_changes(self):
        a = [(0, 1, 2, 3), (4, 5, 6, 7)]
        b = [(0, 1, 2, 3), (4, 5, 6, 8)]
        self.assertNotEqual(sha256_simplices(a), sha256_simplices(b))

    def test_order_hash_is_order_sensitive(self):
        self.assertNotEqual(
            sha256_integer_sequence([0, 1, 2]),
            sha256_integer_sequence([0, 2, 1]),
        )

    def test_generated_certificate_contains_frozen_input_manifest(self):
        path = Path("q6_global_split_port_double_certificate.json")
        self.assertTrue(path.exists(), "run the construction audit before this test")
        cert = json.loads(path.read_text())
        manifest = cert["frozen_input_manifest"]
        self.assertEqual(manifest["schema"], "q6-pl-m3-input-v1")
        self.assertEqual(manifest["coefficient_field_for_theorem_application"], "Q")
        self.assertEqual(manifest["core_vertex_count"], 448)
        self.assertEqual(manifest["core_edge_count"], 576)
        self.assertEqual(len(manifest["core_st_numbering"]), 448)
        self.assertEqual(len(set(manifest["core_st_numbering"])), 448)
        self.assertEqual(manifest["relative_ambient_triangulation"]["vertices"], 83136)
        self.assertEqual(manifest["relative_ambient_triangulation"]["edges"], 505664)
        self.assertEqual(manifest["relative_ambient_triangulation"]["triangles"], 845056)
        self.assertEqual(manifest["relative_ambient_triangulation"]["tetrahedra"], 422528)
        for key in ("core_edges_sha256", "core_st_numbering_sha256"):
            self.assertRegex(manifest[key], r"^[0-9a-f]{64}$")
        for key in ("tetrahedra_sha256",):
            self.assertRegex(manifest["unrefined_double"][key], r"^[0-9a-f]{64}$")
            self.assertRegex(manifest["relative_ambient_triangulation"][key], r"^[0-9a-f]{64}$")


if __name__ == "__main__":
    unittest.main()
