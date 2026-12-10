import unittest

from scripts.audits.q6_selected_4d_5d_link_shelling import (
    ShellingIndex,
    all_nonempty_faces,
)


class Q6Selected4D5DLinkShellingTests(unittest.TestCase):
    def test_face_closure_is_complete(self):
        self.assertEqual(
            len(all_nonempty_faces((0, 1, 2, 3, 4, 5))),
            63,
        )

    def test_two_triangles_sharing_an_edge_shell(self):
        first = (0, 1, 2)
        second = (0, 1, 3)
        index = ShellingIndex((first, second))
        self.assertEqual(index.greedy_shelling_length({first, second}), 2)

    def test_disconnected_triangles_stall_inconclusively(self):
        first = (0, 1, 2)
        second = (3, 4, 5)
        index = ShellingIndex((first, second))
        self.assertIsNone(index.greedy_shelling_length({first, second}))

    def test_greedy_does_not_use_unselected_bridge_simplices(self):
        selected = {(0, 1, 2), (3, 4, 5)}
        bridge = (1, 2, 3)
        index = ShellingIndex((*selected, bridge))
        self.assertIsNone(index.greedy_shelling_length(selected))

    def test_incremental_extension_checks_each_new_simplex(self):
        first = (0, 1, 2)
        second = (0, 1, 3)
        disconnected = (4, 5, 6)
        index = ShellingIndex((first, second, disconnected))
        self.assertEqual(index.extend_shelling_order((first,), {second}), (first, second))
        self.assertIsNone(index.extend_shelling_order((first,), {disconnected}))

    def test_single_simplex_is_a_shelling(self):
        simplex = (0, 1, 2, 3, 4, 5)
        index = ShellingIndex((simplex,))
        self.assertEqual(index.greedy_shelling_length({simplex}), 1)


if __name__ == "__main__":
    unittest.main()
