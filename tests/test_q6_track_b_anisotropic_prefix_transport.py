import unittest
import numpy as np
from scripts.audits.q6_track_b_anisotropic_prefix_transport import audit_prefixes

class PrefixTripletTransportTests(unittest.TestCase):
    def setUp(self):
        self.y = np.zeros((192, 6)); self.y[:6, :] = np.eye(6)
        self.transfer = np.zeros((6, 192)); self.transfer[:, :6] = np.eye(6)
    def test_all_prefixes_and_joint_block(self):
        p = {"rho1": np.eye(6), "M1": np.eye(6),
             "A1": np.diag([1.,2.,4.,2.,3.,7.]),
             "rho0": np.eye(1), "rho2": np.eye(1),
             "d0_U": np.zeros((6,1)), "d0_r": np.zeros((6,1)),
             "d1_U": np.zeros((1,6)), "d1_r": np.zeros((1,6))}
        report = audit_prefixes(self.y, self.transfer, [p]*305)
        self.assertEqual(report["prefix_count"], 305)
        self.assertEqual(report["jointly_active_prefix_count"], 305)
        self.assertEqual(report["cochain_map_pass_count"], 305)
        self.assertEqual(report["first_jointly_active_prefix"], 0)
        self.assertEqual(len(report["rows"][0]["Hodge_6x6"]), 6)
    def test_missing_chain_maps_are_open(self):
        p = {"rho1": np.eye(6), "M1": np.eye(6), "A1": np.eye(6)}
        report = audit_prefixes(self.y, self.transfer, [p]*305)
        self.assertEqual(report["cochain_map_open_count"], 305)
        self.assertEqual(report["cochain_map_pass_count"], 0)
    def test_rank_loss_is_degenerate(self):
        p = {"rho1": np.zeros((5,6)), "M1": np.eye(5), "A1": np.eye(5)}
        report = audit_prefixes(self.y, self.transfer, [p]*305)
        self.assertEqual(report["rows"][0]["joint_status"], "JOINT_SECTOR_DEGENERATE")
        self.assertEqual(report["rows"][0]["A"]["status"], "SECTOR_DEGENERATE")

if __name__ == "__main__":
    unittest.main()
