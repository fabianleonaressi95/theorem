import unittest
import audit_geom_naressi_06m_torus_homology as audit


class QuadricTorusHomologyTests(unittest.TestCase):
    def test_lattice_isomorphism(self):
        audit.verify_lattice_isomorphism()

    def test_fixed_conic(self):
        audit.verify_fixed_conic()

    def test_primitive_homology(self):
        audit.verify_primitive_homology()

    def test_annulus_and_cut(self):
        audit.verify_annulus_and_cut()


if __name__ == "__main__":
    unittest.main()
