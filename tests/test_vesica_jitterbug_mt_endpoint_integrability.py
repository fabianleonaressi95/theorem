import unittest
import numpy as np
from scripts.audit_vesica_jitterbug_mt_endpoint_integrability import audit

class MTEndpointIntegrabilityTests(unittest.TestCase):
    def test_second_order_audit_is_well_posed_and_reports_all_kernel_pairs(self):
        r=audit()
        self.assertEqual(r["status"],"PASS")
        self.assertEqual(r["jacobian_shape"],[120,120])
        self.assertEqual(r["jacobian_rank"],111)
        self.assertEqual(r["internal_kernel_dimension"],3)
        self.assertLess(r["base_constraint_residual"],1e-10)
        self.assertLess(r["finite_difference_jacobian_relative_error"],2e-6)
        self.assertEqual(set(r["directional_second_order_compatibility"]),{"0","1","2"})
        self.assertEqual(set(r["mixed_second_order_compatibility"]),{"0-1","0-2","1-2"})
        candidate=r["all_direction_quadratic_search"]["best_candidate"]
        self.assertLess(candidate["projected_obstruction_norm"],1e-5)
        self.assertLess(max(x["relative_obstruction"] for x in r["best_candidate_direction_compatibility"]),1e-5)
        alignments=[x["absolute_alignment_with_candidate"] for x in r["interior_branch_tangent_alignment"]]
        self.assertEqual(len(alignments),3)
        self.assertGreater(min(alignments),0.9999)
        for rows in list(r["directional_second_order_compatibility"].values())+list(r["mixed_second_order_compatibility"].values()):
            self.assertEqual(len(rows),3)
            for row in rows:
                self.assertTrue(np.isfinite(row["relative_obstruction"]))
                self.assertTrue(np.isfinite(row["correction_norm"]))

if __name__=="__main__": unittest.main()
