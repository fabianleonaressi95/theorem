import unittest

from audits.q6_t240_integral_h1_transfer_snf import audit


class T240IntegralH1TransferTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = audit()

    def test_source_and_target_homology(self):
        self.assertEqual(self.result["base_H1"], "Z^11 + Z/2")
        self.assertEqual(self.result["cover_H1"], "Z^22")

    def test_induced_map_and_kernel(self):
        self.assertEqual(self.result["induced_transfer_rank"], 11)
        self.assertEqual(
            self.result["induced_transfer_kernel"],
            "Z/2 (exactly the torsion subgroup)",
        )
        self.assertTrue(self.result["free_part_map_injective"])

    def test_image_lattice_and_cokernel(self):
        self.assertEqual(self.result["cokernel_free_rank"], 11)
        factors = self.result["cokernel_torsion_invariants"]
        self.assertEqual(self.result["image_is_primitive"], len(factors) == 0)
        self.assertTrue(all(d > 1 for d in factors))

    def test_deck_eigenspaces(self):
        self.assertEqual(self.result["deck_invariant_H1_rank_over_Q"], 11)
        self.assertEqual(self.result["deck_anti_invariant_H1_rank_over_Q"], 11)
        self.assertEqual(self.result["deck_transfer_chain_invariance_checks"], 150)


if __name__ == "__main__":
    unittest.main()
