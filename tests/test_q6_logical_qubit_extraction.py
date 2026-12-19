import unittest
import numpy as np
from audits.q6_logical_qubit_extraction import DIM, extract_qubit, run_audit, translation_matrix, character_matrix, validate_pair

class Q6LogicalQubitExtractionTests(unittest.TestCase):
    def test_all_dual_pairs_factor_exactly(self):
        report=run_audit()
        self.assertEqual(report["status"],"PASS")
        self.assertEqual(report["counts"]["admissible_dual_pairs_v_chi"],2016)
        self.assertEqual(report["counts"]["qubit_fibres_per_pair"],32)
        self.assertLess(max(report["max_residuals_over_all_pairs"].values()),1e-10)
    def test_coordinate_qubit(self):
        result=extract_qubit(1,1)
        self.assertTrue(result["exact_pauli_factorization_verified"])
        self.assertLess(result["XZ_plus_ZX_residual"],1e-12)
    def test_invalid_dual_pair_rejected(self):
        with self.assertRaises(ValueError): validate_pair(1,2)
    def test_translation_character_anticommute(self):
        x,z=translation_matrix(1),character_matrix(1)
        self.assertTrue(np.allclose(x@z+z@x,np.zeros((DIM,DIM))))

if __name__=="__main__": unittest.main()
