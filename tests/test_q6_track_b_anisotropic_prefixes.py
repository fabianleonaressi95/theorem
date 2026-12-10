import unittest

import numpy as np

from scripts.audit_q6_track_b_anisotropic_prefixes import audit_arrays


class PrefixAnisotropicAuditTests(unittest.TestCase):
    def fixture(self):
        n, e = 305, 6
        ids = np.arange(n)
        counts = np.full(n, e)
        ya = np.zeros((n, e, 3))
        yb = np.zeros((n, e, 3))
        ya[:, :3, :] = np.eye(3)
        yb[:, 3:, :] = np.eye(3)
        m1 = np.broadcast_to(np.eye(e), (n, e, e)).copy()
        a1 = np.broadcast_to(np.diag([1., 2., 4., 2., 3., 5.]),
                             (n, e, e)).copy()
        return {
            "prefix_ids": ids, "edge_counts": counts,
            "Y_A": ya, "Y_B": yb, "M1": m1, "A1": a1,
        }

    def test_all_prefixes_keep_two_anisotropic_sectors(self):
        report = audit_arrays(self.fixture())
        self.assertEqual(report["prefix_count"], 305)
        self.assertEqual(report["first_prefix_with_joint_rank_six"], 0)
        row = report["rows"][0]
        self.assertTrue(row["A"]["active"])
        self.assertTrue(row["B"]["active"])
        self.assertEqual(row["joint_rank"], 6)
        self.assertGreater(row["A"]["tr_D2"], 0)
        self.assertGreater(row["B"]["tr_D2"], 0)
        self.assertEqual(len(row["cross_energy_singular_values"]), 3)

    def test_rank_loss_is_reported_not_dropped(self):
        data = self.fixture()
        data["Y_B"][:, :, :] = 0
        report = audit_arrays(data)
        self.assertEqual(report["rows"][0]["B"]["rank"], 0)
        self.assertFalse(report["rows"][0]["B"]["active"])
        self.assertIsNone(report["first_prefix_with_joint_rank_six"])

    def test_commutator_gate_is_explicit(self):
        data = self.fixture()
        data["cochain_commutator_norms"] = np.zeros((305, 2))
        report = audit_arrays(data)
        self.assertTrue(report["rows"][0]["cochain_maps_commute_to_tolerance"])


if __name__ == "__main__":
    unittest.main()
