import unittest
import audit_geom_naressi_06n_dihedral_spin_bridge as audit


class DihedralSpinBridgeTests(unittest.TestCase):
    def test_spin_relation(self):
        audit.verify_spin_dihedral_relation()

    def test_spinc_phase_obstruction(self):
        audit.verify_spinc_phase_obstruction()

    def test_projective_vs_linear(self):
        audit.verify_projective_equivalence_not_linear_equality()


if __name__ == "__main__":
    unittest.main()
