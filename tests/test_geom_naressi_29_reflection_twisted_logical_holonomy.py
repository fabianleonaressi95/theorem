import unittest

from scripts.audit_geom_naressi_29_reflection_twisted_logical_holonomy import audit


class TestGeomNaressi29ReflectionTwistedHolonomy(unittest.TestCase):
    def test_antipodal_puncture_pair_has_one_homology_generator(self):
        c = audit()["complex"]
        self.assertEqual(
            (c["vertices"], c["edges"], c["graph_cycle_rank"],
             c["rank_retained_square_boundaries"], c["dim_H1_F2"]),
            (8, 12, 5, 4, 1),
        )
        self.assertTrue(c["puncture_loop_is_nontrivial"])

    def test_reflection_reverses_generator(self):
        r = audit()["residual_symmetry"]
        self.assertEqual(r["group"], "C2")
        self.assertEqual(r["action_on_puncture_loop"], "gamma -> gamma^{-1}")
        self.assertTrue(r["removed_face_pair_preserved"])

    def test_exact_noncentral_holonomy(self):
        u = audit()["logical_holonomy"]
        self.assertEqual(u["matrix"], "diag(i,-i) = i Z_M")
        self.assertEqual(u["conjugation_by_X"],
                         "X_M U X_M^{-1} = U^{-1}")
        self.assertTrue(u["noncentral"])
        self.assertEqual(u["projective_gate"], "Z_M")

    def test_pauli_action_and_scope(self):
        u = audit()["logical_holonomy"]
        self.assertEqual(u["Pauli_action"], {
            "X_M": "-X_M", "Y_M": "-Y_M", "Z_M": "Z_M"
        })
        self.assertIn("microscopic Hamiltonian",
                      audit()["scope_limit"])


if __name__ == "__main__":
    unittest.main()
