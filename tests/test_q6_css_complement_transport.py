import unittest
from itertools import product

from scripts.audit_q6_css_complement_transport import (
    ALL_ONES_Y,
    build_transport_data,
    complement_bits,
    complement_y,
    error_for_y,
    permutation_p,
    sector_label,
)
from scripts.audit_q6_antipodal_isometry import (
    edge_incidence_rows,
    logical_operators,
    parity,
    syndrome_of_z_error,
    syndrome_representatives,
)


class Q6CssComplementTransportTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = build_transport_data()
        cls.hx_rows = edge_incidence_rows()
        cls.logical_x, cls.logical_z = logical_operators()
        cls.representatives = syndrome_representatives(cls.hx_rows, cls.logical_x)
        cls.e_all = 0
        for rep in cls.representatives:
            cls.e_all ^= rep

    def test_certificate_exact_and_intertwining(self):
        self.assertEqual(self.data["certificate"], "q6_complement_transport_through_antipodal_css_isometry")
        self.assertEqual(self.data["reference_pr"], 1522)
        self.assertEqual(self.data["transport_operator"]["order"], 2)
        self.assertEqual(self.data["transport_operator"]["fixed_points_on_64_image"], 0)
        self.assertEqual(self.data["transport_operator"]["transpositions_on_64_image"], 32)
        self.assertEqual(self.data["transport_operator"]["eigenvalue_multiplicities"], {"+1": 32, "-1": 32})
        self.assertTrue(self.data["exact_identities"]["V_complement_equals_R_V_on_all_64_basis_states"])
        self.assertEqual(self.data["verification"]["result"], "PASS")

    def test_e_all_is_maximal_syndrome_translation(self):
        syndrome = syndrome_of_z_error(self.e_all, self.hx_rows)
        self.assertEqual(list(syndrome[:5]), [1, 1, 1, 1, 1])
        self.assertTrue(all(bit == 0 for bit in syndrome[5:]))
        self.assertEqual(parity(self.e_all & self.logical_x), 0)
        self.assertEqual(self.data["transport_operator"]["syndrome_shift_check_indices"], [0, 1, 2, 3, 4])

    def test_complement_label_map_on_all_states(self):
        for state in product((0, 1), repeat=6):
            y, b = sector_label(state)
            complemented = complement_bits(state)
            cy, cb = sector_label(complemented)
            self.assertEqual((cy, cb), permutation_p((y, b)))
            self.assertEqual(complement_y(y), tuple(1 - bit for bit in y))

    def test_error_for_complement_y_identity(self):
        for y in product((0, 1), repeat=5):
            self.assertEqual(
                error_for_y(complement_y(y), self.representatives),
                error_for_y(y, self.representatives) ^ self.e_all,
            )

    def test_permutation_is_fixed_point_free_involution(self):
        labels = [(y, b) for y in product((0, 1), repeat=5) for b in (0, 1)]
        self.assertEqual(len(labels), 64)
        self.assertTrue(all(permutation_p(permutation_p(label)) == label for label in labels))
        self.assertTrue(all(permutation_p(label) != label for label in labels))
        self.assertEqual(complement_y(ALL_ONES_Y), (0, 0, 0, 0, 0))


if __name__ == "__main__":
    unittest.main()
