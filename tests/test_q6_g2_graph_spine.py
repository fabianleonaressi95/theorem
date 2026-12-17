import unittest

from scripts.audit_q6_g2_graph_spine import (
    N_REMAINING_TETS,
    N_TUBES,
    audit,
    build_dual_bfs_tree,
    build_ports,
    dual_neighbors,
)
from scripts.audit_q6_handle_words_t168 import attaching_words


class TestQ6G2GraphSpine(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.root, cls.parent = build_dual_bfs_tree()
        cls.ports = build_ports(cls.parent, cls.root)

    def test_dual_graph_connected_and_tree(self):
        self.assertEqual(len(self.parent), N_REMAINING_TETS)
        self.assertEqual(sum(p is not None for p in self.parent.values()),
                         N_REMAINING_TETS - 1)
        for node, p in self.parent.items():
            if p is not None:
                self.assertIn(node, dual_neighbors(p))

    def test_all_258_boundary_ports(self):
        self.assertEqual(len(self.ports), 258)
        self.assertEqual(len({p["face"] for p in self.ports}), 258)
        self.assertEqual(len({p["adjacent_tet"] for p in self.ports}), 258)
        for p in self.ports:
            self.assertEqual(p["tree_path"][0], self.root)
            self.assertEqual(p["tree_path"][-1], p["adjacent_tet"])

    def test_129_cycles_and_word_readback(self):
        result = audit()
        self.assertEqual(result["tube_edges"], N_TUBES)
        self.assertEqual(result["embedded_graph_cycle_rank"], 129)
        self.assertEqual(result["T168_words"], 240)
        self.assertEqual(result["T168_word_readback"], "PASS")
        self.assertEqual(result["dual_tree_sha256"],
                         "e23033cdb81d6e9145feea36322f836879876ed14c90aa77c1eab3f5c0f9cb79")

    def test_generator_order_matches_t168(self):
        chords, words = attaching_words()
        self.assertEqual(len(chords), 129)
        self.assertEqual(len(words), 240)
        self.assertTrue(all(0 <= g < 129 and s in (-1, 1)
                            for w in words for g, s in w))


if __name__ == "__main__":
    unittest.main()
