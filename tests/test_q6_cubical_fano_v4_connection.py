# GEOM-BB-20 regression family: quaternionic lift is audited in its dedicated test module.
import unittest

from scripts.audit_q6_cubical_fano_v4_connection import audit


class TestQ6CubicalFanoV4Connection(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = audit()

    def test_exact_q6_cell_and_face_counts(self):
        cells = self.result["Q6_cells"]
        self.assertEqual(
            (cells["vertices"], cells["edges"], cells["squares"], cells["cubes"]),
            (64, 192, 240, 160),
        )
        partition = cells["square_partition"]
        self.assertEqual(
            (partition["left_Fano_channel_active"],
             partition["right_Fano_channel_active"],
             partition["cross_channel_flat"],
             partition["active_total"],
             partition["active_antipodal_pairs"]),
            (48, 48, 144, 96, 48),
        )

    def test_fano_klein_singer_and_bbgn(self):
        fano = self.result["Fano_V4_S4"]
        self.assertEqual(fano["local_SO3_group_order"], 24)
        self.assertEqual(fano["normal_Klein_subgroup_order"], 4)
        self.assertEqual(
            fano["Fano_Singer_cocycle"]["Singer_orbit_size_on_Fano_lines"], 7
        )
        self.assertEqual(
            fano["Fano_Singer_cocycle"]["exhaustive_cocycle_identity_checks"],
            197568,
        )
        self.assertEqual(
            fano["BBGN_torsion"]["independent_S4xS4_preservation_checks"], 576
        )
        self.assertEqual(
            fano["conjugation_action_on_three_nonzero_V4_elements"], "full S3"
        )

    def test_all_cubical_bianchi_and_gauge_checks(self):
        bianchi = self.result["cubical_Bianchi"]
        self.assertEqual(bianchi["bare_exact_checks"], 320)
        self.assertEqual(bianchi["gauge_samples"], 24)
        self.assertEqual(bianchi["gauge_covariant_Bianchi_checks"], 7680)
        self.assertEqual(bianchi["transported_face_common_basepoint_checks"], 46080)


if __name__ == "__main__":
    unittest.main()
