import unittest
import audit_geom_naressi_06c_quadric_transition as audit


class QuadricTransitionTests(unittest.TestCase):
    def test_coordinate_change(self):
        audit.verify_coordinate_change()

    def test_positive_fibre(self):
        audit.verify_positive_fibre()

    def test_negative_fibre(self):
        audit.verify_negative_fibre()

    def test_singular_member(self):
        audit.verify_singular_member()

    def test_fixed_boundary_chirotope(self):
        audit.verify_fixed_boundary_and_chirotope()


if __name__ == "__main__":
    unittest.main()
