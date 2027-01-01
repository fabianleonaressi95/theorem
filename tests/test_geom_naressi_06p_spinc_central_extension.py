import unittest
import audit_geom_naressi_06p_spinc_central_extension as audit


class SpinCReflectionExtensionTests(unittest.TestCase):
    def test_spin_strict_dihedral(self):
        audit.verify_spin_dihedral()

    def test_spinc_central_twist(self):
        audit.verify_spinc_central_twist()

    def test_projective_phase(self):
        audit.verify_projective_phase()


if __name__ == "__main__":
    unittest.main()
