import unittest

import numpy as np

from scripts.audits.q6_qat_cap_groundstate_throat import (
    CENTER_MINUS, CENTER_PLUS, LEAVES_MINUS, LEAVES_PLUS,
    audit, cap_adjacency, cap_ground_states, ground_state,
    preparation_hamiltonian, response,
)


class CapGroundStateThroatTests(unittest.TestCase):
    def test_induced_cap_graph_is_two_disjoint_stars(self):
        adjacency = cap_adjacency()
        self.assertEqual(int(np.sum(adjacency) // 2), 12)
        self.assertEqual(int(np.count_nonzero(np.sum(adjacency, axis=1))), 14)
        self.assertEqual(set(np.flatnonzero(adjacency[CENTER_PLUS])),
                         set(LEAVES_PLUS))
        self.assertEqual(set(np.flatnonzero(adjacency[CENTER_MINUS])),
                         set(LEAVES_MINUS))

    def test_local_ground_states_have_expected_perron_amplitudes(self):
        gp, gm = cap_ground_states()
        self.assertAlmostEqual(float(np.linalg.norm(gp)), 1.0, places=12)
        self.assertAlmostEqual(float(np.linalg.norm(gm)), 1.0, places=12)
        self.assertAlmostEqual(abs(gp[CENTER_PLUS]), 1 / np.sqrt(2), places=12)
        self.assertAlmostEqual(abs(gp[LEAVES_PLUS[0]]), 1 / np.sqrt(12), places=12)
        self.assertAlmostEqual(abs(gm[CENTER_MINUS]), 1 / np.sqrt(2), places=12)
        self.assertAlmostEqual(abs(gm[LEAVES_MINUS[0]]), 1 / np.sqrt(12), places=12)

    def test_zero_throat_has_twofold_ground_degeneracy(self):
        vals = np.linalg.eigvalsh(preparation_hamiltonian(0.0))
        self.assertEqual(int(np.sum(np.isclose(vals, vals[0], atol=1e-9))), 2)

    def test_positive_throat_ground_state_is_antipodally_even(self):
        _, psi = ground_state(0.25)
        self.assertLess(float(np.linalg.norm(psi - psi[::-1])), 1e-10)

    def test_preliminary_local_and_parity_responses(self):
        gp, gm = cap_ground_states()
        ge = (gp + gm) / np.sqrt(2)
        go = (gp - gm) / np.sqrt(2)
        self.assertAlmostEqual(response(gp, 0.5), 0.07129247288882518, places=9)
        self.assertAlmostEqual(response(gm, 0.5), 0.07129247288882520, places=9)
        self.assertAlmostEqual(response(ge, 0.5), 0.05514549024697728, places=9)
        self.assertAlmostEqual(response(go, 0.5), 0.08743945553067306, places=9)

    def test_audit_marks_physical_throat_mapping_open(self):
        result = audit()
        self.assertEqual(result["interpretation"]["throat_term_is_derived_from_PSU"], "OPEN")
        self.assertFalse(result["interpretation"]["zero_throat_global_ground_state_is_unique"])


if __name__ == "__main__":
    unittest.main()
