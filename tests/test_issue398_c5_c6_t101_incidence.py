import math
import unittest

HEX_LABELS = (1, 3, 2, 6, 4, 5)
PANEL_COUNT = 8


def wrap(angle):
    return angle % (2.0 * math.pi)


def c5_to_c6_arc_incidence(delta_degrees):
    delta = math.radians(delta_degrees)
    hex_step = 2.0 * math.pi / 6.0
    pent_step = 2.0 * math.pi / 5.0
    matrix = [[0] * 6 for _ in range(5)]
    arcs = []
    for j in range(5):
        beta = wrap(delta + j * pent_step)
        scaled = beta / hex_step
        nearest_boundary = round(scaled)
        if abs(scaled - nearest_boundary) < 1e-10:
            raise ValueError("boundary registration: pentagon vertex lies on hexagon node")
        k = int(math.floor(scaled)) % 6
        matrix[j][k] = 1
        arcs.append(k)
    return matrix, arcs


def lift_to_t101(matrix):
    lifted = [[0] * PANEL_COUNT for _ in range(5)]
    for j, row in enumerate(matrix):
        k = row.index(1)
        lifted[j][HEX_LABELS[k]] = 1
    return lifted


class C5C6T101IncidenceTests(unittest.TestCase):
    def test_six_degree_registration_has_declared_arc_indices(self):
        matrix, arcs = c5_to_c6_arc_incidence(6.0)
        self.assertEqual(arcs, [0, 1, 2, 3, 4])
        self.assertTrue(all(sum(row) == 1 for row in matrix))
        self.assertEqual([sum(matrix[j][k] for j in range(5)) for k in range(6)],
                         [1, 1, 1, 1, 1, 0])

    def test_lift_uses_t142_labels_and_omits_antipodal_panels(self):
        matrix, _ = c5_to_c6_arc_incidence(6.0)
        lifted = lift_to_t101(matrix)
        self.assertEqual([row.index(1) for row in lifted], [1, 3, 2, 6, 4])
        self.assertTrue(all(row[0] == 0 and row[7] == 0 for row in lifted))

    def test_registration_walls_are_rejected(self):
        # delta=0 puts the first pentagon vertex exactly on hexagon node 0.
        with self.assertRaises(ValueError):
            c5_to_c6_arc_incidence(0.0)

    def test_incidence_is_parameter_dependent(self):
        _, arcs_a = c5_to_c6_arc_incidence(6.0)
        _, arcs_b = c5_to_c6_arc_incidence(30.0)
        self.assertNotEqual(arcs_a, arcs_b)

    def test_dimensions_preserve_five_six_eight_sets(self):
        matrix, _ = c5_to_c6_arc_incidence(6.0)
        lifted = lift_to_t101(matrix)
        self.assertEqual((len(matrix), len(matrix[0])), (5, 6))
        self.assertEqual((len(lifted), len(lifted[0])), (5, 8))


if __name__ == "__main__":
    unittest.main()
